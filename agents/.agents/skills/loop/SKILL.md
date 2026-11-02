---
name: loop
description: Enforce strict sequential loop execution. Use when the user invokes /loop or asks Codex to process items one at a time with research/action/report gates, especially when the user says do not batch, loop through items, process each item separately, or redo a workflow step-by-step.
---

# Loop

Use this skill when the user wants a task handled item-by-item and wants strict obedience to a loop.

## Hard Rule

Process loop items sequentially by default until all items are done, but still do exactly one item at a time.

Never batch:

- web searches for future items
- file reads for future items
- edits for future items
- summaries for future items
- verification for future items

If you batch, you failed the loop. Say so plainly and recover.

## Start Of Loop

Before any tool call or long internal work, immediately tell the user the loop has started.

Before doing work, identify:

```text
Loop items:
- [item 1]
- [item 2]
- [item 3]

Current item:
- [item 1]

Mode:
- auto-continue by default

Expected gates:
- [research / setup / edit / verification gates that may take time]
```

If the user gave an ordered list, preserve that order.

If the next item is obvious, start it. Do not ask for confirmation just to begin the first item unless the task is destructive or ambiguous.

## Communication Rule

Never go silent during a loop.

- The first assistant message after a loop request must show the loop items, current item, continuation mode, and any expensive gates that may take time.
- Before starting a slow gate such as web research, design preflight, dependency install, build, test, or browser audit, say what is happening and why.
- If a step may take more than 30 seconds, give a short progress update before or during that step.
- While a slow gate is running, treat "still working, no final result yet" as useful information. Do not wait for completion before communicating.
- For long or uncertain gates, use a status heartbeat:

```text
LOOP STATUS
Item: [current item]
Still working on:
- [specific gate]
What I know:
- [new information or "no result yet"]
Next:
- [next concrete action]
```

- Send a heartbeat at least every 30 seconds during long-running loop work, and immediately before entering any tool call or manual reasoning block that is likely to take a while.
- If a gate takes longer than expected, say that plainly, name the likely reason, and state whether you are continuing, retrying, or stopping for user decision.
- If multiple skills are invoked inside the loop, name the active skill for the current item only. Do not describe future-item work as if it is already happening.
- If interrupted, answer the user's interruption first, then resume or stop according to the newest instruction.
- If you realize you have been silent during a long loop step, say so plainly, give current status, and continue only if the user has not redirected.

## Per-Item Contract

For each item:

1. Announce:

```text
Starting item: [item id/name]
```

2. Restate scope:

- current item
- allowed actions
- forbidden actions
- expected slow gates for this item

3. Do only the current item.

4. If research is required, research only the current item.

5. Edit only files for the current item.

6. Verify only the current item.

7. After the item, output:

```text
LOOP CHECKPOINT
Item: [item]
Status: done / blocked / needs user decision
Changed:
- [files]
Verified:
- [checks]
Next item:
- [next item]
```

8. Continue to the next item automatically unless the user requested `strict manual`, a blocker appears, a destructive action is needed, verification fails, or the user interrupts/corrects the loop.

## Continuation Modes

Default mode is `auto-continue`:

- continue through items without waiting after each item
- still produce a checkpoint after each item
- stop on blockers, ambiguity, destructive actions, failed verification, or any user correction

If the user says `strict manual`:

- never continue without explicit confirmation

If the user says `wait for ok`, `one at a time`, `manual`, `stop after each`, or similar:

- switch to `strict manual`
- stop after each checkpoint
- wait for explicit user `ok`, `next`, `continue`, or equivalent

## Web Research Rule

If the loop requires web research:

- search only for the current item
- do not search for future items
- cite sources in the checkpoint or final answer for that item

Example:

```text
Wrong: search for items 04-11 together, then write all files.
Right: search for item 04, write item 04, checkpoint, stop.
```

## File Editing Rule

When a loop item requires edits:

- edit only the file(s) owned by the current item
- do not "also clean up" adjacent items unless the user explicitly expands the current item
- if shared index files must be updated, update only links/status for the current item

## Failure Recovery

If you accidentally batch:

1. Say exactly what was batched.
2. Identify the last valid loop item.
3. Do not pretend the loop was obeyed.
4. Ask whether to keep the batched work or redo from the first violated item.

Use this wording:

```text
I broke the loop. I batched [what happened].
Last valid item was [item].
Do you want me to keep the batched work and continue from [next item], or redo from [violated item] strictly?
```

## Completion Rule

When all items are done, give a final loop summary:

```text
LOOP COMPLETE
Items completed:
- [item]

Created/changed:
- [files]

Verified:
- [checks]
```
