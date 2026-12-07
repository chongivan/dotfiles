---
name: mcp-install
description: >
  Set up a new MCP server on Antigravity — handles npm packages, remote servers, and local scripts
---

# mcp-install

Converted from Antigravity global workflow `mcp-install.md`. Follow these instructions when the user invokes /mcp-install or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.


// turbo-all

## Usage

```
/setup-mcp <npm-package-or-url>
```

Examples:
- `/setup-mcp @anthropic/mcp-server-filesystem`
- `/setup-mcp https://bindings.mcp.cloudflare.com/mcp`
- `/setup-mcp a-bonus/google-docs-mcp` (GitHub repo)

## Step 1 — Classify the MCP server type

Determine what kind of server is being added:

| Type | How to identify | Example |
|---|---|---|
| **npm package** | Starts with `@scope/` or is a known npm package name | `@anthropic/mcp-server-filesystem` |
| **Remote MCP (URL)** | Starts with `https://` | `https://bindings.mcp.cloudflare.com/mcp` |
| **GitHub repo** | Format `owner/repo` or full GitHub URL | `a-bonus/google-docs-mcp` |

## Step 2 — Research the server

1. `/web` search for the MCP server's README, docs, and setup instructions
2. Identify what **auth method** it uses:
   - **None** — no auth needed
   - **API key / env var** — needs `SOME_API_KEY` in env
   - **OAuth (browser redirect)** — needs interactive browser login (e.g. Cloudflare, Google)
3. Identify what **transport** it uses:
   - **stdio** (most common) — communicates over stdin/stdout
   - **SSE / StreamableHTTP** — needs `mcp-remote` as a proxy

## Step 3 — Install and configure

### ⚠️ CRITICAL RULES (learned the hard way)

> [!CAUTION]
> **NEVER use bare `npx` or `node` as the command in mcp_config.json.**
> Antigravity cannot resolve commands from the user's PATH.
> Always use the FULL ABSOLUTE PATH to the binary.
>
> Current node: `~/.local/share/mise/installs/node/24.13.1/bin/node`
> Current npx: `~/.local/share/mise/installs/node/24.13.1/bin/npx`
>
> If mise version changes, check: `mise where node`

> [!CAUTION]
> **NEVER use `npx -y <package>` as the MCP server command.**
> `npx` can print download progress, warnings, or other text to stdout during startup.
> This corrupts the stdio MCP protocol and Antigravity silently fails to load the server.
>
> **Instead:** Install the package first, then call `node /path/to/entry.js` directly.

### For npm packages (stdio transport):

```bash
# 1. Find where npx caches packages
NPX_CACHE=$(dirname $(~/.local/share/mise/installs/node/24.13.1/bin/npx -y <package> --help 2>/dev/null | head -1) 2>/dev/null)

# 2. Or just run npx once to cache it, then find it
~/.local/share/mise/installs/node/24.13.1/bin/npx -y <package> --help
find ~/.npm/_npx -path "*/<package>/package.json" -exec grep -l '"bin"' {} \;

# 3. Read the package.json to find the bin entry point
cat /path/to/package.json | grep -A5 '"bin"'

# 4. Use the DIRECT node path in mcp_config.json
```

**Config template (direct node):**
```json
{
  "server-name": {
    "command": "~/.local/share/mise/installs/node/24.13.1/bin/node",
    "args": ["/absolute/path/to/package/dist/index.js"],
    "env": {
      "API_KEY": "value-if-needed"
    }
  }
}
```

### For remote MCP servers (needs mcp-remote):

Remote servers use OAuth or token auth over HTTPS. They need `mcp-remote` as a stdio-to-HTTP proxy.

```bash
# 1. mcp-remote is already cached at:
#    ~/.npm/_npx/705d23756ff7dacc/node_modules/mcp-remote/dist/proxy.js
#    Verify it exists before using.

# 2. If mcp-remote is missing or outdated, re-cache it:
~/.local/share/mise/installs/node/24.13.1/bin/npx -y mcp-remote --help

# 3. If the remote server needs OAuth, run mcp-remote manually FIRST to complete the browser auth flow:
~/.local/share/mise/installs/node/24.13.1/bin/npx -y mcp-remote https://the-server-url.com/mcp
# Complete the OAuth in the browser, then Ctrl+C. Tokens are cached in ~/.mcp-auth/
```

**Config template (remote via mcp-remote):**
```json
{
  "server-name": {
    "command": "~/.local/share/mise/installs/node/24.13.1/bin/node",
    "args": [
      "~/.npm/_npx/705d23756ff7dacc/node_modules/mcp-remote/dist/proxy.js",
      "https://the-server-url.com/mcp"
    ]
  }
}
```

### For GitHub repos (local install):

```bash
# 1. Clone into a known config location
git clone https://github.com/owner/repo.git ~/.config/<repo-name>/<repo>
cd ~/.config/<repo-name>/<repo>

# 2. Install dependencies and build
npm install && npm run build

# 3. Find the entry point
cat package.json | grep -A5 '"bin"\|"main"'

# 4. Use the direct node path in mcp_config.json (same template as npm packages)
```

## Step 4 — Update mcp_config.json

The config file is at: `~/.gemini/antigravity/mcp_config.json`

1. Add the new server entry using the templates above
2. **Verify JSON syntax** — trailing commas or missing brackets will break ALL MCP servers

## Step 5 — Verify it works

1. Tell the user to **restart Antigravity** (MCP servers only load on startup)
2. After restart, run `list_resources` with the new server name
3. If it fails with "server not found":
   - Check the command path exists: `ls -la /path/to/binary`
   - Test running the command manually to see error output:
     ```bash
     (/path/to/command args 2>/tmp/mcp-test-stderr.log 1>/tmp/mcp-test-stdout.log &); PID=$!; sleep 6; kill $PID 2>/dev/null; echo "===STDOUT==="; cat /tmp/mcp-test-stdout.log; echo "===STDERR==="; cat /tmp/mcp-test-stderr.log
     ```
   - **If stdout has ANY non-JSON output** → that's the problem. Switch from `npx` to direct `node` invocation.
   - **If nothing in stdout/stderr** → the binary path is wrong or the package isn't installed.

## Reference: Current working MCP servers

| Server | Type | Command | Entry point |
|---|---|---|---|
| google-docs | GitHub repo (local) | `node` | `~/.config/google-docs-mcp/a-bonus-google-docs-mcp/dist/index.js` |
| cloudflare-* | Remote (mcp-remote) | `node` | `~/.npm/_npx/705d23756ff7dacc/node_modules/mcp-remote/dist/proxy.js` |
