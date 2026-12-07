---
name: worker-batches
description: 'Run a job in batches of temporary worker chats, review their outputs, request repairs and delete accepted workers. Use when explicitly invoked or when the user requests this worker lifecycle.'
---

# Worker batches

The parent owns delivery. Take the items, worker instructions or skill, batch size, acceptance criteria and final report from the request. Use five workers per batch if no size is given. An explicit invocation authorizes creating and retiring this run’s workers. A general request to parallelize work alone does not authorize deleting chats.

1. **Dispatch.** In Codex use the desktop chat tools. Create one user-visible worker per item in the current Local checkout. Pass a project target with the current workspace root as projectId and environment {"type":"local"}. Give each worker its own files or temp directory, a definition of done and any measurements it must return. Tell it to leave shared reports to the parent and to create no additional chats. Record the ID and host returned at creation, item, project and status in the parent’s run notes. If dispatch is ambiguous after a timeout, reconcile before retrying. Never adopt a pre-existing chat by matching its title.
2. **Review.** Use wait_threads with cursors, then inspect the actual deliverables and check the task-specific acceptance criteria. Send concrete repairs to the same worker with send_message_to_thread. Recheck its revised work. Keep the entire batch available until every item passes. If one is blocked, report it and preserve the batch for follow-up.
3. **Save results.** Before retiring any chats, save the accepted artifacts where requested and retain the item-to-output mapping, measurements and outstanding limitations in the parent. For a size-reduction run, record before/after bytes and savings per item.
4. **Retire the batch.** For Codex follow the procedure below. For another agent host use its native worker lifecycle. If it cannot permanently delete worker conversations, disclose that limitation rather than treating a closed worker as deleted.
5. **Advance.** After successful cleanup, start the next batch (the last may be smaller). Resume interrupted runs from the creation IDs, review outcomes and cleanup receipts already recorded by the parent. Report the requested results, any failed cleanup and its exact item.

## Codex desktop retirement

- For each worker, match its recorded creation ID and local host to the current project, confirm the latest turn is completed and idle, the batch has passed review, and there are no pins, unfinished goals, schedules or descendants. Do not retire a parent, active worker, user-retained chat, or any ID outside this run. Stop if provenance, activity or ownership is unclear.
- Call the running desktop app’s set_thread_archived with that exact threadId, hostId and archived=true. Require a successful acknowledgment. This is an app tool call; no screen interaction or app restart is required. For an interrupted retry, check whether the same worker is already archived.
- From the project root, run the bundled helper once per acknowledged worker:
  `python3 ~/.agents/skills/worker-batches/scripts/retire.py WORKER_UUID`
  It checks the local archived record and goal store, rejects descendants, then uses the installed Codex app-server client to call thread/delete. Its database checks are read-only. A missing primary record is allowed only as a verification pass for an already-deleted ID recorded in the run notes.
- If a writer lock persists, retain the ID and retry after the worker releases it. If only the catalog entry remains, report the stale sidebar entry. Do not erase catalog rows or restart the app as part of this workflow. Report stored-state verification separately from visual confirmation.
