#!/usr/bin/env python3
"""Read-only discovery of local Codex projects and threads. Never sends messages."""
import argparse
import json
import os
from pathlib import Path
import sqlite3
import sys


def connect(home):
    candidates = sorted(home.glob('state_*.sqlite'), key=lambda p: int(p.stem.split('_')[-1]) if p.stem.split('_')[-1].isdigit() else -1, reverse=True)
    for path in candidates:
        db = sqlite3.connect(path.resolve().as_uri() + '?mode=ro', uri=True, timeout=5)
        db.row_factory = sqlite3.Row
        db.execute('PRAGMA query_only=ON')
        cols = {r[1] for r in db.execute('PRAGMA table_info(threads)')}
        if {'id', 'title', 'cwd', 'updated_at'}.issubset(cols):
            return db, cols
        db.close()
    raise RuntimeError('No supported local Codex threads database. Inspect session_index.jsonl read-only for titles and IDs; it does not establish project membership. Do not create or modify a database.')


def catalog(home, mode, query='', project=None, cwd=None, include_archived=False, limit=30, thread_id=None):
    db, cols = connect(home)
    try:
        tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        has_projects = 'projects' in tables and 'project_id' in cols
        if mode == 'projects':
            if not has_projects:
                raise RuntimeError('This database lacks project membership. Use chats with --cwd, and describe these as working-directory groups, not app projects.')
            sql = """SELECT p.id,p.name,count(t.id) AS chat_count,
              group_concat(DISTINCT t.cwd) AS working_directories
              FROM projects p LEFT JOIN threads t ON t.project_id=p.id"""
            if 'archived' in cols and not include_archived:
                sql += ' AND t.archived=0'
            sql += " WHERE instr(lower(p.name),lower(?))>0 OR p.id=? GROUP BY p.id,p.name ORDER BY p.name LIMIT ?"
            return [dict(r) for r in db.execute(sql, (query, query, limit))]
        fields = [f't.{c}' for c in ['id','title','name','cwd','project_id','updated_at','archived','source','rollout_path','history_mode'] if c in cols]
        sql = 'SELECT '+','.join(fields)
        if has_projects:
            sql += ',p.name AS project_name FROM threads t LEFT JOIN projects p ON p.id=t.project_id'
        else:
            sql += ' FROM threads t'
        where, args = [], []
        if mode == 'show':
            where.append('t.id=?'); args.append(thread_id)
        else:
            where.append('(instr(lower(t.title),lower(?))>0 OR t.id=?'+(' OR instr(lower(coalesce(t.name,\'\')),lower(?))>0' if 'name' in cols else '')+')')
            args.extend([query,query])
            if 'name' in cols: args.append(query)
            if not include_archived and 'archived' in cols: where.append('t.archived=0')
        if project:
            if not has_projects: raise RuntimeError('Project filtering is unavailable in this database.')
            where.append('t.project_id=?');args.append(project)
        if cwd:
            where.append('t.cwd=?');args.append(str(Path(cwd).expanduser()))
        sql += ' WHERE '+' AND '.join(where)+' ORDER BY t.updated_at DESC LIMIT ?'
        args.append(limit)
        return [dict(r) for r in db.execute(sql,args)]
    finally:
        db.close()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--home',default=os.environ.get('CODEX_HOME',str(Path.home()/'.codex')))
    p.add_argument('--include-archived',action='store_true')
    p.add_argument('--limit',type=int,default=30)
    sub=p.add_subparsers(dest='mode',required=True)
    sub.add_parser('projects').add_argument('query',nargs='?',default='')
    c=sub.add_parser('chats');c.add_argument('query',nargs='?',default='');c.add_argument('--project');c.add_argument('--cwd')
    sub.add_parser('show').add_argument('id')
    a=p.parse_args()
    try:
        if not 1<=a.limit<=500: raise ValueError('limit must be between 1 and 500')
        result=catalog(Path(a.home).expanduser(),a.mode,getattr(a,'query',''),getattr(a,'project',None),getattr(a,'cwd',None),a.include_archived,a.limit,getattr(a,'id',None))
        print(json.dumps({'scope':'local Codex database only','results':result},indent=2))
    except (sqlite3.Error,OSError,RuntimeError,ValueError) as e:
        print(json.dumps({'error':str(e)}),file=sys.stderr);sys.exit(1)

if __name__=='__main__': main()
