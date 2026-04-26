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

---

## Execution Sequence

Execute these steps IN ORDER. For each step:
1. Read the step file using `view_file` (AG) / `Read` (CC)
2. Execute ALL instructions in that file completely
3. Confirm completion before moving to the next step

| Step | File | What It Does |
|---|---|---|
| 1 | `steps/01-receive-input.md` | Gather raw content from the user |
| 2 | `steps/02-extract-core.md` | Identify thesis, audience, tone, structure |
| 3 | `steps/03-write-draft.md` | Write the full draft (loads references as needed) |
| 4 | `steps/04-claim-audit.md` | Claim extraction table + pattern scans |
| 5 | `steps/05-source-and-link.md` | URL verification gate + link insertion |
| 6 | `steps/06-link-audit.md` | Link necessity table + anchor text audit |

After Step 6, present the artifact with both audit summaries.

### Reference Files (loaded by steps as needed)

These are NOT steps. They are reusable reference material loaded inline during Step 3:

| File | Contains |
|---|---|
| `references/voice-and-structure.md` | DHH voice rules, paragraph style, rhetorical moves |
| `references/banned-words.md` | Complete banned words/phrases list |
| `references/url-gate.md` | The NEVER hallucinate URLs hard gate |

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
