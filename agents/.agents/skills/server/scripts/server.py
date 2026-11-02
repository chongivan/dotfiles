#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import re
import shlex
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

ROOT_MARKERS = (
    "package.json",
    "vite.config.ts",
    "vite.config.js",
    "vite.config.mjs",
    "astro.config.mjs",
    "astro.config.js",
    "next.config.js",
    "next.config.mjs",
    "mix.exs",
    "pyproject.toml",
    "Cargo.toml",
    "go.mod",
    "Makefile",
)
SERVER_RE = re.compile(
    r"(vite|next|astro|nuxt|svelte-kit|webpack|rspack|parcel|remix|vinxi|storybook|wrangler|hono|tsx|ts-node|nodemon|npm\s+run\s+dev|pnpm\s+(run\s+)?dev|yarn\s+dev|bun\s+run\s+dev|bun\s+dev|mix\s+phx\.server|phoenix|uvicorn|gunicorn|flask|fastapi|manage\.py\s+runserver|php\s+artisan\s+serve)",
    re.I,
)
URL_RE = re.compile(r"https?://(?:localhost|127\.0\.0\.1|0\.0\.0\.0|\[::1\])[^\s)>'\"]+")


def run_text(cmd: list[str]) -> str:
    try:
        return subprocess.check_output(cmd, text=True, stderr=subprocess.DEVNULL)
    except Exception:
        return ""


def project_root(cwd: Path) -> Path:
    current = cwd.resolve()
    for path in (current, *current.parents):
        if any((path / marker).exists() for marker in ROOT_MARKERS):
            return path
    return current


def is_under(path: str | Path | None, root: Path) -> bool:
    if not path:
        return False
    try:
        Path(path).resolve().relative_to(root.resolve())
        return True
    except Exception:
        return False


def package_manager(root: Path) -> str:
    if (root / "bun.lockb").exists() or (root / "bun.lock").exists():
        return "bun"
    if (root / "pnpm-lock.yaml").exists():
        return "pnpm"
    if (root / "yarn.lock").exists():
        return "yarn"
    return "npm"


def detect_command(root: Path, override: str | None = None) -> list[str] | None:
    if override:
        return shlex.split(override)

    package_json = root / "package.json"
    if package_json.exists():
        data = json.loads(package_json.read_text(encoding="utf-8"))
        scripts = data.get("scripts") or {}
        pm = package_manager(root)
        if "dev" in scripts:
            if pm == "yarn":
                return ["yarn", "dev"]
            return [pm, "run", "dev"]
        if "start" in scripts:
            if pm == "yarn":
                return ["yarn", "start"]
            return [pm, "run", "start"]

    if (root / "mix.exs").exists():
        return ["mix", "phx.server"]

    makefile = root / "Makefile"
    if makefile.exists():
        text = makefile.read_text(encoding="utf-8", errors="ignore")
        if re.search(r"^dev\s*:", text, re.M):
            return ["make", "dev"]

    return None


def ps_table() -> dict[int, dict[str, object]]:
    out = run_text(["ps", "-axo", "pid=,ppid=,command="])
    table: dict[int, dict[str, object]] = {}
    for line in out.splitlines():
        parts = line.strip().split(None, 2)
        if len(parts) < 2:
            continue
        try:
            pid = int(parts[0])
            ppid = int(parts[1])
        except ValueError:
            continue
        table[pid] = {"ppid": ppid, "cmd": parts[2] if len(parts) > 2 else ""}
    return table


def listening_pids() -> set[int]:
    if not shutil.which("lsof"):
        return set()
    out = run_text(["lsof", "-nP", "-iTCP", "-sTCP:LISTEN", "-Fpcn"])
    pids: set[int] = set()
    current: int | None = None
    for line in out.splitlines():
        if line.startswith("p"):
            try:
                current = int(line[1:])
            except ValueError:
                current = None
        elif line.startswith("n") and current is not None:
            pids.add(current)
    return pids


def cwd_for_pid(pid: int) -> str | None:
    if not shutil.which("lsof"):
        return None
    out = run_text(["lsof", "-a", "-p", str(pid), "-d", "cwd", "-Fn"])
    for line in out.splitlines():
        if line.startswith("n"):
            return line[1:]
    return None


def descendants(pid: int, table: dict[int, dict[str, object]]) -> set[int]:
    children_by_parent: dict[int, list[int]] = {}
    for child, info in table.items():
        children_by_parent.setdefault(int(info["ppid"]), []).append(child)
    found: set[int] = set()
    stack = list(children_by_parent.get(pid, []))
    while stack:
        child = stack.pop()
        if child in found:
            continue
        found.add(child)
        stack.extend(children_by_parent.get(child, []))
    return found


def ancestors(pid: int, table: dict[int, dict[str, object]]) -> list[int]:
    result: list[int] = []
    seen = {pid}
    current = pid
    while current in table:
        parent = int(table[current]["ppid"])
        if parent <= 1 or parent in seen:
            break
        result.append(parent)
        seen.add(parent)
        current = parent
    return result


def candidate_pids(root: Path, table: dict[int, dict[str, object]]) -> dict[int, str]:
    own = {os.getpid(), os.getppid()}
    cwd_cache: dict[int, str | None] = {}

    def pid_cwd(pid: int) -> str | None:
        if pid not in cwd_cache:
            cwd_cache[pid] = cwd_for_pid(pid)
        return cwd_cache[pid]

    candidates: dict[int, str] = {}
    for pid in listening_pids():
        if pid in own or pid not in table:
            continue
        cmd = str(table[pid]["cmd"])
        cwd = pid_cwd(pid)
        belongs = is_under(cwd, root) or str(root) in cmd
        if belongs and SERVER_RE.search(cmd):
            candidates[pid] = f"listening server: {cmd}"
            for child in descendants(pid, table):
                if child not in own:
                    candidates[child] = f"child of {pid}: {table.get(child, {}).get('cmd', '')}"
            for parent in ancestors(pid, table):
                pcmd = str(table.get(parent, {}).get("cmd", ""))
                pcwd = pid_cwd(parent)
                if parent not in own and (is_under(pcwd, root) or str(root) in pcmd) and SERVER_RE.search(pcmd):
                    candidates[parent] = f"parent of {pid}: {pcmd}"

    for pid, info in table.items():
        if pid in own or pid in candidates:
            continue
        cmd = str(info["cmd"])
        cwd = pid_cwd(pid)
        if (is_under(cwd, root) or str(root) in cmd) and SERVER_RE.search(cmd):
            candidates[pid] = f"project dev command: {cmd}"
            for child in descendants(pid, table):
                if child not in own:
                    candidates[child] = f"child of {pid}: {table.get(child, {}).get('cmd', '')}"

    pid_file = root / ".codex" / "server.pid"
    if pid_file.exists():
        try:
            old_pid = int(pid_file.read_text(encoding="utf-8").strip().split()[0])
            if old_pid not in own and old_pid in table:
                candidates[old_pid] = f"previous /server pid: {table[old_pid]['cmd']}"
                for child in descendants(old_pid, table):
                    if child not in own:
                        candidates[child] = f"child of previous /server pid {old_pid}: {table.get(child, {}).get('cmd', '')}"
        except Exception:
            pass

    return dict(sorted(candidates.items()))


def alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True


def kill_pids(candidates: dict[int, str], table: dict[int, dict[str, object]]) -> list[int]:
    if not candidates:
        return []
    depths: dict[int, int] = {}
    for pid in candidates:
        depth = 0
        current = pid
        seen = {pid}
        while current in table:
            parent = int(table[current]["ppid"])
            if parent not in candidates or parent in seen:
                break
            depth += 1
            seen.add(parent)
            current = parent
        depths[pid] = depth

    ordered = sorted(candidates, key=lambda p: depths.get(p, 0), reverse=True)
    killed: list[int] = []
    for sig in (signal.SIGTERM, signal.SIGKILL):
        for pid in ordered:
            if not alive(pid):
                continue
            try:
                os.kill(pid, sig)
                if sig == signal.SIGTERM:
                    killed.append(pid)
            except ProcessLookupError:
                pass
            except PermissionError as exc:
                print(f"warning: no permission to kill pid {pid}: {exc}", file=sys.stderr)
        time.sleep(1.0 if sig == signal.SIGTERM else 0.15)
    return killed


def read_url(log_path: Path) -> str | None:
    if not log_path.exists():
        return None
    text = log_path.read_text(encoding="utf-8", errors="ignore")[-8000:]
    matches = URL_RE.findall(text)
    if not matches:
        return None
    url = matches[-1].rstrip("/")
    return url.replace("0.0.0.0", "127.0.0.1")


def tail(path: Path, lines: int = 30) -> str:
    if not path.exists():
        return ""
    data = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    return "\n".join(data[-lines:])


def main() -> int:
    parser = argparse.ArgumentParser(description="Restart the current project's local dev server.")
    parser.add_argument("--cwd", default=os.getcwd(), help="Directory the skill was invoked from")
    parser.add_argument("--command", help="Override auto-detected start command, e.g. 'npm run dev'")
    parser.add_argument("--dry-run", action="store_true", help="Show detected root, command, and kill candidates without changing processes")
    parser.add_argument("--no-start", action="store_true", help="Kill matching servers but do not start a new one")
    args = parser.parse_args()

    root = project_root(Path(args.cwd))
    command = detect_command(root, args.command)
    table = ps_table()
    candidates = candidate_pids(root, table)

    print(f"Project root: {root}")
    print(f"Start command: {' '.join(command) if command else '(not detected)'}")
    if candidates:
        print("Kill candidates:")
        for pid, reason in candidates.items():
            print(f"  {pid}: {reason}")
    else:
        print("Kill candidates: none")

    if args.dry_run:
        return 0

    killed = kill_pids(candidates, table)
    print(f"Killed PIDs: {', '.join(map(str, killed)) if killed else 'none'}")

    if args.no_start:
        return 0

    if not command:
        print("No start command detected. Pass --command or choose the project server command.", file=sys.stderr)
        return 2

    codex_dir = root / ".codex"
    codex_dir.mkdir(exist_ok=True)
    log_path = codex_dir / "server.log"
    pid_path = codex_dir / "server.pid"
    log = log_path.open("ab")
    log.write(f"\n\n--- /server start {time.strftime('%Y-%m-%d %H:%M:%S')} ---\n".encode())
    log.flush()

    proc = subprocess.Popen(
        command,
        cwd=str(root),
        stdin=subprocess.DEVNULL,
        stdout=log,
        stderr=subprocess.STDOUT,
        start_new_session=True,
    )
    pid_path.write_text(str(proc.pid), encoding="utf-8")
    time.sleep(1.5)
    code = proc.poll()
    if code is not None:
        print(f"Server exited immediately with code {code}.", file=sys.stderr)
        print(tail(log_path), file=sys.stderr)
        return code or 1

    print(f"Started PID: {proc.pid}")
    print(f"Log: {log_path}")
    url = read_url(log_path)
    if url:
        print(f"URL: {url}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
