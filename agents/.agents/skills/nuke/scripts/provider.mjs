import { spawn } from 'node:child_process';
import { createInterface } from 'node:readline';
import { existsSync } from 'node:fs';
import { homedir } from 'node:os';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';

const macCodex='/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex';

async function withCodex(action) {
  const bin=process.env.CODEX_BIN || (existsSync(macCodex) ? macCodex : 'codex');
  const proc=spawn(bin,['app-server','--listen','stdio://'], {stdio:['pipe','pipe','ignore']});
  const lines=createInterface({input:proc.stdout});
  let next=0;
  const pending=new Map();
  function stopped() {
    for (const {reject} of pending.values()) reject(Error('Codex app-server stopped.'));
  }
  proc.on('error',stopped); proc.stdin.on('error',stopped); lines.on('close',stopped);
  lines.on('line',line=>{
    let msg;
    try { msg=JSON.parse(line); } catch { return; }
    const request=pending.get(msg.id);
    if (!request) return;
    if (msg.error) request.reject(Error(msg.error.message)); else request.resolve(msg.result);
  });
  async function call(method,params) {
    const id=++next;
    let timer;
    try {
      return await new Promise((resolve,reject)=>{
        pending.set(id,{resolve,reject});
        timer=setTimeout(()=>reject(Error('Codex timed out on '+method)),15000);
        proc.stdin.write(JSON.stringify({id,method,params})+'\n');
      });
    } finally { clearTimeout(timer); pending.delete(id); }
  }
  try {
    await call('initialize',{clientInfo:{name:'nuke',version:'1.0'},capabilities:{experimentalApi:true}});
    proc.stdin.write('{"method":"initialized","params":{}}\n');
    return await action(call);
  } finally { proc.stdin.end(); lines.close(); proc.kill(); }
}

const kinds=['cli','vscode','exec','appServer','subAgent','subAgentReview','subAgentCompact','subAgentThreadSpawn','subAgentOther','unknown'];

export async function provider(t,remove=false) {
  if (t.driver==='claudeAgent') {
    const sdk=join(homedir(),'.cache/t3-nuke/claude-sdk/node_modules/@anthropic-ai/claude-agent-sdk/sdk.mjs');
    if (!existsSync(sdk)) throw Error('The local Claude session SDK is missing. See SKILL.md.');
    const {getSessionInfo,deleteSession}=await import(pathToFileURL(sdk));
    const info=await getSessionInfo(t.nativeId);
    if (!info) {
      if (remove) return;
      throw Error('Claude could not find the exact local session.');
    }
    if (info.sessionId!==t.nativeId) throw Error('Claude returned a different session.');
    if (remove) {
      await deleteSession(t.nativeId);
      if (await getSessionInfo(t.nativeId)) throw Error('Claude still lists the session after deletion.');
    }
    return;
  }
  await withCodex(async call=>{
    async function read() {
      try { return (await call('thread/read',{threadId:t.nativeId,includeTurns:false})).thread; }
      catch (e) {
        if (/no rollout found|thread not found|thread not loaded|unknown thread|could not find thread/i.test(e.message)) return null;
        throw e;
      }
    }
    const thread=await read();
    if (!thread) {
      if (remove) return;
      throw Error('Codex could not find the exact local session.');
    }
    if (thread.id!==t.nativeId || !thread.path || !existsSync(thread.path)) throw Error('Codex did not return the expected persisted transcript.');
    for (const archived of [false,true]) {
      const children=await call('thread/list',{ancestorThreadId:t.nativeId,archived,limit:1,sourceKinds:kinds,modelProviders:[],useStateDbOnly:true});
      if (children.data.length) throw Error('Codex would also delete a descendant session. Leaving both histories alone.');
    }
    if (remove) {
      await call('thread/delete',{threadId:t.nativeId});
      if (existsSync(thread.path) || await read()) throw Error('Codex still has the transcript after deletion.');
    }
  });
}
