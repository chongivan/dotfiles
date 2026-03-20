# Ivan's Dotfiles

Managed with [GNU Stow](https://www.gnu.org/software/stow/).

## Packages

| Package | Files | Description |
|---------|-------|-------------|
| `zsh` | `.zshrc`, `.zprofile` | Shell config, aliases, `play()` function |
| `p10k` | `.p10k.zsh` | Powerlevel10k prompt theme |
| `git` | `.gitconfig` | Git user, aliases, LFS |
| `mise` | `.config/mise/config.toml` | Runtime versions (node, python, etc.) |
| `gemini` | `.gemini/` | Antigravity global workflows, skills, MCP config, rules |

## Setup on a new machine

```bash
# 1. Install Stow
brew install stow

# 2. Clone this repo
git clone git@github.com:chongivan/dotfiles.git ~/.dotfiles

# 3. Stow all packages
cd ~/.dotfiles
stow zsh p10k git mise gemini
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
```
