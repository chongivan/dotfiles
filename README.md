<p align="center"><img src=".github/banner.png" alt="A smug cartoon Mac in sunglasses hugging a tiny GitHub octocat while robots read AGENTS.md" width="640"></p>

# Ivan's dotfiles

My Mac's shell and Git settings, plus about 85 AI agent skills shared by Codex and Claude Code. Everything is linked into place with [GNU Stow](https://www.gnu.org/software/stow/).

**The Mac is the source of truth.** This repo is the backup and the way to set up a new machine.

> **Agents:** read [AGENTS.md](AGENTS.md). It has the exact rules, paths and commands.

## What's inside

| Folder | Becomes | What it is |
|---|---|---|
| `zsh` | `~/.zshrc`, `~/.zprofile` | Shell settings and aliases |
| `p10k` | `~/.p10k.zsh`, `~/.config/zsh/themes/` | Prompt theme (Powerlevel10k) and Catppuccin colors |
| `git` | `~/.gitconfig` | Git name, aliases, LFS |
| `mise` | `~/.config/mise/config.toml` | Language versions (Node, Python, Java…) |
| `agents` | `~/.agents/skills/`, `~/.agents/SITES.md` | The shared skills, plus which account owns each website |
| `claude` | `~/.claude/CLAUDE.md` | Global rules for Claude Code |
| `codex` | `~/.codex/AGENTS.md` | Global rules for Codex |

`bin/` holds two helper scripts. `.skill-archive/` holds retired skills that no agent can see.

## Set up a new Mac

You need macOS on Apple Silicon, [Homebrew](https://brew.sh), and GitHub SSH access (`ssh -T git@github.com` should greet you).

```bash
# 1. Get the repo and the tools it needs
git clone git@github.com:chongivan/dotfiles.git ~/.dotfiles
brew bundle --file ~/.dotfiles/Brewfile

# 2. Make these folders first, so Stow links what's inside them
#    instead of turning the whole folder into a link into this repo
mkdir -p ~/.agents/skills ~/.claude/skills ~/.codex ~/.config/mise

# 3. Preview. If it lists conflicts, move those files aside (mv ~/.zshrc ~/.zshrc.old) and preview again
cd ~/.dotfiles
stow -n -v zsh p10k git mise agents claude codex

# 4. Link everything
stow zsh p10k git mise agents claude codex

# 5. Shell extras (Oh My Zsh keeps the linked .zshrc)
sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)" "" --unattended --keep-zshrc
ZC=~/.oh-my-zsh/custom
git clone --depth=1 https://github.com/romkatv/powerlevel10k.git $ZC/themes/powerlevel10k
git clone https://github.com/zsh-users/zsh-autosuggestions $ZC/plugins/zsh-autosuggestions
git clone https://github.com/zsh-users/zsh-syntax-highlighting $ZC/plugins/zsh-syntax-highlighting

# 6. Language versions
mise install

# 7. Make the skills visible to Claude Code, and turn on the pre-commit check
~/.dotfiles/bin/agents-sync --global
~/.dotfiles/bin/skills-selfcheck --install-hook
```

**Then, in Claude Code's settings** (`~/.claude/settings.json`), add this so new skills appear in every session. Merge it into the existing file:

```json
{
  "hooks": {
    "SessionStart": [{ "hooks": [{
      "type": "command",
      "command": "\"$HOME/.dotfiles/bin/agents-sync\" --quiet --project \"${CLAUDE_PROJECT_DIR:-$PWD}\"; \"$HOME/.dotfiles/bin/agents-sync\" --quiet --global",
      "timeout": 10
    }]}]
  }
}
```

**Optional, my own shell plugins.** `.zshrc` loads them only if they exist:

```bash
mkdir -p ~/dev/iv/open_source && cd ~/dev/iv/open_source
git clone git@github.com:chongivan/zsh-play.git   # `play` command
git clone git@github.com:chongivan/zsh-cc.git     # `cc` command for Claude Code
# zsh-codex is not on GitHub yet
```

## Skills

Every skill lives in one place, `agents/.agents/skills/<name>/`. Codex reads it directly. Claude Code sees it through links that `bin/agents-sync` keeps up to date.

Manage skills with **`/skill-god`** (or `$skill-god` in Codex):

| Command | What it does |
|---|---|
| `/skill-god h` | Show all commands |
| `/skill-god create <what it's for>` | Make a new skill |
| `/skill-god edit <skill> <change>` | Change one |
| `/skill-god archive <skill>` | Hide a skill from every agent but keep it in `.skill-archive/` |
| `/skill-god restore <skill>` | Bring an archived skill back |
| `/skill-god sync` | Show what's on GitHub and what isn't, then commit and push what you choose |

Archiving and restoring only change this Mac. Run `/skill-god sync` to save them to GitHub.

### Skills that need extra tools

The repo restores each skill's instructions, not the apps, command-line tools, accounts and models some skills use. Install these before using the skill. Details are in each skill's `SKILL.md`.

| Skills | Need | Install |
|---|---|---|
| `yt-dlp`, `watch-video`, `tiktok-transcript` | yt-dlp, ffmpeg. Whisper is optional | `pipx install yt-dlp` · `brew install ffmpeg` |
| `youtube-transcript` | `youtube-transcript-api` in its own venv | see the skill |
| `music-studio` | FluidSynth, ffmpeg, sfizz, instrument libraries | `brew install fluid-synth ffmpeg`, sfizz: see `references/rendering.md` |
| `pic2svg`, `raster-to-svg-animation` | Pic2SVG app binary and model (3.7 GB), ImageMagick | `brew install imagemagick`. Pic2SVG install source isn't recorded yet |
| `svg-optimize` | Node (via mise) | runs `npx svgo` |
| `svg-inkscape-white-img`, `tell-inkscape-paste-in-place` | Inkscape | `brew install --cask inkscape` |
| `tell-photoshop-layer-export` | Adobe Photoshop | Creative Cloud |
| `gws` | Google Workspace CLI and sign-in | `npm i -g @googleworkspace/cli` |
| `posthog` | PostHog CLI and login | `npm i -g @posthog/cli` |
| `resend-cli`, `resend`, `react-email` | Resend CLI or SDK, API key | `npm i -g resend-cli` |
| `stripe-docs`, `stripe-best-practices` | Stripe CLI and `stripe login` | `npm i -g @stripe/cli` |
| `aws-account-audit` | AWS CLI v2, SSO profile | `brew install awscli` |
| `google-gcloud-cli`, `youtube-niche-scout` | Google Cloud SDK and sign-in | [cloud.google.com/sdk](https://cloud.google.com/sdk/docs/install) |
| `github-cli` | gh and `gh auth login` | in the Brewfile |
| `cloudflare-wrangler-cli` | Wrangler and Cloudflare login | runs `npx wrangler` |
| `codex-bridge`, `codex-chat-cleanup`, `worker-batches`, `nuke`, `cx`, `spawn` | Codex desktop app. `codex-bridge` also needs its MCP server | `npm i -g @minhspark/codex-mcp-bridge` |
| `stitch*`, `gstitch-*` | Google Stitch MCP server | `npx @_davideast/stitch-mcp init` |
| `notion-mcp`, `sound-effects-openverse-api` | Notion MCP server and token | `npx @notionhq/notion-mcp-server` |
| `wa` | WhatsApp MCP server | set up in Codex |
| `skill-god`, `dotfiles-stow-check`, `ag-skill-workflow-create` | Stow | in the Brewfile |

All other skills need nothing extra.

## Day to day

```bash
# Start tracking another settings file
cd ~/.dotfiles && mkdir -p <package> && mv ~/.somefile <package>/ && stow <package>

# Stop linking a package
stow -D <package>

# Check links and scan for secrets
/dotfiles-stow-check    # in Claude Code or Codex
```

Replace `<package>` with a folder name such as `zsh`. Never commit keys or passwords. Point to where they're stored instead. `.gitignore` blocks `.env`, `*.local`, keys and shell history as a safety net.
