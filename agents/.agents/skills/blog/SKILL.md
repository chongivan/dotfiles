---
name: blog
description: 'Transform raw content into a polished blog post with mandatory claim and link audits. Multi-step skill with isolated verification gates to prevent fabrication.'
---

# Blog Post Writer

> Transform raw content (transcripts, notes, drafts) into a polished, fact-checked, properly-sourced blog post. Present as an artifact for inline review.

## When to Use

- User invokes `/blog`
- User asks to turn a transcript, notes, or rough draft into a blog post
- User wants to write a new blog post on a topic

## Golden Rule

**NEVER write to any file in the user's workspace. ALWAYS output as an artifact.**

---

## ⚠️ MANDATORY EXECUTION MODEL — READ BEFORE ANYTHING ELSE

> **ONE FILE AT A TIME. NO LOOKAHEAD. NO SKIPPING.**
>
> This skill is split into isolated step files ON PURPOSE. Each step is a separate
> file that you read with `view_file` (AG) / `Read` (CC) ONLY when you reach that phase.
>
> **DO NOT read all step files at the start.**
> **DO NOT read the next step until the current step is complete.**
> **DO NOT skip a step because you think you already know what it says.**
>
> The entire point of this architecture is that you cannot see ahead.
> If you read ahead, you defeat the anti-skip mechanism. DON'T.

### Anti-Lookahead Mitigation

The above rules rely on compliance. These mitigations make shortcutting harder than compliance:

1. **Mandatory Fresh Read:** If you have already read a step file before reaching that
   step (e.g., you read Step 4 during Step 2), you MUST re-read it with `view_file`
   when you arrive at that step. Your memory of a previous read is NOT sufficient.
   Context decays. Re-read is cheap. Skipping is not.

2. **Checkpoint Proof:** Each step has Completion Criteria. You must produce the
   required output artifacts (tables, maps, scans) BEFORE reading the next step file.
   If a step requires a table and you didn't produce one, you skipped the step.
   The output IS the proof. No output = no completion = no next step.

3. **Step Isolation Principle:** Each step file contains everything you need for that
   step. Do not carry assumptions from a previous step's instructions into the current
   one. If Step 4 says "scan for X" and you think Step 3 already did it, scan again.
   Redundancy is intentional. Lazy deduplication is a failure mode.

### ⚠️ Context Recovery Gate (MANDATORY after truncation/checkpoint)

> **If context has been truncated, if you are resuming from a checkpoint summary, or if
> the user asks "what's next" and you are relying on memory rather than a file read,
> you MUST run this gate BEFORE answering.**

1. **Re-read this file** (`SKILL.md`) with `view_file`. Not from memory. Fresh read.
2. **Count the steps** in the Execution Sequence table below. The table is the
   ONLY source of truth for how many steps exist. Session summaries, checkpoint
   messages, and your own memory are NOT authoritative.
3. **List completed steps** by checking which step artifacts exist (tables, scans,
   draft updates). If you cannot prove a step was completed, it wasn't.
4. **Identify the next uncompleted step** and resume from there.

**The failure mode this prevents:** Context truncation summaries are written by the
system, not by this workflow. They may say "All 7 steps done" when there are actually
9 steps. If you trust a truncated summary over this file, you will skip steps. That
is the ONE thing this entire architecture exists to prevent. Re-read the file. Count
the steps. Every time.

```
## 🔄 CONTEXT RECOVERY GATE
- SKILL.md re-read fresh: [YES/NO]
- Total steps in Execution Sequence table: [N]
- Completed steps (with proof): [list]
- Next uncompleted step: [N]
- Gate result: [PASS ✅ / FAIL ❌]
```

---

## Execution Sequence

Execute these steps IN ORDER. For each step:
1. Read the step file using `view_file` (AG) / `Read` (CC) — FRESH, even if previously read
2. Execute ALL instructions in that file completely
3. Produce ALL required output artifacts (tables, maps, scans)
4. **Run the Universal Step Transition Gate (see below)**
5. Only after the gate passes, read the next step file

| Step | File | What It Does |
|---|---|---|
| 1 | `steps/01-receive-input.md` | Gather raw content from the user |
| 2 | `steps/02-extract-core.md` | Identify thesis, audience, tone, structure |
| 3 | `steps/03-landscape-scan.md` | Broad research + opinion grouping + user picks |
| 4 | `steps/04-write-draft.md` | Write the full draft (loads references as needed) |
| 5 | `steps/05-claim-audit.md` | Claim extraction table + pattern scans |
| 6 | `steps/06-source-and-link.md` | URL verification gate + link insertion |
| 7 | `steps/07-link-audit.md` | Link necessity table + anchor text audit |
| 8 | `steps/08-seo-title.md` | SEO title generation + meta description |
| 9 | `steps/09-illustrations.md` | Visual opportunity scan + interactive component implementation |

After Step 9, present the artifact with all audit summaries.

### ⛔ Universal Step Transition Gate (MANDATORY — runs after EVERY step)

> **You MUST run this gate after completing each step, BEFORE reading the next step file.**
> This is not optional. This is not "if you feel like it." This runs 9 times total.
> If you skip it, you are skipping the execution model itself.

After finishing a step, STOP. Switch from "doer" mode to "auditor" mode.
Produce the following block **in your response** (not internally):

```
## 🔒 STEP [N] TRANSITION GATE
- Step file read fresh: [YES/NO]
- Completion criteria from step file (list them):
  - [ ] [criterion 1] — [DONE/MISSING]
  - [ ] [criterion 2] — [DONE/MISSING]
  - [ ] ...
- Mandatory outputs produced in this response:
  - [list every table, scan, map, or artifact this step required]
- Missing outputs: [NONE / list what's missing]
- Gate result: [PASS ✅ / FAIL ❌]
```

**Rules:**
1. You MUST copy the completion criteria from the step file you just read. Not from memory. From the file.
2. You MUST check each criterion against what you actually produced. Not what you think you produced.
3. If ANY criterion is MISSING, the gate result is FAIL. Go back and complete it before proceeding.
4. If the gate result is FAIL, you may NOT read the next step file. Fix first. Then re-run the gate.
5. This block must be VISIBLE in your response. If the user can't see it, the gate didn't run.

### Reference Files (loaded by steps as needed)

These are NOT steps. They are reusable reference material loaded inline by specific steps:

| File | Loaded By | Contains |
|---|---|---|
| `references/voice-and-structure.md` | Step 4 | DHH voice rules, paragraph style, rhetorical moves |
| `references/banned-words.md` | Step 4 | Complete banned words/phrases list |
| `references/url-gate.md` | Step 6 | The NEVER hallucinate URLs hard gate |
| `references/illustrations.md` | Step 9 | Visual decision framework, component catalog, accessibility rules |

---

## Post-Presentation

After presenting the artifact:

**Revisions:** When the user leaves inline comments, read each comment, apply all changes in a single artifact update, and set `RequestFeedback: true` again.

**Export:** When the user approves, ask where to save. Only then write to the user's filesystem.

---

## Rules (apply to ALL steps)

1. **NEVER write to the user's files without being told to.** Always artifact first.
2. **NEVER use em dashes.** Zero tolerance. The number one AI tell.
3. **NEVER use banned words/phrases** from `references/banned-words.md`.
4. **Transform, don't transcribe.** A blog post is not a cleaned-up transcript.
5. **Link your claims.** Every factual claim needs proof. The URL gate is binary.
6. **NEVER make up a URL.** Every URL must pass `read_url_content` (AG) / `WebFetch` (CC) with 200 status.
7. **Preserve voice.** Keep the original author's personality.
8. **Read it back.** If any sentence sounds like a chatbot wrote it, rewrite it.
9. **ZERO duplicate URLs.** One link per source, on the strongest claim.
10. **NEVER overstate evidence for rhetorical effect.** Tone and facts are independent.
11. **The claim table and link audit tables are NOT optional.** If you skip them, the user should reject the output.
12. **NEVER name the source speaker.** Transcripts, podcasts, and videos are raw material. The blog post is ORIGINAL analysis. "[Speaker] said X" is a recap. "X" is a blog post. Scan 5 in Step 4 enforces this mechanically.
13. **NEVER make repeated illustrations with the same visual grammar.** If a post has multiple visuals, each must earn its own format from the argument it explains. Reusing the same card/stage/legend pattern across graphics is visual laziness unless the visuals are intentionally a matched series and the user explicitly approved that system.
14. **NEVER ship a visual you have not inspected in the browser.** Build success is not visual QA. Every approved illustration must be checked in the actual rendered page at desktop and mobile widths. If Chrome is available, use the `chrome-connector` skill rather than Computer Use.
15. **NEVER accept cramped text, overlapping elements, or lazy spacing.** Text inside boxes needs real internal padding, all callouts need clearance from boundaries, arrows need breathing room, and legends must not be required to understand the main visual.
16. **NEVER use performed punchiness.** Ban tidy AI contrast shapes like "No X. No Y. Just Z.", "Not a X. Not a Y. A Z.", and "X is not Y. It's Z." unless the sentence is a direct quote. These patterns now read machine-smoothed. Replace them with the concrete event, cost, or annoyance.
