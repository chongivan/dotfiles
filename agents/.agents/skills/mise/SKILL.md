---
name: mise
description: Resolve mise-managed runtime paths when shell activation isn't available. Auto-activates when npx, node, python, cargo, or other mise-managed tools fail with 'command not found'.
---

# Mise Runtime Path Resolution

> Encode mise shim paths so workflows never waste tokens discovering them.

## When to Use

- Any time `npx`, `node`, `python`, `cargo`, or other tools fail with `command not found`
- When running commands in non-interactive shells (Antigravity terminal, scripts)
- When a workflow needs a mise-managed runtime

## The Problem

Antigravity's terminal doesn't source `~/.zshrc`, so `mise activate zsh` never runs.
Bare `npx`, `node`, `python` etc. are not on PATH. Every session wastes tokens rediscovering this.

## The Fix — PATH Prefix Pattern

Prepend the mise install path to `PATH` inline:

```bash
PATH="$HOME/.local/share/mise/installs/<tool>/<version>/bin:$PATH" <command>
```

## Known Installs

| Tool   | Version(s)         | Bin Path |
|--------|-------------------|----------|
| node   | 24.13.1 (latest)  | `$HOME/.local/share/mise/installs/node/24.13.1/bin` |
| python | 3.13.12 (latest)  | `$HOME/.local/share/mise/installs/python/3.13.12/bin` |
| rust   | 1.94.1 (latest)   | `$HOME/.local/share/mise/installs/rust/1.94.1/bin` |

## Quick-Reference Commands

### Node / npx
```bash
PATH="$HOME/.local/share/mise/installs/node/24.13.1/bin:$PATH" npx -y <package>
PATH="$HOME/.local/share/mise/installs/node/24.13.1/bin:$PATH" node <script>
PATH="$HOME/.local/share/mise/installs/node/24.13.1/bin:$PATH" npm run dev
```

### Python
```bash
PATH="$HOME/.local/share/mise/installs/python/3.13.12/bin:$PATH" python3 <script>
PATH="$HOME/.local/share/mise/installs/python/3.13.12/bin:$PATH" pip install <package>
```

### Rust / Cargo
```bash
PATH="$HOME/.local/share/mise/installs/rust/1.94.1/bin:$PATH" cargo build
```

## Version Discovery

If the known version above is stale, discover the current one:

```bash
ls ~/.local/share/mise/installs/<tool>/
```

Pick the most specific version (e.g. `24.13.1` not `24` or `latest`).

## Rules

1. **Always use the PATH prefix pattern** — never try `eval "$(mise activate zsh)"` (it's slow and unreliable in non-interactive shells)
2. **Use full version paths** — `24.13.1` not `latest` (the `latest` symlink may not exist for all tools)
3. **Never run `mise use -g`** — per user rules, never modify global mise config without explicit approval
4. **Update this file** when you discover a version has changed — keep the table current
