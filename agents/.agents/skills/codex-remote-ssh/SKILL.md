---
name: codex-remote-ssh
description: Set up, verify, or troubleshoot Codex Desktop remote workspaces over SSH. Use when the user wants Codex to work inside a server through an SSH alias or host, asks for "proper remote Codex mode", wants to connect Codex Desktop to a remote machine such as `ssh nx`, asks why Codex CLI is needed on the remote host, or needs help with remote Codex login, install, PATH, app-server, or SSH host setup.
---

# Codex Remote SSH

## Overview

Help the user connect Codex Desktop on their local machine to a remote server over SSH, so the chat remains local while Codex works in the remote filesystem and shell. Keep the user oriented: explain which part runs locally, which part runs remotely, and why the remote Codex CLI exists.

## Workflow

### 1. Confirm The Mode

Distinguish these modes before changing anything:

- Plain SSH help: the user types commands, Codex guides.
- SSH command mode: Codex runs individual `ssh <alias> ...` commands from the local session.
- Proper remote Codex mode: Codex Desktop connects to the SSH host and starts/uses Codex on the remote machine.

Proceed with this skill when the user wants the third mode.

### 2. Safety Rules

- Treat the SSH host as a real server, possibly production.
- Do not ask the user to paste private keys, passwords, API keys, or access tokens into chat.
- Use the user's SSH alias exactly as given, for example `ssh nx`.
- Start with harmless read-only checks.
- Ask for approval before installing software, changing shell startup files, editing service configs, restarting services, opening firewall ports, or running long-running daemons.
- Prefer the official OpenAI Codex docs for current install/login/remote-connection details; OpenAI product behavior can change.

### 3. Preflight The SSH Host

Use small checks first. Replace `<alias>` with the user's SSH alias:

```bash
ssh <alias> 'hostname; whoami'
ssh <alias> 'uname -s; uname -m; echo SHELL=$SHELL; printf "%s\n" "$PATH"'
```

Then check whether Codex is already available through the remote login shell:

```bash
ssh <alias> 'bash -lc "command -v codex; codex --version; codex login status"'
```

If `codex` fails in a plain remote command but works with `bash -lc`, explain that this is a shell startup/PATH difference and may still be acceptable for Codex Desktop remote setup.

### 4. Install Codex On The Remote Host

If Codex CLI is missing, use the current official install instructions. When using the official standalone installer, the command is typically:

```bash
ssh <alias> 'curl -fsSL https://chatgpt.com/codex/install.sh | sh'
```

After installing, verify from a fresh login shell:

```bash
ssh <alias> 'bash -lc "command -v codex; codex --version"'
```

### 5. Authenticate Codex On The Remote Host

Check login status:

```bash
ssh <alias> 'bash -lc "codex login status"'
```

If not logged in, start device authorization in a TTY:

```bash
ssh -tt <alias> 'bash -lc "codex login --device-auth"'
```

Tell the user to open the printed URL and enter the one-time code. Keep the SSH command open while waiting. If the code expires, cancel cleanly and restart the login flow.

Use API key or access-token login only when the user explicitly requests it, and never ask them to paste secrets into chat.

### 6. Verify Remote Readiness

After login, verify:

```bash
ssh <alias> 'bash -lc "codex login status; codex doctor"'
```

If `codex doctor` is noisy, summarize only the actionable issues.

### 7. Finish In Codex Desktop

Guide the user through the local app:

1. Open Codex Desktop settings.
2. Go to Connections or remote connections.
3. Add/select the SSH host alias, for example `nx`.
4. Choose the remote project directory.
5. Start a Codex session in that remote workspace.

Explain the mental model in one sentence: Codex Desktop stays on the Mac, SSH carries the connection, and the remote Codex CLI is the worker that reads files and runs commands on the server.

## Troubleshooting

- If `ssh <alias>` fails, fix SSH config or keys before touching Codex.
- If `codex` is installed but not found, check whether `~/.local/bin` is on `PATH` for the remote login shell.
- If login hangs, confirm the user completed the device-code page before the expiration time.
- If the desktop app cannot connect after CLI login, re-check the SSH alias from the local machine and run `codex doctor` on the remote host.
- Do not expose Codex app-server ports publicly. Prefer the Codex Desktop SSH connection flow.

## Response Style

Use plain language. Give the user one concrete next step at a time when authentication or app UI action is required. When reporting completion, include the SSH alias, remote username/hostname when known, Codex CLI version, login status, and the next action inside Codex Desktop.
