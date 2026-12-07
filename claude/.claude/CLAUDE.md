# Global preferences

## Browser shorthand

When Ivan says "iab" (case-insensitive), he means the in-app browser: the browser built into the app he is using (in the Claude desktop app, the Browser pane and its built-in browser tools). Treat it as an explicit request for that browser, not Chrome or his default browser.

In T3 Code, open a local file in iab through the `iab-open` skill: run `python3 ~/.agents/skills/iab-open/scripts/iab_url.py <absolute path>` and open the URL it prints with `preview_open`. It reuses a running local server or starts one. Never open a file link or `file://` URL in T3's iab: images outside the page's folder break and the link expires after an hour. After changing a page that is already open, reload the tab (the skill's step 3) and check the change is on the page before saying it is updated; reopening the same URL shows the cached copy.

## Websites, search and analytics accounts

Before touching Google Search Console, Bing Webmaster Tools, Cloudflare Web Analytics, or a site's DNS verification records, read `~/.agents/SITES.md`. It says which Google account (main or historical) owns what for each site, and where each project's keys live. Update it when that changes.

## Dotfiles repo is public

`~/.dotfiles` (and every skill in it) is public on GitHub. When writing or editing anything there, put personal details (phone numbers, chat IDs, emails, cloud project numbers, zone IDs, Notion IDs, server names, private app or site names) in `~/.agents/PRIVATE.md` and have the file name the section instead. Use `~` or `$HOME` in paths, never `/Users/<name>`.

## Git commits
- Never add `Co-Authored-By: Claude` (or any AI-attribution) trailers to commit messages.

## Skills: where to create them

Skills are shared between Codex and Claude Code. Never write a skill directly into `~/.codex/skills`, `~/.claude/skills`, or a project `.claude/skills`.

- **A skill that has commands** (help, create, edit and so on, like `music-studio`): make and change it with the `skill-god` skill. It lays out the files, keeps the command table in step and links the skill. Skills are committed and pushed only through `skill-god sync`, which checks first and then does only the option Ivan picks.
- **Global skill** (useful across projects): create `~/.dotfiles/agents/.agents/skills/<name>/SKILL.md` (kebab-case folder, `name:` matching the folder, single-quoted `description:`), then run `cd ~/.dotfiles && stow -R agents && ~/.dotfiles/bin/agents-sync --global`.
- **Project skill**: create `<repo>/.agents/skills/<name>/SKILL.md`, then run `~/.dotfiles/bin/agents-sync --project <repo>`. That adds a committable relative symlink in `<repo>/.claude/skills/` so Claude Code sees it; commit both.
- Codex reads `.agents/skills` natively. Claude Code only reads `.claude/skills`, which `agents-sync` keeps mirrored (it also runs on every Claude Code session start). Antigravity is retired; do not write to `~/.gemini`.
- After installing a skill with any installer (`npx skills add`, `$skill-installer`), move the installed folder into `~/.dotfiles/agents/.agents/skills/` if it landed elsewhere, then `stow -R agents` and run `agents-sync`.
