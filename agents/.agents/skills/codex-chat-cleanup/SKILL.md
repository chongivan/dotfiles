---
name: codex-chat-cleanup
description: Safely audit and permanently delete stale local Codex chats to reclaim disk space. Use when the user asks to find abandoned, old, archived, inactive, oversized, or space-consuming Codex chats; review Codex session storage; or clean local Codex chat history. Always audit first and require a clear natural-language confirmation before deletion.
---

# Codex Chat Cleanup

Audit local Codex chats, present a numbered review list, and delete only an explicitly confirmed batch through Codex's supported `thread/delete` API.

## Safety rules

- Treat `audit` as the default operation. It is read-only.
- Never delete or edit files under `~/.codex/sessions`, `archived_sessions`, or Codex SQLite databases directly.
- Never interpret unarchived as running. Use runtime status separately from archive state.
- Protect the calling thread, pinned threads, every currently running thread, threads with unfinished goals, and threads with inconsistent state.
- Display all spawned descendants because deleting a parent also deletes them.
- Require two user decisions: selection from the audit, then a clear natural-language confirmation after the deletion plan is shown.
- Never require the user to copy, type, or repeat a generated token. The script's `confirmationToken` is an internal plan-integrity value that the agent retains and passes automatically.
- Never schedule unattended deletion. A recurring task may run `audit` only.
- Describe this as local disk cleanup. Do not promise account-side or forensic deletion.

## Workflow

Resolve the script path relative to this skill directory:

```bash
python3 scripts/chat_cleanup.py ...
```

### 1. Audit

Run:

```bash
python3 scripts/chat_cleanup.py audit
```

Defaults:

- Recommend archived threads untouched for at least 30 days.
- Recommend unarchived threads untouched for at least 90 days.
- Flag any thread at least 100 MB for review, but do not recommend deletion from size alone.
- Use Codex `recencyAt`, falling back to `updatedAt` and `createdAt`.

Present a compact numbered table with title, archive state, last-used age, size, reason, and protection/warning state. Do not expose raw thread IDs unless needed for disambiguation. Keep the number-to-ID mapping for the current conversation only.

If the user changes thresholds, pass `--archived-days`, `--unarchived-days`, or `--large-mb`.

### 2. Build a deletion plan

After the user selects rows, obtain an authoritative runtime snapshot with the Codex app `list_threads` tool. Collect every local thread whose status is `active`. If that tool is unavailable or any local-host result is unavailable, stop at audit and explain that deletion cannot be verified safely.

Run `plan`, passing the selected IDs and every active ID:

```bash
python3 scripts/chat_cleanup.py plan THREAD_ID... \
  --runtime-scan-complete \
  --protect-thread ACTIVE_THREAD_ID
```

Pass `--protect-thread` once per active thread. The script automatically protects `CODEX_THREAD_ID` and pinned IDs.

If `blockers` is non-empty, do not offer deletion. Otherwise show:

- Root thread count.
- Total thread count including descendants.
- Estimated bytes reclaimed.
- Any recent-thread or unarchived-thread warnings.
- A plain-language request for final confirmation. Do not expose the internal `confirmationToken` unless troubleshooting requires it.

Treat an unambiguous follow-up such as “yes,” “proceed,” “do it,” “just do it,” or “confirm deletion” as final confirmation. The original selection message is selection approval only; ask once for final confirmation after showing the plan.

### 3. Delete the confirmed batch

After the user gives clear natural-language final confirmation, call `list_threads` again, rebuild the active-ID protection list, and pass the retained internal token automatically. Run:

```bash
python3 scripts/chat_cleanup.py delete THREAD_ID... \
  --runtime-scan-complete \
  --protect-thread ACTIVE_THREAD_ID \
  --confirm DELETE-0123456789ABCDEF
```

The script recomputes the full plan. It refuses deletion if the token changed, a selected thread became protected, descendants changed, or metadata changed. Report deleted roots, included descendants, estimated reclaimed space, verification results, and any failures.

Recommend refreshing or restarting Codex after a successful batch so the sidebar reloads local state.

## Interpretation

- `recommended`: old enough under the default or user-supplied policy and not protected.
- `review`: large or noteworthy, but not automatically recommended.
- `protected`: never delete in the current run.
- `ignoredCount`: threads that did not meet audit thresholds.

When the user says “delete those” while selecting candidates, treat that as selection approval only. Generate and show the plan, then ask once for natural-language final confirmation. Never make the user handle the internal token.
