---
name: astro-server-host-true
description: >
  Converted Antigravity global workflow
---

# astro-server-host-true

Converted from Antigravity global workflow `astro-server-host-true.md`. Follow these instructions when the user invokes /astro-server-host-true or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.

// turbo-all

## What this does

Adds `server: { host: true }` to the current project's `astro.config.mjs` so that `npm run dev` exposes the dev server on the local network — allowing phones and other devices on the same WiFi to access it.

## Step 1 — Find the Astro config

1. Look for `astro.config.mjs` or `astro.config.ts` in the current workspace root, or in subdirectories if the workspace is a monorepo.
2. If multiple Astro configs are found, list them and ask the user which one to update.
3. If none found, tell the user: `❌ No astro.config.mjs or astro.config.ts found in this workspace.`

## Step 2 — Check if already configured

1. Read the Astro config file.
2. Check if `server:` with `host: true` is already present.
3. If already configured, tell the user: `✅ Already configured — server: { host: true } is present in <file>.` and stop.

## Step 3 — Add the config

1. If the config has a `defineConfig({...})` call, add `server: { host: true },` inside it.
2. If a `server:` block already exists but doesn't have `host: true`, add `host: true` to it.
3. Show the diff to the user.

## Step 4 — Confirm

Tell the user:

```
✅ Added server: { host: true } to <file>

Run `npm run dev` and access from your phone at:
  http://<your-local-ip>:4321
```
