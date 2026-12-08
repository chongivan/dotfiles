# The shape of a skill with commands

`music-studio` is the model. Read its `SKILL.md` and `commands.json` once if the shape is new to you.

## The files

| File | What it holds |
|---|---|
| `commands.json` | The only list of commands. Each has `name`, `short`, `args`, `what` (one sentence for the table), `gist` (2 to 4 words for skill-god's list, under 40 characters) and `how`. |
| `SKILL.md` | A short intro, the command table (written by selfcheck, never by hand), "How to read a request", then one short section per command the agent carries out itself. |
| `scripts/` | Fixed work the agent must not redo by hand each time: checks, file moves, builds, calls to tools. Python 3 with no installs unless there is no other way. |
| `references/<topic>.md` | Anything only one command needs. Name it in that command's `how` so it is read only then. |
| `scripts/selfcheck` | Two lines, made by `sg.py new`. The dotfiles commit hook runs it. |
| `agents/openai.yaml` | Codex's name and one-line description, made by `sg.py new`. |

`how` is one of: `table` (answer with the table), `script:<action>` (a script does it; the agent runs it and shows the output), `read:<file>` (the agent does it after reading that file), or `text` (the agent does it from its section in `SKILL.md`).

## Rules

- Every skill has `help` with the short form `h`, and `selfcheck`. `help` answers with the table and nothing else: no tool call, no extra words.
- Short forms are one or two letters and never repeat. Two names for one command are written `edit/change` with `e/c`.
- Keep `SKILL.md` short: an agent reads all of it on every use. Under 60 lines is a good size. Detail goes in `references/`.
- The `description` is one single-quoted line. Agents read it in every chat, so keep it to what the skill does and how it is invoked.
- Work that can be done the same way every time goes in a script. The agent keeps the judgement: what to make, what to ask, what to report.
- Say what the skill must never do (delete, send, publish, spend) in the section of the command that could do it.
- Name both tools when they differ: `WebSearch` (Claude Code) / web search (Codex).
- A skill is visible to agents by default: they see its description and can start it when a task fits. Make it hidden (`--hidden`) only when the person asks: then it costs nothing until typed, and no agent can start it.

## create

1. From the description, work out: a name (lowercase, hyphens), what the skill is in one sentence, and its commands. Keep the commands few: one per thing the person will type.
2. Show the planned command table in your reply. If any part of it is a guess that would change what gets built, ask about those parts in the same reply (at most four questions) and wait. If nothing is a guess, go on.
3. `sg.py new <name> --what "<one sentence>"` (add `--project <repo>` for a skill that belongs to one project). It lays out the files.
4. Add the commands to `commands.json`. Write the scripts and reference files. Fill every TODO in `SKILL.md`.
5. `sg.py selfcheck <name>` until it prints ok. Run each script command once to see it work.
6. `sg.py link`, then `sg.py add <name> --what "<under 90 characters>"`.
7. `sg.py autosave` (see SKILL.md). Report: the command table, what you tried and what happened, and the commit link or what stopped the save.

## edit / change

1. `sg.py use <number or name>` gives the skill. Read its `SKILL.md` and `commands.json`.
2. A change to commands goes in `commands.json` first. Never rename or remove a command the person uses without saying so in your reply.
3. Change the section, script or reference file that the command uses.
4. `sg.py selfcheck <name>`. If the skill has its own check (a script named in its `SKILL.md`), run that too.
5. `sg.py autosave` (see SKILL.md). Report what changed and the commit link, or what stopped the save, in one or two lines.
