#!/usr/bin/env python3
"""Guarded local Codex chat audit and deletion via the app-server API."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import select
import shutil
import subprocess
import sys
import time
from typing import Any, Iterable


SOURCE_KINDS = [
    "cli",
    "vscode",
    "exec",
    "appServer",
    "subAgent",
    "subAgentReview",
    "subAgentCompact",
    "subAgentThreadSpawn",
    "subAgentOther",
    "unknown",
]
UNFINISHED_GOALS = {"active", "paused", "blocked", "usageLimited", "budgetLimited"}


class CleanupError(RuntimeError):
    pass


class RpcError(CleanupError):
    pass


def codex_home() -> Path:
    return Path(os.environ.get("CODEX_HOME", str(Path.home() / ".codex"))).expanduser()


def find_codex_binary(explicit: str | None) -> str:
    if explicit:
        return explicit
    configured = os.environ.get("CODEX_BIN")
    if configured:
        return configured
    discovered = shutil.which("codex")
    if discovered:
        return discovered
    app_binary = Path("/Applications/ChatGPT.app/Contents/Resources/codex")
    if app_binary.is_file():
        return str(app_binary)
    raise CleanupError("Could not find the Codex binary. Pass --codex-bin explicitly.")


class AppServerClient:
    def __init__(self, binary: str, timeout: float = 60.0) -> None:
        self.binary = binary
        self.timeout = timeout
        self.process: subprocess.Popen[str] | None = None
        self.next_id = 1

    def __enter__(self) -> "AppServerClient":
        self.process = subprocess.Popen(
            [self.binary, "app-server", "--stdio"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1,
        )
        self.request(
            "initialize",
            {
                "clientInfo": {
                    "name": "codex-chat-cleanup",
                    "title": "Codex Chat Cleanup",
                    "version": "1.0.0",
                },
                "capabilities": {"experimentalApi": True},
            },
        )
        self.notify("initialized", {})
        return self

    def __exit__(self, exc_type: Any, exc: Any, traceback: Any) -> None:
        if not self.process:
            return
        if self.process.stdin:
            self.process.stdin.close()
        try:
            self.process.wait(timeout=2)
        except subprocess.TimeoutExpired:
            self.process.terminate()
            try:
                self.process.wait(timeout=2)
            except subprocess.TimeoutExpired:
                self.process.kill()
                self.process.wait(timeout=2)

    def _send(self, message: dict[str, Any]) -> None:
        if not self.process or not self.process.stdin:
            raise RpcError("App server is not running")
        self.process.stdin.write(json.dumps(message, separators=(",", ":")) + "\n")
        self.process.stdin.flush()

    def _read(self) -> dict[str, Any]:
        if not self.process or not self.process.stdout:
            raise RpcError("App server is not running")
        ready, _, _ = select.select([self.process.stdout], [], [], self.timeout)
        if not ready:
            raise RpcError(f"Timed out waiting {self.timeout:g}s for the app server")
        line = self.process.stdout.readline()
        if not line:
            details = ""
            if self.process.stderr:
                details = self.process.stderr.read().strip()
            raise RpcError(f"App server exited unexpectedly. {details}".strip())
        try:
            return json.loads(line)
        except json.JSONDecodeError as exc:
            raise RpcError(f"Invalid JSON from app server: {line[:200]!r}") from exc

    def request(self, method: str, params: dict[str, Any] | None = None) -> Any:
        request_id = self.next_id
        self.next_id += 1
        message: dict[str, Any] = {"method": method, "id": request_id}
        if params is not None:
            message["params"] = params
        self._send(message)
        while True:
            response = self._read()
            if response.get("id") != request_id:
                continue
            if "error" in response:
                error = response["error"]
                raise RpcError(f"{method} failed: {error}")
            return response.get("result")

    def notify(self, method: str, params: dict[str, Any] | None = None) -> None:
        message: dict[str, Any] = {"method": method}
        if params is not None:
            message["params"] = params
        self._send(message)

    def list_threads(
        self,
        archived: bool,
        ancestor_thread_id: str | None = None,
    ) -> list[dict[str, Any]]:
        cursor: str | None = None
        threads: list[dict[str, Any]] = []
        while True:
            params: dict[str, Any] = {
                "archived": archived,
                "cursor": cursor,
                "limit": 1000,
                "modelProviders": [],
                "sortDirection": "desc",
                "sortKey": "recency_at",
                "sourceKinds": SOURCE_KINDS,
                "useStateDbOnly": True,
            }
            if ancestor_thread_id:
                params["ancestorThreadId"] = ancestor_thread_id
            result = self.request("thread/list", params) or {}
            threads.extend(result.get("data") or [])
            cursor = result.get("nextCursor")
            if not cursor:
                return threads

    def list_inventory(self) -> dict[str, tuple[dict[str, Any], bool]]:
        inventory: dict[str, tuple[dict[str, Any], bool]] = {}
        for archived in (False, True):
            for thread in self.list_threads(archived=archived):
                inventory[thread["id"]] = (thread, archived)
        return inventory

    def list_descendants(self, thread_id: str) -> dict[str, tuple[dict[str, Any], bool]]:
        descendants: dict[str, tuple[dict[str, Any], bool]] = {}
        for archived in (False, True):
            for thread in self.list_threads(archived, ancestor_thread_id=thread_id):
                descendants[thread["id"]] = (thread, archived)
        return descendants

    def goal_status(self, thread_id: str) -> tuple[str | None, str | None]:
        try:
            result = self.request("thread/goal/get", {"threadId": thread_id}) or {}
        except RpcError as exc:
            return None, str(exc)
        goal = result.get("goal")
        return (goal or {}).get("status"), None

    def delete_thread(self, thread_id: str) -> None:
        self.request("thread/delete", {"threadId": thread_id})


def pinned_ids(home: Path) -> set[str]:
    state_path = home / ".codex-global-state.json"
    try:
        value = json.loads(state_path.read_text(encoding="utf-8"))
    except (FileNotFoundError, OSError, json.JSONDecodeError):
        return set()
    pinned = value.get("pinned-thread-ids", [])
    return {item for item in pinned if isinstance(item, str)}


def current_thread_id(explicit: str | None) -> str | None:
    return explicit or os.environ.get("CODEX_THREAD_ID")


def safe_size(path_value: Any, home: Path) -> int | None:
    if not isinstance(path_value, str) or not path_value:
        return None
    path = Path(path_value).expanduser()
    try:
        resolved = path.resolve(strict=False)
        allowed = [
            (home / "sessions").resolve(strict=False),
            (home / "archived_sessions").resolve(strict=False),
        ]
        if not any(resolved == root or root in resolved.parents for root in allowed):
            return None
        if resolved.suffix not in {".jsonl", ".zst"} or not resolved.is_file():
            return None
        return resolved.stat().st_size
    except OSError:
        return None


def status_type(thread: dict[str, Any]) -> str:
    status = thread.get("status") or {}
    return status.get("type", "unknown") if isinstance(status, dict) else str(status)


def compact_title(thread: dict[str, Any]) -> str:
    value = thread.get("name") or thread.get("preview") or "Untitled thread"
    return " ".join(str(value).split())[:160]


def age_days(thread: dict[str, Any], now: int) -> tuple[int, int]:
    last_used = thread.get("recencyAt")
    if not isinstance(last_used, int):
        last_used = thread.get("updatedAt")
    if not isinstance(last_used, int):
        last_used = thread.get("createdAt")
    if not isinstance(last_used, int):
        last_used = now
    return max(0, (now - last_used) // 86400), last_used


def base_record(
    thread: dict[str, Any],
    archived: bool,
    home: Path,
    now: int,
) -> dict[str, Any]:
    days, last_used = age_days(thread, now)
    return {
        "id": thread["id"],
        "title": compact_title(thread),
        "archived": archived,
        "ageDays": days,
        "lastUsedAt": last_used,
        "createdAt": thread.get("createdAt"),
        "updatedAt": thread.get("updatedAt"),
        "recencyAt": thread.get("recencyAt"),
        "sizeBytes": safe_size(thread.get("path"), home),
        "status": status_type(thread),
        "cwd": thread.get("cwd"),
        "parentThreadId": thread.get("parentThreadId"),
        "source": thread.get("source"),
        "goalStatus": None,
        "goalCheckError": None,
        "reasons": [],
        "warnings": [],
        "protections": [],
    }


def add_protections(
    record: dict[str, Any],
    current_id: str | None,
    pinned: set[str],
    protected_ids: set[str],
) -> None:
    thread_id = record["id"]
    if current_id and thread_id == current_id:
        record["protections"].append("calling thread")
    if thread_id in pinned:
        record["protections"].append("pinned")
    if thread_id in protected_ids:
        record["protections"].append("reported active by Codex Desktop")
    if record["status"] == "active":
        record["protections"].append("active in app server")
    if record["status"] == "systemError":
        record["protections"].append("inconsistent runtime state")


def check_goal(client: AppServerClient, record: dict[str, Any]) -> None:
    status, error = client.goal_status(record["id"])
    record["goalStatus"] = status
    record["goalCheckError"] = error
    if error:
        record["protections"].append("goal state could not be verified")
    elif status in UNFINISHED_GOALS:
        record["protections"].append(f"unfinished goal: {status}")


def audit_inventory(
    client: AppServerClient,
    inventory: dict[str, tuple[dict[str, Any], bool]],
    home: Path,
    now: int,
    archived_days: int,
    unarchived_days: int,
    large_bytes: int,
    current_id: str | None,
    protected_ids: set[str],
) -> dict[str, Any]:
    pinned = pinned_ids(home)
    recommended: list[dict[str, Any]] = []
    review: list[dict[str, Any]] = []
    protected: list[dict[str, Any]] = []
    ignored_count = 0
    total_bytes = 0

    for thread, archived in inventory.values():
        record = base_record(thread, archived, home, now)
        add_protections(record, current_id, pinned, protected_ids)
        old_enough = record["ageDays"] >= (archived_days if archived else unarchived_days)
        is_large = (record["sizeBytes"] or 0) >= large_bytes
        if old_enough:
            record["reasons"].append(
                f"{'archived' if archived else 'unarchived'} and untouched for {record['ageDays']} days"
            )
        if is_large:
            record["reasons"].append("large local history")
        if not old_enough and not is_large:
            ignored_count += 1
            continue
        check_goal(client, record)
        if record["protections"]:
            protected.append(record)
        elif old_enough:
            recommended.append(record)
        else:
            record["warnings"].append("size alone is not a deletion recommendation")
            review.append(record)
        total_bytes += record["sizeBytes"] or 0

    key = lambda item: (item["sizeBytes"] or 0, item["ageDays"])
    recommended.sort(key=key, reverse=True)
    review.sort(key=key, reverse=True)
    protected.sort(key=key, reverse=True)
    return {
        "generatedAt": now,
        "mode": "audit",
        "policy": {
            "archivedDays": archived_days,
            "unarchivedDays": unarchived_days,
            "largeBytes": large_bytes,
        },
        "summary": {
            "threadCount": len(inventory),
            "recommendedCount": len(recommended),
            "reviewCount": len(review),
            "protectedCount": len(protected),
            "ignoredCount": ignored_count,
            "visibleCandidateBytes": total_bytes,
        },
        "recommended": recommended,
        "review": review,
        "protected": protected,
    }


def unique(values: Iterable[str]) -> list[str]:
    return sorted(set(values))


def build_plan(
    client: AppServerClient,
    selected_ids: list[str],
    home: Path,
    now: int,
    current_id: str | None,
    protected_ids: set[str],
    runtime_scan_complete: bool,
) -> dict[str, Any]:
    if not runtime_scan_complete:
        raise CleanupError("Refusing to plan deletion without --runtime-scan-complete")
    inventory = client.list_inventory()
    selected = unique(selected_ids)
    missing = [thread_id for thread_id in selected if thread_id not in inventory]
    if missing:
        raise CleanupError(f"Unknown or unavailable thread IDs: {', '.join(missing)}")

    descendants_by_root: dict[str, set[str]] = {}
    for thread_id in selected:
        found = client.list_descendants(thread_id)
        descendants_by_root[thread_id] = set(found)
        inventory.update(found)
    roots = [
        thread_id
        for thread_id in selected
        if not any(
            thread_id in descendants_by_root[other]
            for other in selected
            if other != thread_id
        )
    ]
    expanded_ids = set(roots)
    for root in roots:
        expanded_ids.update(descendants_by_root[root])

    pinned = pinned_ids(home)
    records: list[dict[str, Any]] = []
    for thread_id in sorted(expanded_ids):
        thread, archived = inventory[thread_id]
        record = base_record(thread, archived, home, now)
        add_protections(record, current_id, pinned, protected_ids)
        check_goal(client, record)
        if not archived:
            record["warnings"].append("unarchived")
        if record["ageDays"] < 30:
            record["warnings"].append("used within 30 days")
        records.append(record)

    blockers = unique(
        f"{record['id']}: {protection}"
        for record in records
        for protection in record["protections"]
    )
    warnings = unique(
        f"{record['id']}: {warning}"
        for record in records
        for warning in record["warnings"]
    )
    snapshot = {
        "rootIds": sorted(roots),
        "threads": [
            {
                "id": record["id"],
                "archived": record["archived"],
                "recencyAt": record["recencyAt"],
                "updatedAt": record["updatedAt"],
                "sizeBytes": record["sizeBytes"],
                "status": record["status"],
                "parentThreadId": record["parentThreadId"],
                "goalStatus": record["goalStatus"],
                "protections": record["protections"],
            }
            for record in records
        ],
    }
    digest = hashlib.sha256(
        json.dumps(snapshot, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()[:16].upper()
    total_bytes = sum(record["sizeBytes"] or 0 for record in records)
    return {
        "generatedAt": now,
        "mode": "plan",
        "rootIds": sorted(roots),
        "selectedIds": selected,
        "threadCount": len(records),
        "descendantCount": len(records) - len(roots),
        "totalBytes": total_bytes,
        "blockers": blockers,
        "warnings": warnings,
        "confirmationToken": None if blockers else f"DELETE-{digest}",
        "threads": records,
    }


def run_delete(
    client: AppServerClient,
    args: argparse.Namespace,
    home: Path,
) -> dict[str, Any]:
    plan = build_plan(
        client=client,
        selected_ids=args.thread_ids,
        home=home,
        now=int(time.time()),
        current_id=current_thread_id(args.current_thread_id),
        protected_ids=set(args.protect_thread),
        runtime_scan_complete=args.runtime_scan_complete,
    )
    if plan["blockers"]:
        raise CleanupError("Deletion plan is blocked: " + "; ".join(plan["blockers"]))
    if args.confirm != plan["confirmationToken"]:
        raise CleanupError(
            "Confirmation token does not match the current plan. Re-run plan and review changes."
        )

    deleted_roots: list[str] = []
    failure: dict[str, str] | None = None
    for thread_id in plan["rootIds"]:
        try:
            client.delete_thread(thread_id)
            deleted_roots.append(thread_id)
        except RpcError as exc:
            failure = {"threadId": thread_id, "error": str(exc)}
            break

    remaining_inventory = client.list_inventory()
    planned_ids = {record["id"] for record in plan["threads"]}
    remaining = sorted(planned_ids.intersection(remaining_inventory))
    return {
        "mode": "delete",
        "deletedRootIds": deleted_roots,
        "plannedThreadCount": plan["threadCount"],
        "plannedDescendantCount": plan["descendantCount"],
        "estimatedBytesReclaimed": plan["totalBytes"],
        "remainingThreadIds": remaining,
        "failure": failure,
        "verified": failure is None and not remaining,
    }


def add_connection_options(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--codex-bin", help="Path to the Codex binary")
    parser.add_argument("--current-thread-id", help="Calling thread ID; defaults to CODEX_THREAD_ID")
    parser.add_argument(
        "--protect-thread",
        action="append",
        default=[],
        help="Thread ID reported active by the Codex app; repeat as needed",
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Safely audit and delete local Codex chats through app-server"
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    audit = subparsers.add_parser("audit", help="Read-only stale/large chat audit")
    add_connection_options(audit)
    audit.add_argument("--archived-days", type=int, default=30)
    audit.add_argument("--unarchived-days", type=int, default=90)
    audit.add_argument("--large-mb", type=int, default=100)
    audit.add_argument("--summary-only", action="store_true")

    plan = subparsers.add_parser("plan", help="Build an immutable deletion plan")
    add_connection_options(plan)
    plan.add_argument("thread_ids", nargs="+")
    plan.add_argument("--runtime-scan-complete", action="store_true")

    delete = subparsers.add_parser("delete", help="Execute a confirmed deletion plan")
    add_connection_options(delete)
    delete.add_argument("thread_ids", nargs="+")
    delete.add_argument("--runtime-scan-complete", action="store_true")
    delete.add_argument("--confirm", required=True)
    return parser


def validate_thresholds(args: argparse.Namespace) -> None:
    for name in ("archived_days", "unarchived_days", "large_mb"):
        if hasattr(args, name) and getattr(args, name) < 0:
            raise CleanupError(f"--{name.replace('_', '-')} must be non-negative")


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        validate_thresholds(args)
        home = codex_home()
        binary = find_codex_binary(args.codex_bin)
        with AppServerClient(binary) as client:
            if args.command == "audit":
                result = audit_inventory(
                    client=client,
                    inventory=client.list_inventory(),
                    home=home,
                    now=int(time.time()),
                    archived_days=args.archived_days,
                    unarchived_days=args.unarchived_days,
                    large_bytes=args.large_mb * 1024 * 1024,
                    current_id=current_thread_id(args.current_thread_id),
                    protected_ids=set(args.protect_thread),
                )
                if args.summary_only:
                    result = {"mode": "audit", "summary": result["summary"]}
            elif args.command == "plan":
                result = build_plan(
                    client=client,
                    selected_ids=args.thread_ids,
                    home=home,
                    now=int(time.time()),
                    current_id=current_thread_id(args.current_thread_id),
                    protected_ids=set(args.protect_thread),
                    runtime_scan_complete=args.runtime_scan_complete,
                )
            else:
                result = run_delete(client, args, home)
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0 if result.get("verified", True) else 1
    except (CleanupError, OSError) as exc:
        print(json.dumps({"error": str(exc)}, indent=2), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
