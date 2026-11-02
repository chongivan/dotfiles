# Ivan's Dotfiles

Managed with [GNU Stow](https://www.gnu.org/software/stow/).

## Packages

| Package | Files | Description |
|---------|-------|-------------|
| `zsh` | `.zshrc`, `.zprofile` | Shell config, aliases, `play()` function |
| `p10k` | `.p10k.zsh` | Powerlevel10k prompt theme |
| `git` | `.gitconfig` | Git user, aliases, LFS |
| `mise` | `.config/mise/config.toml` | Runtime versions (node, python, etc.) |
| `agents` | `.agents/skills/` | Canonical AI agent skills, shared by Codex and Claude Code |
| `claude` | `.claude/CLAUDE.md` | Claude Code global rules |
| `codex` | `.codex/AGENTS.md` | Codex global rules |

`bin/agents-sync` is not a Stow package; it is referenced by absolute path.

## Setup on a new machine

```bash
# 1. Install Stow
brew install stow

# 2. Clone this repo
git clone git@github.com:chongivan/dotfiles.git ~/.dotfiles

# 3. Stow all packages
cd ~/.dotfiles
stow zsh p10k git mise agents claude codex

# 4. Mirror skills into Claude Code
~/.dotfiles/bin/agents-sync --global
```

Then add the `SessionStart` hook from the section below to `~/.claude/settings.json`.

## AI Agent Skills

One folder is the source of truth for every skill, whichever harness created it:

```text
agents/.agents/skills/<skill-name>/SKILL.md
```

Edit skills there. `SKILL.md` has YAML frontmatter with `name:` (matches the folder, kebab-case) and a single-quoted `description:`. Codex skills may also carry `agents/openai.yaml`; Claude Code ignores it.

### How each harness sees them

| Harness | Reads | Gets there via |
|---|---|---|
| Codex | `~/.agents/skills` (native, per the Agent Skills convention) | `stow agents` |
| Claude Code | `~/.claude/skills` only | `bin/agents-sync --global` makes one symlink per skill |
| Codex, project | `<repo>/.agents/skills` | create skills there directly |
| Claude Code, project | `<repo>/.claude/skills` only | `bin/agents-sync --project <repo>` adds relative symlinks `../../.agents/skills/<name>`, which are committed |

Claude Code does not read `.agents/skills` at any scope as of v2.1.316 (tracked in anthropics/claude-code#31005). `agents-sync` is the bridge. It only creates and prunes symlinks; it never deletes a real folder, and it leaves Claude Code's own `synced/` and `.trash/` alone. If Claude Code gains native `.agents/skills` support, delete the symlinks and nothing else changes.

### Creating a skill

Global:

```bash
mkdir -p ~/.dotfiles/agents/.agents/skills/<name>
$EDITOR ~/.dotfiles/agents/.agents/skills/<name>/SKILL.md
cd ~/.dotfiles && stow -R agents && bin/agents-sync --global
```

Project:

```bash
mkdir -p <repo>/.agents/skills/<name>
$EDITOR <repo>/.agents/skills/<name>/SKILL.md
~/.dotfiles/bin/agents-sync --project <repo>
```

Both `CLAUDE.md` and `AGENTS.md` in this repo carry the same rule, so Claude Code and Codex create skills in these places when asked. The `ag-skill-workflow-create` skill walks through it interactively.

### Keeping Claude Code current automatically

`~/.claude/settings.json` runs `agents-sync` at every session start:

```json
"hooks": {
  "SessionStart": [{ "hooks": [{
    "type": "command",
    "command": "\"$HOME/.dotfiles/bin/agents-sync\" --quiet --project \"${CLAUDE_PROJECT_DIR:-$PWD}\"; \"$HOME/.dotfiles/bin/agents-sync\" --quiet --global",
    "timeout": 10
  }]}]
}
```

A skill Codex created shows up in the next Claude Code session.

### Third-party skills

Installed skill sets (gstitch, Stripe, impeccable, ui-ux-pro-max) are vendored into `agents/.agents/skills/` rather than reinstalled from their source, so a clone is complete. Installers that write elsewhere (`npx skills add`, Codex `$skill-installer`) land in `~/.agents/skills` or `~/.codex/skills`; move the folder into the repo and restow.

### Secrets

Skills must not contain credentials. Reference a path to a secret (as `cloudflare-wrangler-cli` does), never the value. `.gitignore` excludes `.env`, `*.local`, keys and histories as a safety net.

### Retired: Antigravity

The former `gemini` package (Antigravity workflows and skill shims) was removed in Nov 2026. Its workflows live on as skills in `agents/.agents/skills/`; the originals are in git history.

## Managing

```bash
# Add a new config file
cd ~/.dotfiles
mkdir -p <package>/
mv ~/<dotfile> <package>/<dotfile>
stow <package>

# Remove symlinks for a package
stow -D <package>

# Refresh links after adding or renaming skills
cd ~/.dotfiles && stow -R agents && bin/agents-sync --global

# Audit symlinks and scan for secrets
/dotfiles-stow-check   # in Claude Code or Codex
```
