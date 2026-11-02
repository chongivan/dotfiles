# Global preferences

## Git commits
- Never add `Co-Authored-By: Claude` (or any AI-attribution) trailers to commit messages.

## Skills: where to create them

Skills are shared between Codex and Claude Code. Never write a skill directly into `~/.codex/skills`, `~/.claude/skills`, or a project `.claude/skills`.

- **Global skill** (useful across projects): create `~/.dotfiles/agents/.agents/skills/<name>/SKILL.md` (kebab-case folder, `name:` matching the folder, single-quoted `description:`), then run `cd ~/.dotfiles && stow -R agents && ~/.dotfiles/bin/agents-sync --global`.
- **Project skill**: create `<repo>/.agents/skills/<name>/SKILL.md`, then run `~/.dotfiles/bin/agents-sync --project <repo>`. That adds a committable relative symlink in `<repo>/.claude/skills/` so Claude Code sees it; commit both.
- Codex reads `.agents/skills` natively. Claude Code only reads `.claude/skills`, which `agents-sync` keeps mirrored (it also runs on every Claude Code session start). Antigravity is retired; do not write to `~/.gemini`.
- After installing a skill with any installer (`npx skills add`, `$skill-installer`), move the installed folder into `~/.dotfiles/agents/.agents/skills/` if it landed elsewhere, then `stow -R agents` and run `agents-sync`.
