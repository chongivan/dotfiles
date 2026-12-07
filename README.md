<p align="center"><img src=".github/banner.png" alt="The cat in a hazmat suit walks away from a burning laptop, carrying a briefcase labelled .zshrc" width="720"></p>

<h1 align="center">dotfiles</h1>

<p align="center"><i>If the laptop catches fire, this is the briefcase.</i></p>

<p align="center">
  <img src="https://img.shields.io/badge/macOS-Apple_Silicon-111?style=flat-square&logo=apple&logoColor=white" alt="macOS on Apple Silicon">
  <img src="https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Fchongivan%2Fdotfiles%2Fmaster%2F.github%2Fskills.json&style=flat-square" alt="skill count">
  <img src="https://img.shields.io/badge/agents-Codex_%2B_Claude_Code-111?style=flat-square" alt="Codex and Claude Code">
  <img src="https://img.shields.io/badge/secrets_committed-0-2ea44f?style=flat-square" alt="0 secrets committed">
  <img src="https://img.shields.io/badge/works_on-my_machine-ff7a00?style=flat-square" alt="works on my machine">
</p>

My Mac's shell, Git and runtime settings, and the skills that Codex and Claude Code share. [GNU Stow](https://www.gnu.org/software/stow/) links it all into place.

The Mac wins every argument. When the repo and the laptop disagree, the repo gets updated.

> 🤖 Agent? Skip this page and read [AGENTS.md](AGENTS.md). It has every path, rule and command.

## What's in the briefcase

| Folder | Lands at | What it is |
|---|---|---|
| `zsh` | `~/.zshrc`, `~/.zprofile` | Shell settings and aliases |
| `p10k` | `~/.p10k.zsh`, `~/.config/zsh/themes/` | Powerlevel10k prompt in Catppuccin colours |
| `git` | `~/.gitconfig` | Name, aliases, LFS |
| `mise` | `~/.config/mise/config.toml` | Node, Python, Java, PHP, Elixir versions |
| `agents` | `~/.agents/skills/` | The skills |
| `claude` | `~/.claude/CLAUDE.md` | Claude Code's global rules |
| `codex` | `~/.codex/AGENTS.md` | Codex's global rules |

`bin/` has two scripts. `.skill-archive/` is where retired skills go to sleep.

## New Mac, who dis

<img src=".github/setup.png" align="right" width="170" alt="The cat in a hard hat holding a chain that links a house to a folder">

You need an Apple Silicon Mac, [Homebrew](https://brew.sh) and a GitHub SSH key. Run `ssh -T git@github.com` and it should say hi.

```bash
# grab the repo and the tools it needs
git clone git@github.com:chongivan/dotfiles.git ~/.dotfiles
brew bundle --file ~/.dotfiles/Brewfile

# make these folders BEFORE stowing, or Stow links the whole folder
# into the repo and Claude and Codex start writing their junk in here
mkdir -p ~/.agents/skills ~/.claude/skills ~/.codex ~/.config/mise

# dry run. if it complains about a file, move it aside and try again
cd ~/.dotfiles
stow -n -v zsh p10k git mise agents claude codex

# for real
stow zsh p10k git mise agents claude codex

# oh my zsh (it keeps the linked .zshrc), the prompt and two plugins
sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)" "" --unattended --keep-zshrc
ZC=~/.oh-my-zsh/custom
git clone --depth=1 https://github.com/romkatv/powerlevel10k.git $ZC/themes/powerlevel10k
git clone https://github.com/zsh-users/zsh-autosuggestions $ZC/plugins/zsh-autosuggestions
git clone https://github.com/zsh-users/zsh-syntax-highlighting $ZC/plugins/zsh-syntax-highlighting

# languages
mise install

# show the skills to Claude Code, and block commits that break a skill
~/.dotfiles/bin/agents-sync --global
~/.dotfiles/bin/skills-selfcheck --install-hook
```

Last step. Merge this into `~/.claude/settings.json` so Claude Code picks up new skills every time a session starts.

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

<details>
<summary>My own shell plugins (optional)</summary>

`.zshrc` loads these if they're there and shrugs if they're not.

```bash
mkdir -p ~/dev/iv/open_source && cd ~/dev/iv/open_source
git clone git@github.com:chongivan/zsh-play.git   # play: spin up a scratch folder
git clone git@github.com:chongivan/zsh-cc.git     # cc: Claude Code workspaces
```

`zsh-codex` only exists on my laptop for now. Yes, I know.

</details>

## How it fits together

<p align="center"><img src=".github/how-it-fits.svg" width="860" alt="Stow links ~/.dotfiles into ~/.agents/skills. Codex reads it directly, agents-sync links it into ~/.claude/skills for Claude Code, and skill-god sync backs the repo up to GitHub."></p>

Each skill lives in exactly one folder, `agents/.agents/skills/<name>/`. Codex reads that folder as is. Claude Code only looks in `~/.claude/skills`, so `agents-sync` fills that with links and reruns at the start of every Claude Code session. Write a skill in Codex and Claude Code has it next session.

## Skills

<img src=".github/skills.png" align="right" width="170" alt="The cat in a gold crown sitting on a pile of happy robots, one holding SKILL.md">

`/skill-god` runs the place. In Codex it's `$skill-god`.

| Type | To |
|---|---|
| `/skill-god h` | see every command |
| `/skill-god create <what it's for>` | make a skill |
| `/skill-god edit <skill> <change>` | change one |
| `/skill-god archive <skill>` | put one to sleep |
| `/skill-god restore <skill>` | wake it up |
| `/skill-god sync` | see what's on GitHub and what isn't, then push what you pick |

### The archive

<img src=".github/archive.png" align="right" width="150" alt="The cat and two robots asleep in a cardboard box labelled archive">

Archived skills live in `.skill-archive/` with `SKILL.md` renamed to `SKILL.md.archived`, so no agent finds them. Nothing is deleted, and `restore` brings one back exactly as it was. Archiving only changes this laptop. It reaches GitHub on the next `sync`.

Currently asleep: the Antigravity skills, `favicon` and a few SVG experiments.

<br clear="right">

<details>
<summary><b>Skills that need more than a SKILL.md</b></summary>
<br>

Cloning gets you the instructions. It doesn't get you Photoshop. These skills need something installed or signed in first, and the details are in each `SKILL.md`.

| Skills | Need | Get it |
|---|---|---|
| `yt-dlp`, `watch-video`, `tiktok-transcript` | yt-dlp, ffmpeg, Whisper if you want transcripts | `pipx install yt-dlp` · `brew install ffmpeg` |
| `youtube-transcript` | `youtube-transcript-api` in its own venv | see the skill |
| `music-studio` | FluidSynth, ffmpeg, sfizz, instrument libraries | `brew install fluid-synth ffmpeg`, sfizz is in `references/rendering.md` |
| `pic2svg`, `raster-to-svg-animation` | Pic2SVG binary and its 3.7 GB model, ImageMagick | `brew install imagemagick`. Where Pic2SVG came from is a mystery I still need to write down |
| `svg-optimize` | Node | `npx svgo` |
| `svg-inkscape-white-img`, `tell-inkscape-paste-in-place` | Inkscape | `brew install --cask inkscape` |
| `tell-photoshop-layer-export` | Photoshop | Creative Cloud |
| `gws` | Google Workspace CLI, signed in | `npm i -g @googleworkspace/cli` |
| `posthog` | PostHog CLI, logged in | `npm i -g @posthog/cli` |
| `resend-cli`, `resend`, `react-email` | Resend CLI or SDK, API key | `npm i -g resend-cli` |
| `stripe-docs`, `stripe-best-practices` | Stripe CLI, `stripe login` | `npm i -g @stripe/cli` |
| `aws-account-audit` | AWS CLI v2, SSO profile | `brew install awscli` |
| `google-gcloud-cli`, `youtube-niche-scout` | Google Cloud SDK, signed in | [install guide](https://cloud.google.com/sdk/docs/install) |
| `github-cli` | gh, `gh auth login` | in the Brewfile |
| `cloudflare-wrangler-cli` | Wrangler, Cloudflare login | `npx wrangler` |
| `codex-bridge`, `codex-chat-cleanup`, `worker-batches`, `nuke`, `cx`, `spawn` | the Codex app, plus the bridge's MCP server for `codex-bridge` | `npm i -g @minhspark/codex-mcp-bridge` |
| `stitch` | Google Stitch MCP server | `npx @_davideast/stitch-mcp init` |
| `notion-mcp`, `sound-effects-openverse-api` | Notion MCP server and token | `npx @notionhq/notion-mcp-server` |
| `wa` | WhatsApp MCP server | set up in Codex |
| `skill-god`, `dotfiles-stow-check`, `ag-skill-workflow-create` | Stow | in the Brewfile |

Everything else works straight out of the box.

</details>

## Day to day

```bash
# track another settings file (swap zsh for any package name)
cd ~/.dotfiles && mv ~/.somefile zsh/ && stow -R zsh

# stop linking a package
stow -D zsh

# check the links and scan for leaked secrets
/dotfiles-stow-check        # inside Claude Code or Codex
```

No keys or passwords in here, ever. Files point to where a secret lives and stop there. Personal IDs (chat IDs, cloud project numbers, which account owns which site) live in `~/.agents/PRIVATE.md` and `SITES.md`, which never leave the Mac. `.gitignore` also blocks `.env`, `*.local`, key files and shell history, in case I forget.

## Credits

Some skills are other people's work, vendored with their licences:

| Skills | From | Licence |
|---|---|---|
| `impeccable` | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Apache 2.0 |
| `ui-ux-pro-max` | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT |
| `stripe-docs`, `stripe-best-practices`, `upgrade-stripe` | [stripe/ai](https://github.com/stripe/ai) | MIT |
| `resend`, `resend-cli`, `react-email`, `email-best-practices` | [resend/resend-skills](https://github.com/resend/resend-skills) | MIT |
| `ant-frontend-design` | [anthropics/skills](https://github.com/anthropics/skills) | Apache 2.0 |

Everything else is mine, under the [MIT licence](LICENSE). The skills above keep their own licences.

<br>

<p align="center"><img src=".github/footer.png" width="200" alt="The cat at a desk at 3am with a mug, lit by a laptop"></p>
<p align="center"><sub>made at 3am · backed up so I can sleep</sub></p>
