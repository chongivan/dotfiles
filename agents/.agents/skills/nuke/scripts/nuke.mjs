import { spawn } from 'node:child_process';
import { existsSync, mkdirSync, readFileSync, readdirSync, renameSync, rmdirSync, unlinkSync, writeFileSync } from 'node:fs';
import { homedir } from 'node:os';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { randomUUID } from 'node:crypto';
import { home, pause, purged, rpc, target, workspaceIsUnused } from './t3.mjs';
import { provider } from './provider.mjs';

const folder=join(home,'nuke-pending');
const self=fileURLToPath(import.meta.url);
const pathFor=id=>join(folder,encodeURIComponent(id)+'.json');
const read=path=>JSON.parse(readFileSync(path,'utf8'));
const jobs=()=>existsSync(folder) ? readdirSync(folder).filter(n=>n.endsWith('.json')).map(n=>read(join(folder,n))) : [];
function save(job) {
  const path=pathFor(job.threadId), temp=path+'.'+randomUUID();
  writeFileSync(temp,JSON.stringify(job),{mode:0o600,flag:'wx'});
  renameSync(temp,path);
}
function launch(job) {
  const p=spawn(process.execPath,['--disable-warning=ExperimentalWarning',self,'worker',job.threadId],{
    cwd:homedir(),detached:true,stdio:'ignore',env:{...process.env,T3CODE_THREAD_ID:job.threadId}
  });
  p.unref();
}
function sameRun(t,job) {
  if (!t.explicit || t.runId!==job.runId || t.nativeId!==job.nativeId || t.driver!==job.driver)
    throw Error('The chat changed after /nuke go. The queued deletion was cancelled.');
}
async function waitForEnd(job) {
  for (let i=0;i<150;i++) {
    const t=target(); sameRun(t,job);
    if (t.status==='completed') return;
    if (['cancelled','failed'].includes(t.status)) throw Error('The /nuke go turn did not complete.');
    await pause(2000);
  }
  throw Error('Timed out waiting for the /nuke go turn to finish.');
}
async function worker(id) {
  const job=read(pathFor(id));
  if (job.threadId!==process.env.T3CODE_THREAD_ID || job.threadId!==id) throw Error('Mismatched job.');
  const lock=pathFor(id)+'.lock';
  writeFileSync(lock,String(process.pid),{flag:'wx',mode:0o600});
  try {
    const nativeHome=job.driver==='codex' ? 'CODEX_HOME' : 'CLAUDE_CONFIG_DIR';
    process.env[nativeHome]=job.nativeHome;
    if (!purged(id)) {
      await waitForEnd(job);
      await provider(job);
      sameRun(target(),job);
      await rpc('orchestration.dispatchCommand',{type:'thread.delete',threadId:id,commandId:job.commandId},true);
      for (let i=0;i<60 && !purged(id);i++) await pause(1000);
      if (!purged(id)) throw Error('T3 has not finished purging its messages. The provider copy was kept.');
    }
    await provider(job,true);
    if (job.workspace && dirname(job.workspace)===join(home,'scratch') && workspaceIsUnused(job.workspace)) {
      try { rmdirSync(job.workspace); }
      catch (e) { if (!['ENOENT','ENOTEMPTY','EEXIST'].includes(e.code)) throw e; }
    }
    unlinkSync(pathFor(id));
  } catch (e) {
    job.error=e.message; save(job);
  } finally { unlinkSync(lock); }
}
async function main() {
  const command = process.argv[2] || 'check';
  const mode = command === 'g' ? 'go' : command;
  if (mode==='worker') { await worker(process.argv[3]); return; }
  if (mode==='status' || mode==='retry') {
    const list=jobs();
    if (mode==='status') {
      if (!list.length) console.log('No pending or failed /nuke jobs.');
      for (const j of list) console.log(j.threadId,j.driver,j.error || 'Waiting for cleanup.');
      return;
    }
    const failed=list.filter(j=>j.error && !existsSync(pathFor(j.threadId)+'.lock'));
    if (failed.length!==1) throw Error('Retry requires exactly one failed job.');
    const j=failed[0];
    if (!purged(j.threadId)) throw Error('The original T3 conversation still has history. Send /nuke go there again.');
    delete j.error; save(j); launch(j); console.log('Retry queued.'); return;
  }
  if (!['check','go'].includes(mode)) throw Error('Unknown command.');
  const t=target();
  if (mode==='go' && !t.explicit) throw Error('Send /nuke go or /nuke g as the entire message to confirm deletion.');
  await provider(t);
  await rpc('orchestration.searchThread',{threadId:t.threadId,query:randomUUID()});
  if (mode==='check') {
    console.log('T3 thread '+t.threadId+' matches '+t.driver+' session '+t.nativeId+'. Send /nuke go to delete both.');
    return;
  }
  mkdirSync(folder,{recursive:true,mode:0o700});
  const path=pathFor(t.threadId);
  const job={...t,commandId:'nuke:'+randomUUID(),nativeHome:t.driver==='codex'
    ? process.env.CODEX_HOME || join(homedir(),'.codex') : process.env.CLAUDE_CONFIG_DIR || join(homedir(),'.claude')};
  delete job.status; delete job.explicit;
  if (existsSync(path)) {
    if (existsSync(path+'.lock') || !read(path).error) throw Error('A /nuke job is already pending for this chat.');
    save(job);
  } else writeFileSync(path,JSON.stringify(job),{flag:'wx',mode:0o600});
  launch(job);
  console.log('Cleanup queued for the end of this reply.');
}
main().catch(e=>{ console.error(e.message); process.exitCode=1; });
