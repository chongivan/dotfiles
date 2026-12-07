---
name: server
description: Kill all likely development server processes for the current project and start the project server fresh. Use when the user invokes /server or $server, asks to restart or start the local dev server, kill current project servers, clear ports for the active repo, or run the app locally from the current project directory.
---

# Server

Restart the active project's local server without touching unrelated projects.

## Quick Start

Run the bundled helper from the current working directory:

```bash
python3 ~/.agents/skills/server/scripts/server.py --cwd "$PWD"
```

Use `--dry-run` first when you need to inspect what would be killed or when the project/server shape is unfamiliar.

## Behavior

- Treat the caller's current directory as the invocation context.
- Find the nearest project root by walking upward for common markers such as `package.json`, `vite.config.*`, `astro.config.*`, `next.config.*`, `mix.exs`, `pyproject.toml`, `Cargo.toml`, `go.mod`, or `Makefile`.
- Kill only likely development-server processes whose working directory or command path is inside that project root.
- Include listening child processes and matching package-manager parent processes for the same project.
- Start the detected dev command in the background and write logs to `.codex/server.log` in the project root.
- Report the project root, killed PIDs, start command, PID, log path, and any detected local URL.

## Command Detection

Prefer, in order:

1. `package.json` script `dev`, using the lockfile's package manager when obvious: `pnpm`, `yarn`, `bun`, then `npm`.
2. `package.json` script `start` if no `dev` script exists.
3. `mix phx.server` for Phoenix projects with `mix.exs`.
4. `make dev` when a `Makefile` defines a `dev` target.

If detection fails or looks unsafe, stop and ask the user which command to run. Do not invent a server command.

## Safety

- Never kill by port alone unless the owning process also belongs to the current project root.
- Never run broad destructive commands such as `pkill node`, `killall node`, or `lsof | xargs kill`.
- If sandboxing blocks process inspection, killing, or starting the server, rerun the helper with escalation and explain that it needs to manage local processes for this project.
- After starting, if a browser preview is relevant and available, open the detected local URL in the in-app Browser so the user can see it.
