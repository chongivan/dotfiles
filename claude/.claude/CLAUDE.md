# Global preferences

## Browser shorthand

When Ivan says "iab" (case-insensitive), he means the in-app browser: the browser built into the app he is using (in the Claude desktop app, the Browser pane and its built-in browser tools). Treat it as an explicit request for that browser, not Chrome or his default browser.

In T3 Code, open a local file in iab through the `iab-open` skill: run `python3 ~/.agents/skills/iab-open/scripts/iab_url.py <absolute path>` and open the URL it prints with `preview_open` in a **new tab** (`reuseExistingTab: false`). Never load a page into a tab that already shows another page: Ivan loses what he was reading. It reuses a running local server or starts one. Never open a file link or `file://` URL in T3's iab: images outside the page's folder break and the link expires after an hour. After changing a page that is already open, reload the tab (the skill's step 3) and check the change is on the page before saying it is updated; reopening the same URL shows the cached copy.

## Websites, search and analytics accounts

Before touching Google Search Console, Bing Webmaster Tools, Cloudflare Web Analytics, or a site's DNS verification records, read `~/.agents/SITES.md`. It says which Google account (main or historical) owns what for each site, and where each project's keys live. Update it when that changes.

## Dotfiles repo is public

`~/.dotfiles` (and every skill in it) is a public GitHub repo. Write everything there as if it were public. When writing or editing anything there, put personal details (phone numbers, chat IDs, emails, cloud project numbers, zone IDs, Notion IDs, server names, private app or site names) in `~/.agents/PRIVATE.md` and have the file name the section instead. Use `~` or `$HOME` in paths, never `/Users/<name>`.

GitHub pushes for `~/.dotfiles` go only through the `skill-god` skill. Never run `git push`, `git commit` or `gh` there yourself.

- After a turn that changed this file (`~/.claude/CLAUDE.md` or `~/.codex/AGENTS.md`), save it: `python3 ~/.agents/skills/skill-god/scripts/sg.py autosave global-rules --mine <the files you changed> -m "rules: <what changed>"`. Show Ivan the changed lines it prints and the commit link. If it prints `STOPPED`, say why and leave it.
- After a turn that changed any other file in `~/.dotfiles` (not a skill, not these rules), save it: `python3 ~/.agents/skills/skill-god/scripts/sg.py autosave dotfiles --mine <the files you changed> -m "<what changed>"`. If it prints `STOPPED`, say why and leave it.

## Model and effort routing

In T3 Code a hook refuses your tool calls (all but Read, Grep and Glob) until you have run `python3 ~/.agents/skills/t3-model-router/scripts/router.py decide <task type>` for the message, as its own Bash call. Do exactly what it prints. It picks the model and effort from the kind of task and from how fast the Claude and Codex limits are being used. Outside T3 Code there is no hook: run `router.py advise` at the start of each new task and follow it.

- When it says to switch this chat: call `t3_thread_configure` as printed, then end the turn with one line saying what switched and why, and ask Ivan to send "go". A switch only applies from his next message, so do none of the task before it.
- When it says helper: start the helper on the model and effort it names. Every Agent call names its `model`. Web research and lookups do not need the strongest model.
- If Ivan says to keep a chat on its model, run `router.py hold on "<his words>"` and change nothing until he says the router is free again (`router.py hold off`). Never use `hold` or the `quick` task type to get past a refusal.
- Move a chat to the other provider only when the script says a limit is nearly out.
- Never spend a banked reset, never use ultracode unless Ivan asks in that message, and use fast mode only when the script allows it.
- When a chat's model or effort changes, say so in one line of your reply with the reason. `decide` logs the switches it orders; log any other with `router.py log add "<what changed and why>"`.

The rules live in the `t3-model-router` skill (`show`, `limits`, `set`, `hold`, `checks`, `log`). If the script is missing or fails, carry on with the current model and say so once.

## Git commits
- Never add `Co-Authored-By: Claude` (or any AI-attribution) trailers to commit messages.

## Skills: where to create them

Skills are shared between Codex and Claude Code. Never write a skill directly into `~/.codex/skills`, `~/.claude/skills`, or a project `.claude/skills`.

- **A skill that has commands** (help, create, edit and so on, like `music-studio`): make and change it with the `skill-god` skill. It lays out the files, keeps the command table in step and links the skill. Skills are committed and pushed only through `skill-god`: its autosave at the end of a turn, or `skill-god sync`, which checks first and then does only the option Ivan picks.
- **Global skill** (useful across projects): create `~/.dotfiles/agents/.agents/skills/<name>/SKILL.md` (kebab-case folder, `name:` matching the folder, single-quoted `description:`), then run `cd ~/.dotfiles && stow -R agents && ~/.dotfiles/bin/agents-sync --global`.
- **Project skill**: create `<repo>/.agents/skills/<name>/SKILL.md`, then run `~/.dotfiles/bin/agents-sync --project <repo>`. That adds a committable relative symlink in `<repo>/.claude/skills/` so Claude Code sees it; commit both.
- Codex reads `.agents/skills` natively. Claude Code only reads `.claude/skills`, which `agents-sync` keeps mirrored (it also runs on every Claude Code session start). Antigravity is retired; do not write to `~/.gemini`.
- After installing a skill with any installer (`npx skills add`, `$skill-installer`), move the installed folder into `~/.dotfiles/agents/.agents/skills/` if it landed elsewhere, then `stow -R agents` and run `agents-sync`.
