---
name: nuke
description: 'Use when Ivan explicitly invokes /nuke or $nuke in a local T3 Code chat to delete this T3 conversation and its matching local Codex or Claude Code session. Also supports check, status, retry and help.'
---

# nuke

A bare `/nuke` or `$nuke` requests deletion. Instructions, quotations, examples and discussions about the skill do not. Run the helper through the current provider’s ordinary shell tool with its inherited environment. Do not set or guess a thread ID. Preserve host and sandbox permissions.

## Commands

<!-- commands:start -->
| Command | Short | What it does |
|---|---|---|
| `help` | `h` | Show this list of commands. |
| `check` | `c` | Identify both local copies without deleting them. |
| `status` | `st` | Show pending or failed cleanups. |
| `retry` | `r` | Retry provider cleanup for one failed deletion. |
| `selfcheck` | `sc` | For agents changing this skill: rewrite the command table in SKILL.md and check nothing is out of step. |
<!-- commands:end -->

For the bare invocation, run `node --disable-warning=ExperimentalWarning ~/.agents/skills/nuke/scripts/nuke.mjs queue`. On success, reply “Cleanup queued.” and end the turn promptly. The helper waits for this exact turn to finish, sends T3’s delete command, verifies the content purge, then deletes and checks the local provider transcript. Keep failure details visible if the helper refuses the request.

For `check`, `status` or `retry`, pass that word to the same helper and relay its output. Retry operates only on a previously authorized failed job whose T3 content has already been purged. For `help`, show the command table. For `selfcheck`, run `python3 ~/.agents/skills/skill-god/scripts/sg.py selfcheck nuke`. Do not treat other arguments as deletion requests.

The worker handles a single local full-access T3 conversation with an unambiguous provider mapping. It declines a linked child conversation or a shared provider history when removing it would affect another chat. It removes an empty, unused scratch folder when possible. Files produced in the workspace, service retention, backups, and T3 deletion metadata are outside its scope.

If the Claude SDK cache is missing, restore it with `npm install --prefix ~/.cache/t3-nuke/claude-sdk --omit=optional --legacy-peer-deps --ignore-scripts --no-audit --no-fund --no-save @anthropic-ai/claude-agent-sdk@0.3.337`. The helper uses Node 24 and the local T3 CLI.
