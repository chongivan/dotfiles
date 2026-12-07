"""Retire one reviewed worker after the parent archives it through Codex Desktop."""
import json
import os
from pathlib import Path
import sqlite3
import sys
from contextlib import closing
from uuid import UUID


def rows(path, query, thread_id):
    with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as db:
        return db.execute(query, (thread_id,)).fetchall()


def retire(home, project, worker, api):
    if worker == os.environ.get("CODEX_THREAD_ID"):
        raise ValueError("Refusing to retire the calling chat")
    state = home / "state_5.sqlite"
    catalog = home / "sqlite" / "codex.db"
    lookup = "SELECT archived, cwd, rollout_path FROM threads WHERE id=?"
    sidebar = "SELECT 1 FROM local_thread_catalog WHERE host_id='local' AND thread_id=?"
    records = rows(state, lookup, worker)
    rows(catalog, sidebar, worker)  # Confirm the catalog can be verified before deletion.
    if records:
        archived, cwd, path = records[0]
        if archived != 1 or Path(cwd).resolve() != project.resolve():
            raise ValueError("Worker must be archived in the current project")
        if not path or not Path(path).is_file():
            raise ValueError("Archived transcript is missing")
        pins = json.loads((home / ".codex-global-state.json").read_text())
        if worker in pins.get("pinned-thread-ids", []):
            raise ValueError("Worker is pinned")
        goals = rows(home / "goals_1.sqlite", "SELECT status FROM thread_goals WHERE thread_id=?", worker)
        if any(status != "complete" for status, in goals) or api.list_descendants(worker):
            raise ValueError("Worker has an unfinished goal or descendants")
        api.delete_thread(worker)
        if Path(path).exists():
            raise RuntimeError("Transcript still exists")
    if rows(state, lookup, worker) or rows(catalog, sidebar, worker):
        raise RuntimeError("Thread or sidebar catalog entry still exists")
    print(f"{worker}: absent from local history and sidebar catalog")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: retire.py WORKER_UUID")
    worker = str(UUID(sys.argv[1]))
    # Reuse the installed transport for the public app-server protocol.
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "codex-chat-cleanup/scripts"))
    from chat_cleanup import AppServerClient, codex_home, find_codex_binary

    with AppServerClient(find_codex_binary(None)) as client:
        retire(codex_home().resolve(), Path.cwd().resolve(), worker, client)
