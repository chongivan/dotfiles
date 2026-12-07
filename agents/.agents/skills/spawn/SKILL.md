---
name: spawn
description: Create, title, inspect, or message background Codex chats/threads with the Codex app thread tools. Use when the user invokes /spawn or $spawn, asks to spawn a chat, create one or many new chats, inject prompts into chats, name/rename spawned chats, or coordinate scene-worker/background agent threads.
---

# Spawn

Use this skill to create or steer background Codex chats reliably.

## Required Tool Pattern

1. Use `tool_search` first if the thread tools are not already loaded. Search for:
   `create_thread send_message_to_thread list_threads set_thread_title read_thread`.
2. Use the `codex_app` thread tools, not shell scripts, browser automation, or UI clicking.
3. For repo/project work, create project threads with the current workspace root as `projectId` and local environment:

```json
{
  "target": {
    "type": "project",
    "projectId": "/absolute/path/to/workspace",
    "environment": {"type": "local"}
  },
  "prompt": "...",
  "thinking": "high"
}
```

4. For general non-project work, use a projectless target only when the user clearly does not want the current project.
5. After creating each thread, immediately call `set_thread_title` when the user requested a name or when names help track many spawned chats.
6. If a create call times out, do not blindly retry. First call `list_threads` with the intended title or prompt keywords to see whether the thread was created. Retry only if it is not found.

For workers assigned IAB preview checks, include the exact episode or project URL when known. Instruct the worker to recheck browser and tab inventory after its final reviewer response and immediately before handoff. As soon as the exact URL appears in inventory or ambient context, attach to that existing tab without reloading and continue verification. A queued open or earlier missing-provider error applies only to that attempt. Respect explicit access denials.

## Prompt Injection

When spawning from an existing coordination chat, wrap the user’s requested prompt so the worker can see the delegation source:

```xml
<codex_delegation>
  <source_thread_id>THREAD_ID_IF_KNOWN</source_thread_id>
  <input>USER_REQUESTED_PROMPT</input>
</codex_delegation>
```

If the current source thread id is unknown, omit the tag or write `unknown`; do not block on it.

## Naming Rules

- If the user gives an exact title, use it exactly.
- For numbered scene workers, use `Generate scene XX` unless the user specifies another format.
- Preserve spacing and capitalization in user-provided names.
- When spawning ranges, title every thread after creation and keep a simple scene-to-thread-id mapping in your own working notes.

## Model And Thinking

- If the user specifies a model or effort, pass `model` and/or `thinking` to `create_thread` or `send_message_to_thread`.
- If not specified, omit `model` to inherit defaults and use `thinking: "high"` for ordinary worker chats.
- Use higher thinking only when the delegated task truly needs it or the user asked for it.

## Common Workflows

### Spawn One Named Chat

1. `create_thread` with the requested prompt.
2. `set_thread_title` to the requested title.
3. Tell the user it was created.

### Spawn Numbered Scene Chats

For each scene number:

1. Build the input prompt, for example:
   `[$gen](/path/to/SKILL.md) scene 31`.
2. `create_thread` in the current project.
3. `set_thread_title` to `Generate scene 31`.
4. Continue through the range. If one fails or times out, check for duplicates before retrying.

### Message Existing Chats

1. Use `list_threads` to find likely targets.
2. Use `read_thread` if needed to confirm the right chat.
3. Use `send_message_to_thread` with the follow-up prompt.
4. Report which chats were messaged.

## Final Response

Keep the final short: say what was spawned or messaged, include titles and any failures/timeouts. Do not expose internal tool JSON unless the user asks.
