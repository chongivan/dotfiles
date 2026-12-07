---
name: skill-god
description: 'Make, change, list and run skills that have commands (like music-studio), and check and save skills to GitHub. Invoked as /skill-god or $skill-god with a command: help (h), ls (l), create (n), edit (e), add, remove, sync.'
---

# skill-god

Keeps the library of skills that have commands, makes new ones in the same shape, and saves skills to GitHub. The script does the fixed work; you decide what a skill's commands are and write them.

**If you change any file in this skill, run `python3 ~/.agents/skills/skill-god/scripts/sg.py selfcheck` before you finish.** Commands are added, renamed or removed only in `commands.json`; selfcheck writes the table below from it.

The script is `~/.agents/skills/skill-god/scripts/sg.py` (called `sg.py` below; run it with `python3`, it needs no installs).

## Commands

<!-- commands:start -->
| Command | Short | What it does |
|---|---|---|
| `help` | `h` | Show this list of commands. |
| `ls` | `l` | List every skill in the library, numbered, with its commands. |
| `create/new <what the skill is for>` | `n` | Make a new skill that has commands, in the same shape as music-studio, and put it in the library. |
| `edit/change <skill> <change>` | `e/c` | Change a skill: add, rename or remove a command, or change what one does. |
| `add <skill>` | `a` | Put an existing skill in the library. |
| `remove <number or skill>` | `r` | Take a skill out of the library. The skill itself stays. |
| `sync` | `s` | Check every skill, whether it is linked for Claude Code and Codex, and whether it is on GitHub. Changes nothing; then gives options for what to do. |
| `selfcheck [skill]` | `sc` | For agents changing a skill: rewrite its command table in SKILL.md and check nothing is out of step. |
<!-- commands:end -->

How to read a request (the person types loosely; work out what they mean, don't ask):

- Nothing after the skill name, or `help` / `h`: reply with the command table above, copied exactly, and nothing else. No tool call, no extra words.
- `ls` / `l`: run `sg.py ls` and reply with its output exactly as printed, and nothing else.
- First word is a command, one of its names or its short form: do that command.
- First word is a number or part of a skill's name from the library: run `sg.py use <that word>`, read the SKILL.md it prints, and carry out the rest of the text as a request to that skill.
- Text that describes a skill that does not exist yet: treat it as `create`, and say so.
- `add`, `remove`: run `sg.py <command> <the rest>` and show what it printed, in plain words if it failed.

## create and edit

Read `references/shape.md` first. It has the shape every skill with commands follows and the steps for both commands.

## add

`sg.py add <skill> --what "<what it is, under 90 characters>"`. Write the `--what` yourself from the skill's description: plain words, no "use when". A skill without commands can be added; the list shows it without a commands line.

## sync

1. Run `sg.py sync`. It only checks; it changes nothing.
2. Tell the person what it found in a few plain lines, then give them the options it printed to pick from (Claude Code: `AskUserQuestion`; Codex: a short numbered list). Always include "Do nothing".
3. Do only the option they pick: `sg.py link` links skills; `sg.py save` commits the skills folder and pushes it to GitHub; `sg.py save <skill> ...` saves only those skills. Other dotfiles are never touched.

Never link, commit or push before the person has picked, and never commit or push skills any other way. If something looks like a secret, show the lines it named and stop; `--not-secrets` skips that check and is only for when the person has looked and said so.

## Gotchas

- Skills live in `~/.dotfiles/agents/.agents/skills/`. Never write into `~/.claude/skills` or `~/.codex/skills`; `sg.py link` makes those links.
- The numbers in the list follow the order in `library.json`, so they move when a skill is added or removed. Run `sg.py use` every time; never remember a number.
- `remove` only takes a skill off the list. Deleting a skill's folder is a separate request.
