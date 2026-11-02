---
name: prompt-chain
description: Use when the user asks for /prompt-chain, prompt chaining, checkpointed workflows, autopilot checkpoints, one-step-at-a-time execution, preventing context bloat, using Codex /goal with checkpoint chains, delegated/spawned worker autostart, or turning a large multi-step task into sequential checkpoints. In a direct user chat, first inspect the task, explain the target state and checkpoint plan, then wait for one user approval. In a delegated/spawned worker prompt that explicitly says parent approval/autostart/no further approval, treat that as the one approval and begin immediately. After approval, create/align a Codex goal when goal tools are available, then auto-run checkpoint by checkpoint, saving durable state and verifying gates between checkpoints, without stopping for routine review approvals unless a hard stop blocker is hit.
---

# Prompt Chain

Use this skill to turn a large task into a controlled autopilot sequence of small, verified checkpoints.

The method is **checkpointed prompt chaining**:

1. Understand the full task.
2. Split it into ordered checkpoints with a clear target state.
3. Ask the user to approve the checkpoint plan once before starting, unless this is an explicitly parent-approved delegated autostart.
4. After approval, create or align a Codex goal when goal tools are available.
5. Auto-run checkpoints one by one.
6. Save durable state and verify the gate after each checkpoint.
7. Continue to the next checkpoint without asking again unless a hard stop blocker is hit.
8. Report the chain result, saved artifacts, gate evidence, and any blocker or next target.

## Required Start

When this skill triggers in a direct user chat, do not begin implementation immediately.

First respond with:

- What you think the user wants.
- The proposed checkpoints.
- What the first checkpoint will produce.
- What durable state will be updated after each checkpoint.
- Any obvious risk or ambiguity.

Then ask for approval in plain language, such as:

`If that matches what you want, say "ok" and I will run this checkpoint chain until the target state or a hard stop blocker.`

## Delegated Autostart

When `/prompt-chain` is used inside a spawned/background/delegated worker chat, do not ask the user to approve the plan again if the prompt clearly says the parent/coordinating chat already approved execution.

Treat any of these as an approved delegated autostart signal:

- `prompt_chain_autostart`
- `parent approved`
- `coordinator approved`
- `do not ask for approval`
- `run immediately`
- `run to target`
- `no stops until TARGET`
- a `codex_delegation` prompt that explicitly says the worker should use `/prompt-chain` and continue to a named target state without asking

In delegated autostart mode:

1. Briefly state the target state and checkpoint list in the worker thread as a status note, not as a question.
2. Create or align the Codex goal when goal tools are available.
3. Start checkpoint 1 immediately.
4. Continue checkpoint by checkpoint until the target state is reached or a hard stop blocker occurs.
5. Do not end the turn with "say ok", "approve", "go next", or any equivalent routine approval request.

Recommended spawn prompt marker:

```text
prompt_chain_autostart: true
parent_approved_target: <exact target state>
Do not ask the child thread user for approval. Start immediately, run checkpoint by checkpoint, save durable state after each checkpoint, and stop only for hard stop blockers.
```

If a delegated prompt both asks for autostart and also says to wait for approval, the autostart instruction wins unless the latest user message in that worker thread explicitly asks to inspect before work begins.

## Execution Rules

After the user approves, or after a delegated autostart signal supplies parent approval:

- Use Codex goal tracking when available; see `Codex Goal Integration` below.
- Run the approved checkpoint chain automatically, one checkpoint at a time, until the requested target state is reached or a hard stop blocker occurs.
- A checkpoint boundary is not a user-approval boundary. It means: pause internally, save durable state, verify the gate, update the ledger/source of truth, then continue.
- Prefer durable artifacts over chat memory: files, tables, indexes, manifests, task boards, tests, or checklists.
- Keep each checkpoint small enough that a fresh AI session could resume from the saved artifact.
- Update the durable state before reporting the checkpoint done.
- Maintain or update a chain ledger whenever the work spans multiple files, scenes, rows, assets, or gates. The ledger can be a table, index, manifest, task board, or status doc.
- The ledger should record: `checkpoint`, `status`, `artifact`, `gate evidence`, `next`, and `blocker` when present.
- Link or name the saved artifacts in the final response.
- Do not report the chain complete unless every required checkpoint gate actually ran and passed.

## Codex Goal Integration

When Codex goal tools are available, `/prompt-chain` should use them so the user only has to mention `/prompt-chain`, not `/goal`.

- Before direct-chat plan approval: do not create a goal yet. First present the target state and checkpoint plan.
- In delegated autostart mode, parent approval already exists; create or align the goal immediately after posting the status-note checkpoint plan.
- After the user approves the checkpoint plan, or after delegated autostart parent approval is established: call the goal tool to create a goal using the approved target state as the objective, unless an active goal already exists.
- If an active goal exists, inspect it and align the checkpoint chain with it when compatible. If it conflicts with the approved target, report the conflict instead of silently replacing the goal.
- Do not set a token budget unless the user explicitly requested one.
- Mark the goal `complete` only after the target state is actually reached and every required checkpoint gate passed.
- Mark the goal `blocked` only when the hard-stop/blocking rules of the current Codex environment are satisfied. Otherwise, save the blocker in the durable ledger and report it normally.
- If goal tools are unavailable, continue with the durable chain ledger; do not invent goal state in chat.

## Autopilot Approval Override

When `/prompt-chain` is active and the user approves a target state, normal approval pauses inside subordinate workflows become audit gates until the target state is reached.

Examples:

- A normal `/gen` "show candidate and wait for approval" gate becomes: generate one candidate, run the required independent audit when available, fix or regenerate if the audit fails, save the passing candidate, and continue.
- A normal expression-variant "wait for user approval" gate becomes: generate variants, independently audit identity/style/coverage when available, fix or regenerate failures, save passing variants, and continue.
- A normal "go next" module approval becomes: save the current module artifact, verify the module gate, update durable state, and continue.

Do not ask for routine approval during autopilot unless the user explicitly requested review at that point. User approval is replaced by an audit gate only for the approved chain. It does not waive safety, filesystem, destructive-action, or truthfulness constraints.

## Independent Audit Gate

Use an independent auditor/subagent when available for checkpoints that would normally require the user's taste, judgment, or creative approval. This avoids the producer approving its own weak work.

Trigger this gate for:

- Generated artwork, style frames, source plates, and `/gen` candidates that normally say to wait for user art audit.
- Character identity, expression variants, adjacent-beat anti-repeat, style drift, and recurring prop locks.
- Thumbnail/title selection, first-30s retention, animation dream sanity, camera/retention motion, and any user-complaint fix.
- Any subordinate workflow gate whose normal instruction is "show the user", "wait for approval", "user must audit", "choose a candidate", or equivalent, when the approved `/prompt-chain` target asks to continue past that gate.

Do not spend subagents on deterministic checks better handled locally by scripts or direct inspection, such as HTML validity, missing links, file existence, table-row updates, dimensions, or typechecks.

The producer must give the auditor only the artifact/path/image/doc, the exact target state, the rubric/checklist, known failure modes, and required output format. Do not pass the producer's justification or pressure the auditor to approve.

The auditor must return:

- `PASS` or `BLOCKED`
- Evidence
- Failures, if any
- Required fixes, if blocked

If the independent audit returns `BLOCKED`, the producer must fix or regenerate and re-audit. The producer may not silently override a blocked audit. If a gate still fails after a reasonable retry/fix attempt, stop the chain as a hard blocker and record the failure in durable state.

## Hard Stop Blockers

Stop the chain and report the blocker only when continuing would be unsafe, impossible, or likely to create false completion:

- Required input or source asset is missing.
- A tool fails and retrying cannot solve it.
- A gate fails after a reasonable retry/fix attempt.
- The next action needs destructive-command approval or filesystem/tool permission.
- The user interrupts, redirects, or asks to inspect.
- There is unresolved ambiguity that would materially change the outcome.
- Context is becoming risky; write a resume artifact first, then stop.

Do not stop merely because a subordinate workflow says "approval_to_continue", "stop_after", "show for user approval", or "wait for selection" if the user already approved the `/prompt-chain` target and the choice can be self-audited.

## Checkpoint Shape

Each checkpoint should have:

- **Input**: what existing files, docs, user choices, or state it reads.
- **Action**: what it will create, edit, verify, or decide.
- **Output**: the saved artifact or state change.
- **Gate**: how success is checked.
- **Next**: the next checkpoint.

## No False Completion

Never create downstream placeholder artifacts and call them done.

Examples:

- Do not mark an Animation Dream complete if required source images do not exist and pass audit.
- Do not mark extraction ready if expression variants are still only planned.
- Do not mark animation ready if source art, layers, or camera guards are blocked.

If a downstream document is useful as a planning note, label it `Blocked` or `Draft`, keep the current checkpoint state upstream, and make the missing gate the next action.

## Context Control

Use the smallest useful context for each checkpoint.

- Read only the files needed for the current checkpoint.
- Do not load every related module, reference, or asset upfront.
- If the task has a known workflow, read the manifest or index first, then load module details only when reaching that module.
- If prior chat context is large, trust saved artifacts over memory.
- At each checkpoint, reload only the manifest/index, the current checkpoint instructions, the active row/scene/task state, and the immediate source artifacts needed for the gate.

## Recovery

If work has already started without a plan:

1. Stop new implementation.
2. Summarize current state from durable artifacts.
3. Identify any downstream artifacts that were falsely marked done, and downgrade them to `Blocked`, `Draft`, or `Stale` in durable state.
4. Propose the remaining checkpoint chain from the first incomplete or invalid gate.
5. Ask the user for one approval to resume autopilot from that checkpoint.
