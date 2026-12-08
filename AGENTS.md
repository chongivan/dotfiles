# AGENTS.md: ~/.dotfiles

Instructions for any coding agent (Codex, Claude Code, others) working inside this repo. Humans: see [README.md](README.md).

## What this repo is

GNU Stow packages for Ivan's Mac, plus the shared agent skill library. Remote: `git@github.com:chongivan/dotfiles.git` (public), branch `master`, cloned at `~/.dotfiles`.

**The live Mac is the source of truth.** When a live file and the repo differ, update the repo to match the Mac. Do not overwrite the Mac from the repo unless Ivan asks.

## Layout

| Path | Stow target | Notes |
|---|---|---|
| `zsh/.zshrc`, `zsh/.zprofile` | `~/` | Optional plugins under `~/dev/iv/open_source/` are guarded with `[[ -f ]]` |
| `p10k/.p10k.zsh`, `p10k/.config/zsh/themes/` | `~/` | `.p10k.zsh` sources the Catppuccin theme file |
| `git/.gitconfig` | `~/` | |
| `mise/.config/mise/config.toml` | `~/.config/mise/` | |
| `agents/.agents/skills/<name>/` | `~/.agents/skills/<name>` | Canonical skill source |
| `agents/.agents/SITES.md` | `~/.agents/SITES.md` | Which account owns each website. **Gitignored, Mac only** |
| `agents/.agents/PRIVATE.md` | `~/.agents/PRIVATE.md` | Personal IDs skills need (chat IDs, cloud projects, Notion IDs). **Gitignored, Mac only** |
| `claude/.claude/CLAUDE.md` | `~/.claude/CLAUDE.md` | Claude Code global rules |
| `codex/.codex/AGENTS.md` | `~/.codex/AGENTS.md` | Codex global rules. Not this file |
| `bin/agents-sync` | not stowed | Mirrors skills into `.claude/skills` as symlinks. Run by absolute path |
| `bin/skills-selfcheck` | not stowed | Runs every `skills/*/scripts/selfcheck`. Called by the pre-commit hook |
| `.skill-archive/<name>/` | not stowed | Archived skills. Entry file is `SKILL.md.archived` so nothing discovers it |
| `Brewfile` | not stowed | Homebrew tools the setup needs |

Stow packages: `zsh p10k git mise agents claude codex`. `~/.agents/skills`, `~/.claude/skills`, `~/.codex` and `~/.config/mise` must be real directories before stowing. Otherwise Stow folds them into links pointing into this repo, and apps write their data into the checkout.

## Skills

- **Create or change a skill with commands** (help, create, edit…): use the `skill-god` skill. Don't hand-roll the layout.
- **Global skill without commands:** create `agents/.agents/skills/<name>/SKILL.md` (kebab-case folder, `name:` equal to the folder, single-quoted `description:`), then run `cd ~/.dotfiles && stow -R agents && bin/agents-sync --global`.
- **Project skill:** create `<repo>/.agents/skills/<name>/SKILL.md`, then run `~/.dotfiles/bin/agents-sync --project <repo>`, which adds a committable relative symlink in `<repo>/.claude/skills/`.
- Never write skills into `~/.codex/skills`, `~/.claude/skills` or a project `.claude/skills`. Those are mirrors.
- Third-party skills are vendored here. If an installer drops one elsewhere, move it into `agents/.agents/skills/`, restow and sync.
- When a skill needs something outside its folder (CLI, app, model, MCP server, account), say so in its `SKILL.md` with the install command, and add or update its row in README.md under "Skills that need extra tools".
- Archive and restore: `skill-god archive|restore <name>`. These are local only. They reach GitHub through skill-god's autosave or `skill-god sync`.

### How each agent discovers skills

| Agent | Reads | Mechanism |
|---|---|---|
| Codex | `~/.agents/skills`, `<repo>/.agents/skills` | Native |
| Claude Code | `~/.claude/skills`, `<repo>/.claude/skills` | `bin/agents-sync` symlinks. Runs on every Claude Code session start via a `SessionStart` hook in `~/.claude/settings.json` |

`agents-sync` creates and prunes symlinks only. It never deletes real folders and leaves Claude Code's `synced/`, `.trash/` and `.system/` alone.

## Commit and push

- **Never run `git commit` or `git push` here by hand.** Every save goes through skill-god. At the end of a turn that changed files, run `python3 ~/.agents/skills/skill-god/scripts/sg.py autosave <name> --mine <the files you changed> -m "<what changed>"`. The name is a skill's name, `global-rules` (the two global rules files) or `dotfiles` (any other file in this repo). Anything left over goes through `skill-god sync`, which shows status and does only the option Ivan picks.
- No AI-attribution trailers (`Co-Authored-By: Claude` etc.) in commit messages.
- The pre-commit hook runs `bin/skills-selfcheck`. Fix failures; don't bypass with `--no-verify`.
- The same hook rewrites `.github/skills.json` (the README's skill-count badge) and stages it. Never write a skill count into README.md, this file or the GitHub description; the badge is the only place it lives.
- Never commit secrets: no tokens, keys, passwords or `.local/` contents. Reference where a secret lives instead.
- **This repo is public.** Personal IDs (phone numbers, chat IDs, emails, cloud project numbers, zone IDs, Notion IDs, server names) go in `~/.agents/PRIVATE.md`; the skill names the section. Paths use `~` or `$HOME`, never `/Users/<name>`.
- Commits are authored as `801990+chongivan@users.noreply.github.com`.

## Checks

```bash
stow -n -v zsh p10k git mise agents claude codex    # dry run, must report no conflicts
bin/skills-selfcheck                                # every skill's own check
bin/agents-sync --global                            # Claude Code mirror is current
git status --short                                  # nothing unexpected
```

Test setup changes in a disposable home (`HOME=$(mktemp -d)` plus a fresh clone), never against the real `~`.

## Don't

- Don't run `stow --adopt`. It overwrites repo files with whatever is in `~`.
- Don't write to `~/.gemini`. Antigravity is retired.
- Don't move or rename `~/.dotfiles`. Dozens of skills and rules use that absolute path.
