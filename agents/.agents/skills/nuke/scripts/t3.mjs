import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { homedir } from 'node:os';
import { join } from 'node:path';
import { DatabaseSync } from 'node:sqlite';

export const home = process.env.T3CODE_HOME || join(homedir(), '.t3');
const data = join(home, 'userdata');
export const threadId = process.env.T3CODE_THREAD_ID;
export const pause = ms => new Promise(resolve => setTimeout(resolve, ms));

function dbRead(action) {
  const db = new DatabaseSync(join(data, 'statev2.sqlite'), { readOnly: true });
  try {
    db.exec('PRAGMA busy_timeout=3000; BEGIN');
    return action(db);
  } finally { db.close(); }
}

export function target() {
  if (!threadId) throw Error('This command needs a local T3 thread.');
  return dbRead(db => {
    const row = db.prepare('SELECT * FROM orchestration_v2_projection_threads WHERE thread_id=?').get(threadId);
    if (!row || row.deleted_at) throw Error('The current T3 thread is missing or already deleted.');
    if (row.runtime_mode !== 'full-access') throw Error('The current T3 thread does not grant full local access.');
    const mappings = db.prepare('SELECT payload_json FROM orchestration_v2_projection_provider_threads WHERE thread_id=?').all(threadId);
    const refs = mappings.map(r => JSON.parse(r.payload_json).nativeThreadRef);
    const ref = refs[0];
    if (!ref || refs.some(r => r?.strength !== 'strong' || r.nativeId !== ref.nativeId || r.driver !== ref.driver))
      throw Error('T3 has an ambiguous or missing provider mapping. No deletion scheduled.');
    if (!['codex','claudeAgent'].includes(ref.driver) || !/^[a-f0-9]{8}(-[a-f0-9]{4}){3}-[a-f0-9]{12}$/i.test(ref.nativeId))
      throw Error('Unsupported provider or native session ID.');
    const supplied = ref.driver === 'codex' ? process.env.CODEX_THREAD_ID : process.env.CLAUDE_CODE_SESSION_ID;
    if (supplied && supplied !== ref.nativeId) throw Error('The provider and T3 disagree about the current session.');
    const shared = db.prepare(`SELECT 1 FROM orchestration_v2_projection_provider_threads p
      JOIN orchestration_v2_projection_threads t ON t.thread_id=p.thread_id
      WHERE t.deleted_at IS NULL AND p.thread_id<>? AND p.driver=?
      AND json_extract(p.payload_json,'$.nativeThreadRef.nativeId')=? LIMIT 1`).get(threadId,ref.driver,ref.nativeId);
    const child = db.prepare(`SELECT 1 FROM orchestration_v2_projection_threads WHERE deleted_at IS NULL
      AND thread_id<>? AND (json_extract(payload_json,'$.lineage.parentThreadId')=?
      OR json_extract(payload_json,'$.lineage.rootThreadId')=?) LIMIT 1`).get(threadId,threadId,threadId);
    if (shared || child) throw Error('Another T3 conversation shares this session or descends from this thread.');
    const run = db.prepare(`SELECT r.run_id,r.status,json_extract(m.payload_json,'$.text') as prompt
      FROM orchestration_v2_projection_runs r LEFT JOIN orchestration_v2_projection_messages m
      ON m.thread_id=r.thread_id AND m.message_id=json_extract(r.payload_json,'$.userMessageId')
      WHERE r.thread_id=? ORDER BY r.ordinal DESC LIMIT 1`).get(threadId);
    if (!run) throw Error('No current run found.');
    const explicit = ['/nuke go', '/nuke g', '$nuke go', '$nuke g'].includes(run.prompt?.trim());
    return {threadId, driver:ref.driver, nativeId:ref.nativeId, runId:run.run_id,
      status:run.status, explicit, workspace:JSON.parse(row.payload_json).worktreePath};
  });
}

export function purged(id) {
  return dbRead(db => {
    const deleted = db.prepare('SELECT deleted_at FROM orchestration_v2_projection_threads WHERE thread_id=?').get(id)?.deleted_at;
    return Boolean(deleted) && ['messages','turn_items'].every(table =>
      !db.prepare('SELECT 1 FROM orchestration_v2_projection_'+table+' WHERE thread_id=? LIMIT 1').get(id));
  });
}

export async function rpc(tag, payload, mutate = false) {
  const runtime = JSON.parse(readFileSync(join(data,'server-runtime.json')));
  const origin = new URL(runtime.origin);
  if (origin.protocol!=='http:' || !['127.0.0.1','[::1]','localhost'].includes(origin.hostname))
    throw Error('Expected the local T3 server.');
  const cli = process.env.T3CODE_CLI_PATH || join(home,'bin','t3');
  const opts = {encoding:'utf8', timeout:12000, stdio:['ignore','pipe','pipe']};
  const args = ['auth','session','issue','--base-dir',home,'--scope','orchestration:read'];
  if (mutate) args.push('--scope','orchestration:operate');
  const session = JSON.parse(execFileSync(cli,[...args,'--ttl','1m','--label','nuke','--json'],opts));
  try {
    const response = await fetch(new URL('/api/auth/websocket-ticket/rpc',origin), {
      method:'POST', redirect:'error', headers:{Authorization:'Bearer '+session.token}, signal:AbortSignal.timeout(8000)});
    if (!response.ok) throw Error('T3 refused the socket ticket (HTTP '+response.status+').');
    const {ticket} = await response.json();
    const url = new URL('/ws',origin);
    url.protocol='ws:'; url.searchParams.set('wsTicket',ticket); url.searchParams.set('orchestrationProtocol','2');
    return await new Promise((resolve,reject) => {
      const socket = new WebSocket(url);
      const timer = setTimeout(()=>finish(Error('T3 reply timed out.')),15000);
      function finish(error,value) {
        clearTimeout(timer); socket.onclose=null; socket.onerror=null; socket.close();
        if (error) reject(error); else resolve(value);
      }
      socket.onopen = () => socket.send(JSON.stringify({_tag:'Request',id:'1',tag,payload,headers:[]}));
      socket.onerror = () => finish(Error('Could not open the T3 RPC connection.'));
      socket.onclose = () => finish(Error('T3 closed the RPC connection.'));
      socket.onmessage = event => {
        try {
          const reply=JSON.parse(event.data);
          for (const frame of [reply].flat()) {
            if (frame._tag!=='Exit' || frame.requestId!=='1') continue;
            if (frame.exit?._tag!=='Success') return finish(Error('T3 refused '+tag+': '+JSON.stringify(frame.exit?.cause).slice(0,320)));
            return finish(null,frame.exit.value);
          }
        } catch { finish(Error('T3 sent an unreadable RPC reply.')); }
      };
    });
  } finally {
    try { execFileSync(cli,['auth','session','revoke','--base-dir',home,session.sessionId],opts); }
    catch { /* The credential expires after one minute. */ }
  }
}

export function workspaceIsUnused(path) {
  return dbRead(db=>!db.prepare(`SELECT 1 FROM orchestration_v2_projection_threads
    WHERE deleted_at IS NULL AND json_extract(payload_json,'$.worktreePath')=? LIMIT 1`).get(path));
}
