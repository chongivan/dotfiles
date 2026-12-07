---
name: wa
description: Send requested content to WhatsApp GroupForIvan when Ivan says /wa, send to /wa, or send to groupforivan; reconnect automatically.
---
Default recipient: GroupForIvan. Its chat ID is under WhatsApp in `~/.agents/PRIVATE.md`. Explicit alternative recipients override this default.

Use `mcp__whatsapp__*` tools. Discover only needed tool schemas; skip status/history/group lookup unless needed.

- A send request authorizes sending its specified content. Use `prepare_text` (or authorized attachment equivalent), then `send_prepared` with `user_authorized: true`. No redundant confirmation.
- If disconnected, call `login` to reconnect, then resume. This skill's invocation authorizes reconnection. If pairing is required, show its QR and ask Ivan to scan via WhatsApp → Linked devices; resume once connected. If reconnection fails, report the exact blocker; never claim sent.
- After an uncertain send or timeout, retry the SAME draft ID; never create a duplicate draft. If recipient is rejected, resolve with `list_groups(query: "groupforivan")`; ask only if ambiguous.
- Send only requested content. Report success only after submission is confirmed; do not claim delivery/read.
