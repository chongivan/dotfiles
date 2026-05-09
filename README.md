# Ivan's Dotfiles

Managed with [GNU Stow](https://www.gnu.org/software/stow/).

## Packages

| Package | Files | Description |
|---------|-------|-------------|
| `zsh` | `.zshrc`, `.zprofile` | Shell config, aliases, `play()` function |
| `p10k` | `.p10k.zsh` | Powerlevel10k prompt theme |
| `git` | `.gitconfig` | Git user, aliases, LFS |
| `mise` | `.config/mise/config.toml` | Runtime versions (node, python, etc.) |
| `agents` | `.agents/skills/` | Canonical AI agent skills for Codex and other skill-based agents |
| `gemini` | `.gemini/` | Antigravity global workflows, MCP config, rules, and compatibility skill shims |

## Setup on a new machine

```bash
# 1. Install Stow
brew install stow

# 2. Clone this repo
git clone git@github.com:chongivan/dotfiles.git ~/.dotfiles

# 3. Stow all packages
cd ~/.dotfiles
stow zsh p10k git mise agents gemini
```

## AI Agent Skills and Workflows

This repo keeps AI-agent instructions in a tool-neutral source package, then exposes them to each app with Stow.

### Canonical Source

Real skill files live here:

```text
agents/.agents/skills/<skill-name>/SKILL.md
```

Treat this as the source of truth. Edit skills here when possible.

After running `stow agents`, Codex sees them at:

```text
~/.agents/skills/<skill-name>
-> ~/.dotfiles/agents/.agents/skills/<skill-name>
```

### Antigravity Compatibility

Antigravity still expects skills under:

```text
~/.gemini/antigravity/skills/<skill-name>
```

The `gemini` package keeps compatibility shims:

```text
gemini/.gemini/antigravity/skills/<skill-name>
-> ../../../../agents/.agents/skills/<skill-name>
```

After running `stow gemini`, live Antigravity paths resolve through those shims to the same canonical files:

```text
~/.gemini/antigravity/skills/<skill-name>
-> ~/.dotfiles/gemini/.gemini/antigravity/skills/<skill-name>
-> ~/.dotfiles/agents/.agents/skills/<skill-name>
```

### Antigravity Global Workflows

Legacy Antigravity workflows remain here:

```text
gemini/.gemini/antigravity/global_workflows/*.md
```

Skill-based agents do not load loose workflow `.md` files, so each workflow also has a converted skill:

```text
agents/.agents/skills/<workflow-name>/SKILL.md
```

Use hyphen-case skill names. For example:

```text
doc_init.md   -> agents/.agents/skills/doc-init/SKILL.md
landing_yt.md -> agents/.agents/skills/landing-yt/SKILL.md
```

When changing a workflow that should work in Codex too, update the converted skill as well.

### Shared Skills

These started as skill folders and are shared by Codex and Antigravity through the canonical `agents` package:

```text
ag-model-switch
blog
caveman
cloudflare-wrangler-cli
domain-search
google-gcloud-cli
gstitch-design-md
gstitch-enhance-prompt
gstitch-react-components
gstitch-remotion
gstitch-shadcn-ui
gstitch-start
gstitch-stitch-design
gstitch-stitch-loop
impeccable
mise
read-code
sales-proposal
stitch-david-mcp
yt-dlp
```

### Converted Workflows

These started as Antigravity global workflow `.md` files and now also exist as skill folders under `agents/.agents/skills/`:

```text
ag-clean
ag-skill-workflow-create
ag-workflow-vps-sync
agy
agy-play-2-workspace
astro-server-host-true
c-frontend-design
doc
doc-init              # from doc_init.md
domain-price
dotfiles-stow-check
favicon
gd
gws
landing-yt            # from landing_yt.md
mascot-extract-json
mcp-install
mem
new-sale
notion-mcp
reddit-recon
stitch
svg-inkscape-white-img
svg-optimize
tell
test
ui-ux-pro-max
uiux-ratio
uiux-type-hierarchy
web
youtube-transcript
```

## Managing

```bash
# Add a new config file
cd ~/.dotfiles
mkdir -p <package>/
mv ~/<dotfile> <package>/<dotfile>
stow <package>

# Remove symlinks for a package
stow -D <package>

# Refresh agent links after changing skills
stow -R agents gemini
```
