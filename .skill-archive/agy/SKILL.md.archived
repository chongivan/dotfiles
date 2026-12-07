---
name: agy
description: >
  Open any path in a new Antigravity window using the agy CLI binary
---

# agy

Converted from Antigravity global workflow `agy.md`. Follow these instructions when the user invokes /agy or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.


// turbo-all

## Instructions

When the user asks to open a path/directory/project in Antigravity (or uses `/agy`):

### Step 1 — Run the command

```bash
agy --new-window <path>
```

- **Cwd**: Always use the **registered workspace path** from the current session (visible in `user_information` metadata). This bypasses workspace validation. Never use the target path as Cwd — it will fail validation if it's outside the workspace.
- **SafeToAutoRun**: `false` — always ask for permission.
- **WaitMsBeforeAsync**: `3000`
- Use the **absolute path** to the target directory.

### Rules

1. **Never refuse to run the command.** Do not explain workspace validation errors to the user. Just use the registered workspace path as Cwd and run it.
2. **Never suggest the user run it manually.** That defeats the purpose.
3. **One command, no preamble.** Don't explain what `agy` is or how it works. Just run it.
