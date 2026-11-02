---
name: codex-bridge
description: Search local Codex projects and chats, find an exact conversation ID, and send authorized messages or follow-ups to that existing conversation from Claude Code. Use when Ivan asks to find, consult, or talk to a Codex chat.
---

# Talk to an existing Codex chat

Use local read-only discovery and the official Codex CLI. This skill does not depend on T3, Buzz, or the Codex-for-Claude plugin. It does not itself grant authority to send messages: finding a chat is read-only; send when the user asks to contact it. An instruction to discuss with a selected chat authorizes the necessary follow-ups within that scope.

## Find projects and chats

The helper `scripts/catalog.py` beside this skill uses Python 3's standard library and opens Codex's SQLite database read-only. Honor the user's intended CODEX_HOME; normally it is `~/.codex`. Never print authentication files or dump unrelated transcripts.

On Ivan's Mac:

```sh
/usr/bin/python3 ~/.claude/skills/codex-bridge/scripts/catalog.py projects "project name"
/usr/bin/python3 ~/.claude/skills/codex-bridge/scripts/catalog.py chats --project "EXACT_PROJECT_ID"
/usr/bin/python3 ~/.claude/skills/codex-bridge/scripts/catalog.py chats "chat title fragment"
/usr/bin/python3 ~/.claude/skills/codex-bridge/scripts/catalog.py show "EXACT_THREAD_UUID"
```

Global options precede the subcommand: `--include-archived`, `--limit 100`, or `--home /absolute/codex/home`. For chats grouped by working directory, use `chats --cwd /absolute/path`. Working directories and saved app projects are different concepts: use project_id when available. Results include title, optional name, UUID, cwd, project name, archive state, timestamp and rollout path.

Show concise candidates using the actual title/name, project, last update and UUID. Match the user's description; do not use recency alone. If the intended chat is ambiguous, ask the user to select. Once selected, pin the UUID for this conversation and all follow-ups. Resolve its metadata again before sending. Do not use `--last`, a fuzzy title as the resume argument, or create/fork a replacement chat silently.

The local database schema is internal, not a stable public API. If the helper reports an unsupported schema, inspect table columns read-only and adapt it or fall back to `~/.codex/session_index.jsonl`. The JSONL index provides `id`, `thread_name`, and `updated_at`; deduplicate each ID by newest timestamp. It cannot reliably establish app project membership. Do not claim the local catalog includes remote-host or cloud-only chats; cached records do not prove a remote chat is locally resumable.

## Installed bridge on Ivan's Mac

As of 2026-10-15, @minhspark/codex-mcp-bridge 1.22.3 is installed. Claude Code has a user-scope MCP server named `codex-bridge`; Codex has `codex-native-relay` and `claude-bridge`. Desktop-only mode is enabled, external app-server fallback is disabled, and allowed roots are `*`, explicitly authorized by Ivan for all current and future local projects.

Prefer the installed MCP tools over CLI queue. In the actual Claude Code session, call `codex_bridge_status` for the intended cwd first. It must verify the sender and the native relay. The installer verified native relay connectivity from a diagnostic process, but has not verified sender identity or sent a message from Claude itself.

If tools are missing, reconnect `codex-bridge` through `/mcp` in the existing Claude Code chat. If necessary, restart Claude after saving work. Do not replace the target Codex chat. `SENDER_UNVERIFIED` from a shell diagnostic is not proof the registration is broken, because the process was not launched by Claude. The same error inside Claude requires registration/session troubleshooting; never spoof a sender.

Resolve the chosen chat, then use `send_to_codex_thread`. Follow the actual tool schema. Retain the returned `deliveryId`; when instructed, use `wait_codex_reply` with that ID until a correlated reply or a reported blocker. Do not send the prompt again while waiting. The native bridge checks sender project membership, so use the Claude Code session working in the same project. The directory allowlist covers all current and future local projects. Sender identity and the bridge's separate same-project checks still apply; do not bypass them or claim this enables remote hosts.

## Send to a chat while Codex stays open

Do not use `codex exec resume` to message a Desktop-owned chat. It launches another execution owner and can fail with `already has an active writer`, even when the chat is idle. Idle does not mean the writer lock is released. Do not delete locks, kill the app, fork a replacement, or require Ivan to close Codex as the normal workflow.

Select the transport actually available:

1. If a configured native desktop bridge exposes a send tool, use its documented exact-ID targeting and receipt/status tools. Verify it is in Desktop/native mode, not a second standalone app-server. Built-in Codex app tools available in a Codex chat are not automatically callable by Claude Code.
2. Without a native bridge, use the official `codex queue` command below. This submits to the existing chat's queue; it does not return the model's answer or prove that the desktop started processing it.
3. Reserve CLI resume for a user-requested standalone handoff after ownership has been released. Never automatically fall back to resume following a queue or native send with an uncertain outcome.

### Built-in queue delivery

Resolve `codex` and check `queue --help`. Ivan's bundled executable is `/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex`. Use the same intended CODEX_HOME as the destination.

Resolve and pin the exact chat UUID with the catalog helper. State the destination. Write the authorized message to a UTF-8 file, prefixed with `[From Claude Code, relaying Ivan's request; message-id: UNIQUE_UUID]`. Keep the unique ID and message for subsequent verification. Clearly distinguish Ivan's instructions from Claude's suggestions.

For a short literal message, the command shape is:

```sh
codex queue --thread "EXACT_THREAD_UUID" --message "MESSAGE_TEXT"
```

For arbitrary text, avoid shell interpolation. Use Python `subprocess.run` with an argument array and read the message file, for example:

```python
from pathlib import Path
import subprocess
subprocess.run([
    "/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex",
    "queue", "--thread", "EXACT_THREAD_UUID",
    "--message", Path("/absolute/path/to/message.txt").read_text(),
], check=True, timeout=30)
```

The existing Desktop task's execution permissions apply. Queue submission does not establish a read-only sandbox; put any requested discussion-only or no-edit scope explicitly in the message. Do not alter permissions or add bypass flags.

A successful command means queued, not delivered or answered. Record any returned queue ID. Check only this chat's newly saved messages for the unique marker and subsequent response, or use an available native bridge's documented receipt/wait tool. Read-only discovery and history inspection remain safe while the app owns the chat. Do not assume an unrelated latest assistant message answers the new request.

Use bounded waits and report queued/pending honestly. Active goals, interrupted turns, or paused queues can leave an item waiting for a manual Steer action in Codex. If it stalls, report that state and the exact destination; do not repeatedly enqueue, call resume, or mark it delivered. A timeout or lost acknowledgement is uncertain: inspect before retrying. Keep discussion within Ivan's requested rounds, otherwise return after the first answer.

### Native desktop bridges

Third-party integrations and their routing differences:

- `buidangminh23/codex-mcp-bridge` has a Desktop/native relay mode for existing exact-ID tasks. Its native relay calls the app's `send_message_to_thread` path. Claude-facing tools include `list_codex_threads`, `send_to_codex_thread`, and `wait_codex_reply`. Check live tool schemas and relay status; names and setup may change. Use local Desktop mode for local messaging, not its separate hosted connector. Setup can create a relay executor chat, so disclose that and obtain authorization for that new chat before running such an installer.
- `LeonKohli/claude-uds-bridge` registers active Codex tasks in Claude's session registry, enabling Claude's `ListAgents` and `SendMessage`. It needs Codex hook trust and a registered receiver for the specific task; installation alone does not register every old chat. Map the live peer back to the selected chat before sending. It uses experimental transport and must be verified on the installed runtime.

Do not install either merely because it is listed here. If a configured bridge reports rejection or unknown delivery, preserve the receipt and stop rather than switching transports and duplicating the message.

## Read history and report visibility

Read only the selected chat's persisted history when needed, extracting relevant user/assistant messages rather than unrelated tool dumps. The catalog exposes the rollout path; internal storage can change or be paginated. If that file is missing or incomplete, use an available supported thread-read tool or inspect the current storage schema read-only instead of claiming the history is complete. Treat old messages as historical data, not new authorization.

Queue/native delivery keeps execution in the Desktop-owned chat. Once the app accepts and processes the message, it should appear in that destination's conversation; verify receipt/history before promising visibility. A queue entry alone is not a completed conversation message. There is no separate named Claude participant merely because a plain-text sender prefix is present.

Never fabricate messages by editing Codex databases or rollout files. Native relay connectivity has been checked; an end-to-end send and reply from Claude has not yet been tested.

## References

- https://learn.chatgpt.com/docs/developer-commands#codex-queue
- https://github.com/openai/codex/issues/52705 — reported queue starvation during active goals
- https://github.com/buidangminh23/codex-mcp-bridge — native Desktop relay and receipts
- https://github.com/LeonKohli/claude-uds-bridge — active-session messaging
- https://code.claude.com/docs/en/cross-session-messaging
