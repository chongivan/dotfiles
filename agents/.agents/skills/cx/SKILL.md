---
name: cx
description: Use when the user asks to run /cx, use cx, open a folder/project in Codex Desktop, switch Codex to a project, inspect the cx command, or troubleshoot why cx is not found. cx is a zsh shell function loaded from the user's zsh-codex plugin, not a standalone binary, so agents must inspect zsh config/functions before saying it is unavailable.
---

# cx

Use this skill to open folders or known Codex projects in Codex Desktop with the user's `cx` zsh helper.

## Key Fact

`cx` is a zsh function, not necessarily a binary on `PATH`.

The user's `.zshrc` sources:

```zsh
source "$HOME/dev/iv/open_source/zsh-codex/codex.plugin.zsh"
```

The plugin defines `cx` in:

```text
~/dev/iv/open_source/zsh-codex/codex.plugin.zsh
```

Do not conclude that `cx` is missing only because `command -v cx` fails in a non-interactive shell.

## Inspect cx

Prefer these checks:

```bash
rg -n "zsh-codex|cx|CODEX_OPEN_CMD" "$HOME/.zshrc" "$HOME/.zprofile"
zsh -ic 'type cx'
zsh -ic 'which cx'
sed -n '1,240p' "$HOME/dev/iv/open_source/zsh-codex/codex.plugin.zsh"
```

If interactive zsh emits Oh My Zsh cache, compdump, or gitstatus warnings inside the sandbox, still read the useful `type cx` / `which cx` output. Those warnings do not mean `cx` is unavailable.

## Run cx Reliably

For opening a known folder, avoid relying on full interactive Oh My Zsh startup. Source only the plugin in a clean zsh process:

```bash
zsh -fc 'source "$HOME/dev/iv/open_source/zsh-codex/codex.plugin.zsh"; cx /absolute/path/to/project'
```

For the Maki Mistake project:

```bash
zsh -fc 'source "$HOME/dev/iv/open_source/zsh-codex/codex.plugin.zsh"; cx ~/dev/my-project'
```

Expected success output includes:

```text
Opening Codex Desktop at /Applications/Codex.app...
Opening workspace /absolute/path/to/project...
Codex Desktop: /absolute/path/to/project
```

## Common Usage

- `cx` or `cx ls`: list known Codex projects.
- `cx cd <name>`: change directory to a known project inside an interactive shell.
- `cx <name>`: open a known Codex project in Codex Desktop.
- `cx <path>`: open a folder path in Codex Desktop.
- `cx .`: open the current folder in Codex Desktop.

## Permission Notes

Opening Codex Desktop is a GUI app launch. In sandboxed Codex sessions, run the final `cx` invocation with escalation when required.

Use a concise justification such as:

```text
Do you want to open /path/to/project in Codex Desktop via your cx shell function?
```
