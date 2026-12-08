---
name: t3-model-router
description: 'Pick the model and effort for each task from the task type and how fast the Claude and Codex limits are being used, and show or change those rules. Invoked as /t3-model-router or $t3-model-router with a command: help (h), show (s), limits (l), set (st), log (lg).'
---

# t3-model-router

Picks the model and effort for each task from two things: what kind of task it is, and how fast the Claude and Codex limits are being used. The rules are in `settings.json`; the script reads T3 Code's limit data, judges the pace and prints what to do. Agents follow it through the "Model and effort routing" rule in the global instructions.

**If you change any file in this skill, run `python3 ~/.agents/skills/skill-god/scripts/sg.py selfcheck t3-model-router` before you finish.** Commands are added, renamed or removed only in `commands.json`; selfcheck writes the table below from it.

The script is `~/.agents/skills/t3-model-router/scripts/router.py` (called `router.py` below; run it with `python3`, it needs no installs).

## Commands

<!-- commands:start -->
| Command | Short | What it does |
|---|---|---|
| `help` | `h` | Show this list of commands. |
| `show` | `s` | Show the task table, the pace settings and this chat's current model and effort. |
| `limits` | `l` | Show how much of each Claude and Codex limit is used, the pace, and any banked resets. |
| `set <what to change>` | `st` | Change a rule, such as the effort for a task type or the point where a limit counts as nearly out. |
| `log [how many]` | `lg` | List the most recent model and effort switches with their reasons. |
| `advise` | `a` | For agents at the start of a task: print the limits, the task table and how to adjust for usage right now. |
| `selfcheck` | `sc` | For agents changing this skill: rewrite the command table in SKILL.md and check nothing is out of step. |
<!-- commands:end -->

How to read a request:

- Nothing after the skill name, or `help` / `h`: reply with the command table above, copied exactly, and nothing else. No tool call, no extra words.
- First word is a command or its short form: do that command.
- `limits`, `log`: run `router.py <command>` and reply with its output exactly as printed, and nothing else.
- Anything else: work out which command was meant. A question about usage is `limits`; a request to change how tasks are routed is `set`.

## show

Run `router.py show` and reply with its output as printed. In T3 Code, add one line for this chat's model and effort, read with `t3_thread_configure` (no arguments).

## set

Work out the setting from what was asked, then run `router.py set <key> <value>`. Keys are the ones `show` prints: `tasks.<id>.model`, `tasks.<id>.effort`, `tasks.<id>.run_as`, `tasks.<id>.on_codex`, `pace.<name>`, `fast_mode`, `announce`. Reply with the line it prints and what that changes in practice. For a new task type, a renamed model or a `never` entry, edit `settings.json` by hand and run selfcheck. Settings are shared by every chat and are public on GitHub: never write a limit reading, account name or key into them.

## advise (agents, at the start of a task)

Run `router.py advise` once when a new task starts, not on every message. Then:

1. Match the task to a row of the task table. `quick` changes nothing.
2. Apply "Adjust for usage now" on top of that row.
3. `helper` rows: start the helper on that model and effort (Claude Code: the Agent tool's `model` and `effort`; T3 Code: `delegate_task` for another provider's model).
4. `chat` rows: if this chat is already on that model, set only the effort. If the model differs, switch only when the chat is short; in a long chat, send the task to a helper on the right model. In T3 Code the switch is `t3_thread_configure`, and it applies from the next message.
5. A different provider for the chat itself only when "Adjust for usage now" says so.

Never spend a banked reset, turn on ultracode, or use a combination listed under "Never".

## Gotchas

- Limit readings come from `~/.t3/caches/`, so they exist only where T3 Code runs and are as fresh as T3's last check of that provider. Outside T3 Code, use the task table alone.
- The first reading of a week has no history, so the pace is the week's average until a few hours of readings exist. Readings and the switch log are kept in `~/.local/state/t3-model-router/`, outside the repo.
- Claude shows no banked-reset count in T3's data; only Codex does.
