---
name: skill-god
description: 'Make, change, list and run skills that have commands (like music-studio), and check and save skills to GitHub. Invoked as /skill-god or $skill-god with a command: help (h), ls (l), create (n), edit (e), add, remove, sync.'
---

# skill-god

Keeps the library of skills that have commands, makes new ones in the same shape, and saves skills to GitHub on its own after every change. The script does the fixed work; you decide what a skill's commands are and write them.

**If you change any file in this skill, run `python3 ~/.agents/skills/skill-god/scripts/sg.py selfcheck` before you finish.** Commands are added, renamed or removed only in `commands.json`; selfcheck writes the table below from it.

The script is `~/.agents/skills/skill-god/scripts/sg.py` (called `sg.py` below; run it with `python3`, it needs no installs).

## Commands

<!-- commands:start -->
| Command | Short | What it does |
|---|---|---|
| `help` | `h` | Show this table. Typing `$skill-god` alone does the same. |
| `ls` | `l` | List the skills in your library, with their numbers and command shortcuts. |
| `create/new <what the skill is for>` | `n` | Create a skill from your description and register it. |
| `edit/change <skill> <change>` | `e/c` | Change an existing skill or one of its commands. |
| `add <skill>` | `a` | Register an existing skill so it appears in `ls`. |
| `remove <number or skill>` | `r` | Remove the library entry. The files stay on disk. |
| `archive <skill>` | `ar` | Move a shared skill out of the agents’ skill folders. Keep its files for restore. |
| `archived` | `al` | List the skills you can restore. |
| `restore <skill>` | `rs` | Make an archived skill available to Codex and Claude again. |
| `sync` | `s` | List every shared skill and archive on GitHub, flag differences on this Mac, and list local skills missing from GitHub. Choose which changes to commit. Skills changed in a chat are saved on their own at the end of that chat’s turn; use this for anything left over. |
| `selfcheck [skill]` | `sc` | Regenerate the help table and check the skill files. Defaults to skill-god. |
<!-- commands:end -->

How to read a request (the person types loosely; work out what they mean, don't ask):

- Nothing after the skill name, or `help` / `h`: reply with the command table above, copied exactly, and nothing else. No tool call, no extra words.
- `ls` / `l`: run `sg.py ls` and reply with its output exactly as printed, and nothing else.
- First word is a command, one of its names or its short form: do that command.
- First word is a number or part of a skill's name from the library: run `sg.py use <that word>`, read the SKILL.md it prints, and carry out the rest of the text as a request to that skill.
- Text that describes a skill that does not exist yet: treat it as `create`, and say so.
- `add`, `remove`: run `sg.py <command> <the rest>` and show what it printed, in plain words if it failed.

For archive, archived and restore, run the matching sg.py command. When moving a registered skill, autosave skill-god too, for its library change.

## create and edit

Read `references/shape.md` first. It has the shape every skill with commands follows and the steps for both commands.

## add

`sg.py add <skill> --what "<what it is, under 90 characters>"`. Write the `--what` yourself from the skill's description: plain words, no "use when". A skill without commands can be added; the list shows it without a commands line.

## sync

1. Run `sg.py sync`. It only checks; it changes nothing.
2. Start the reply with the Markdown status table printed by `sg.py sync`, copied exactly. Keep all seven rows in order, all names, and every empty or unknown cell. Include any reported problems, then copy the script’s closing result sentence and numbered choices exactly. Keep “Do nothing.” as the last choice on every run, including clean runs.
3. Do only the option they pick: `sg.py link` links skills; `sg.py save` commits the skills folder and pushes it to GitHub; `sg.py save <skill> ...` commits the named skill folders and pushes the branch. Earlier unpushed commits on that branch are also published.

In `sync`, never link, commit or push before the person has picked. Outside `sync`, the only way a skill is committed or pushed without asking is `autosave` below; never commit or push skills any other way. If something looks like a secret, show the lines it named and stop; `--not-secrets` skips that check and is only for when the person has looked and said so.

## autosave (no command: it runs on its own)

Run it at the end of any turn that changed files in a shared skill folder: `create`, `edit`, `add`, `remove`, `archive`, `restore`, a plain skill you made or edited, or a skill command that rewrites its own files. Do it in Codex and Claude Code alike.

1. Keep a list of every file you created, changed or deleted in the skill folders this turn (including skill-god's `library.json` when you changed the library).
2. `sg.py autosave <skill> [<skill> ...] --mine <file> [<file> ...] -m "<skill>: <what changed, in a few words>"`.
3. Tell Ivan in one line what was saved, with the commit link it prints. If it printed `STOPPED` or failed, say in plain words what blocked it, that nothing was pushed for that skill, and what he can do. Do not retry by another route.

Never pass `--not-secrets`, `--no-verify` or anything that skips a check, and never save files another chat changed (autosave stops on them: leave them for that chat or `sync`). If a secret or private value already reached GitHub, tell Ivan at once that it must be treated as stolen and rotated or changed; deleting the commit does not unpublish it.

The two global rules files, `~/.claude/CLAUDE.md` and `~/.codex/AGENTS.md`, are saved the same way under the name `global-rules`: at the end of a turn that changed either, run `sg.py autosave global-rules --mine <the files you changed> -m "rules: <what changed>"`. It prints the changed lines; show them to Ivan with the commit link.

Every other file in `~/.dotfiles` (not a skill, not the archive, not the rules files: `AGENTS.md`, `README.md`, `bin/`, the Stow packages and so on) is saved the same way under the name `dotfiles`: at the end of a turn that changed any, run `sg.py autosave dotfiles --mine <the files you changed> -m "<what changed>"`.

## Gotchas

- Skills live in `~/.dotfiles/agents/.agents/skills/`. Never write into `~/.claude/skills` or `~/.codex/skills`; `sg.py link` makes those links.
- The numbers in the list follow the order in `library.json`, so they move when a skill is added or removed. Run `sg.py use` every time; never remember a number.
- `remove` only takes a skill off the list. Deleting a skill's folder is a separate request.
