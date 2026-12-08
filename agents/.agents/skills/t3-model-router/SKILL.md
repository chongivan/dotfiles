---
name: t3-model-router
description: 'Pick the model and effort for each task from the task type and how fast the Claude and Codex limits are being used, and show or change those rules. Invoked as /t3-model-router or $t3-model-router with a command: help (h), show (s), limits (l), set (st), hold (ho), checks (ck), log (lg).'
---

# t3-model-router

Picks the model and effort for each task from two things: what kind of task it is, and how fast the Claude and Codex limits are being used. The rules are in `settings.json`; the script reads T3 Code's limit data, judges the pace and prints what to do. In Claude chats in T3 Code a hook enforces it: tools are refused until the agent has run `decide` for the message. Elsewhere agents follow the "Model and effort routing" rule in the global instructions.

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
| `decide <task type>` | `d` | For agents before using tools on a message: record the task type and print the one thing to do about model and effort. |
| `hold [on <why> | off]` | `ho` | Keep this chat on its current model and effort until `hold off`; alone, show whether a hold is on. |
| `checks` | `ck` | Show which routes the gate has taken in real chats, and whether each long-chat handoff to a helper passed or failed. |
| `advise` | `a` | For agents: print the limits, the full task table and how to adjust for usage right now. |
| `install` | `in` | For agents on a new Mac: add the gate's two hook entries to Claude's and Codex's settings. |
| `selfcheck` | `sc` | For agents changing this skill: rewrite the command table in SKILL.md and check nothing is out of step. |
<!-- commands:end -->

How to read a request:

- Nothing after the skill name, or `help` / `h`: reply with the command table above, copied exactly, and nothing else. No tool call, no extra words.
- First word is a command or its short form: do that command.
- `limits`, `log`, `checks`: run `router.py <command>` and reply with its output exactly as printed, and nothing else.
- Anything else: work out which command was meant. A question about usage is `limits`; a request to change how tasks are routed is `set`.

## show

Run `router.py show` and reply with its output as printed. In T3 Code, add one line for this chat's model and effort, read with `t3_thread_configure` (no arguments).

## set

Work out the setting from what was asked, then run `router.py set <key> <value>`. Keys are the ones `show` prints: `tasks.<id>.model`, `tasks.<id>.effort`, `tasks.<id>.run_as`, `tasks.<id>.on_codex`, `pace.<name>`, `gate.on`, `gate.long_chat_tokens`, `fast_mode`, `announce`. Reply with the line it prints and what that changes in practice. For a new task type, a renamed model or a `never` entry, edit `settings.json` by hand and run selfcheck. Settings are shared by every chat and are public on GitHub: never write a limit reading, account name or key into them.

## The gate (chats in T3 Code)

Two hooks run `router.py hook`, so routing does not depend on an agent remembering it. `router.py install` adds them to `~/.claude/settings.json` and `~/.codex/hooks.json`.

- On every message, one line reminds the agent to run `decide`.
- Before every tool call, the call is refused until `decide` has run for that message. In Claude chats Read, Grep, Glob, asking Ivan and `t3_thread_configure` are always let through; so are calls made by helpers.
- A Claude Agent call must name its `model`, or it is refused.
- Every decision goes into a log. `checks` shows which routes have been taken for real. When a long chat is told to use a helper, the next message in that chat gets a line saying whether a helper was started; pass it on to Ivan.

## decide (agents, before the first tool of a message)

Run `router.py decide <task type>` as its own Bash call: nothing else on the line, or the gate does not see it. Pick the row of the task table the message fits; `quick` changes nothing. It prints one instruction; do exactly that:

- **Carry on**: the chat is on the right model. If it names an effort, set it with `t3_thread_configure`.
- **Switch**: call `t3_thread_configure` as printed, then end the turn with one line telling Ivan what switched and to send "go". The switch applies from his next message, and work tools stay refused until then. `decide` has already logged it.
- **Helper**: start an Agent on the model and effort printed (T3 Code: `delegate_task` for another provider's model) and report what it did.

Never pick `quick` to get past the gate; name the task type in your reply when it is not `quick`. Never spend a banked reset, turn on ultracode, or use a combination listed under "Never". `advise` prints the full limits and table when you need them.

## hold

`router.py hold on <Ivan's words>` when Ivan says to keep this chat on its model ("stay on Fable", "don't switch"). The gate then lets everything through and nothing is switched until he says the router is free again: `router.py hold off`. Only on his say-so, never to get past a refusal. `router.py hold` shows the state.

## Gotchas

- The gate fails open: if the script errors, the session has no prompt id, or `gate.on` is `no`, every call goes through. Turn it off for every chat with `router.py set gate.on no`.
- `~/.claude/settings.json` and `~/.codex/hooks.json` are not in the dotfiles repo: run `router.py install` on a new Mac.
- A hook cannot change a chat's model; only `t3_thread_configure` can, and only from the next message.
- Codex skips a new or changed hook until Ivan trusts it (`/hooks` in Codex, or Settings > Hooks in the desktop app). Never write the trust entry in `config.toml` yourself. In Codex every shell command counts as a tool, so `decide` comes before any reading too. The first Codex hook run writes what it was given to `~/.local/state/t3-model-router/codex-probe.json`; the Codex gate only acts when a `T3CODE_` variable is present.
- Limit readings come from `~/.t3/caches/`, so they exist only where T3 Code runs and are as fresh as T3's last check of that provider. Outside T3 Code, use the task table alone.
- The first reading of a week has no history, so the pace is the week's average until a few hours of readings exist. Readings and the switch log are kept in `~/.local/state/t3-model-router/`, outside the repo.
- Claude shows no banked-reset count in T3's data; only Codex does.
