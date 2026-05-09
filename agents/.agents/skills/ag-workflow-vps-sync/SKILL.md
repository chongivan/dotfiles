---
name: ag-workflow-vps-sync
description: >
  sync local Antigravity global workflows to a VPS via rsync over SSH
---

# ag-workflow-vps-sync

Converted from Antigravity global workflow `ag-workflow-vps-sync.md`. Follow these instructions when the user invokes /ag-workflow-vps-sync or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.


// turbo-all

**Host argument:** If a host is provided (e.g., `/ag-workflow-vps-sync nx`), skip Step 1 and use that as the SSH host. Otherwise, ask.

## Step 1 — Get SSH host

If no host argument was provided, ask:

> **What is your SSH host alias?** (e.g., `nx`, `prod`, `vps`)
> This should match a `Host` entry in your `~/.ssh/config`.

Wait for the user to respond. Use their answer as `HOST` for all subsequent steps.

## Step 2 — Ensure remote path exists

Run:

```bash
ssh HOST "mkdir -p /home/nexus/.gemini/antigravity/global_workflows"
```

This is safe — `mkdir -p` creates the path if missing, no-ops if it already exists.

## Step 3 — Sync

Run:

```bash
rsync -avzL ~/.gemini/antigravity/global_workflows/ HOST:/home/nexus/.gemini/antigravity/global_workflows/
```

## Step 4 — Summary

After sync completes, show:

```
✅ Workflows synced → HOST:/home/nexus/.gemini/antigravity/global_workflows/
```
