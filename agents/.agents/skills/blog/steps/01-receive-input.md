# Step 1 — Receive Input

> **Rules in play (from SKILL.md):**
> - R1: NEVER write to the user's files without being told to. Always artifact first.
> - R4: Transform, don't transcribe. A blog post is not a cleaned-up transcript.

Accept the user's raw content. This could be:

- A YouTube transcript (pasted or via `/youtube-transcript`)
- Voice-to-text dump
- Bullet points or rough notes
- An existing draft that needs rewriting
- A topic description with key points

If the input is unclear or missing, ask:

> **What content should I turn into a blog post?** Paste a transcript, notes, bullet points, or describe what you want to write about.

## Input Quality Gate

After receiving input, classify it:

| Tier | Description | Example | Action |
|---|---|---|---|
| **Rich** | Transcript, long-form notes, existing draft with claims | 2000-word YouTube transcript | Proceed normally |
| **Moderate** | Bullet points, rough notes, short draft | 10 bullet points with key arguments | Proceed, but flag any claims that lack source material |
| **Thin** | Topic only, no source material | "write about AI benchmarks" | **⚠️ STOP and warn** (see below) |

### If input is Thin:

> **⚠️ Hallucination risk: high.** You gave me a topic but no source material (no transcript, notes, articles, or links). Writing from topic alone means I'll pull from training data, which is the #1 cause of fabricated claims.
>
> **Can you provide any of these?**
> - Articles or links you want me to reference
> - Your own notes or bullet points on the topic
> - A YouTube video or podcast to transcribe
>
> I can still proceed, but every factual claim will need extra verification in Steps 4-5, and the result will be more "opinion piece" than "evidence-backed argument."

If the user confirms they want to proceed with thin input:
- [ ] Mark the post as `THIN_INPUT` in Step 2's Source Map
- [ ] Every claim in the draft MUST get a `[NEEDS SOURCE]` marker in Step 4
- [ ] Step 5's claim audit MUST flag every unsourced claim for verification

## Completion Criteria

You have completed this step when:
- [ ] You have raw content to work with (transcript, notes, topic, or draft)
- [ ] You understand the format of the input (transcript vs notes vs topic)
- [ ] You have classified the input quality (Rich / Moderate / Thin)
- [ ] If Thin: you have warned the user and they confirmed to proceed

**→ Proceed to Step 2: read `steps/02-extract-core.md`**
