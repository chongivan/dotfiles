# Step 4 — Write the Draft

## Before You Write

Load these reference files NOW (you need them during writing):

1. **Read** `references/voice-and-structure.md` — DHH voice rules, paragraph style, rhetorical moves
2. **Read** `references/banned-words.md` — Complete banned words/phrases list

Use `view_file` (AG) / `Read` (CC) to load each one. Do NOT proceed until you have read both.

> **Reminder from SKILL.md:** Rules 2 (no em dashes), 3 (no banned words), 7 (preserve voice),
> 8 (if it sounds like a chatbot, rewrite it), and 10 (never overstate evidence) apply here.

---

## Structure

- **Title**: Direct, specific, no clickbait filler. Say what the post is about.
- **Opening**: Hook with the core conflict or insight. No throat-clearing. Get to the point in the first two sentences.
- **Body**: Organize into clear sections with headers. Each section should make one point.
- **Closing**: Land the argument. No "in conclusion" summaries. End with a strong final thought.

## Anti-AI Writing Rules (MANDATORY)

**Punctuation:**
- NEVER use em dashes (the long dash). Use periods, commas, or restructure the sentence
- Avoid semicolons unless quoting code or technical specs
- Use periods to separate thoughts. Short sentences are fine.

**Sentence structure:**
- Vary sentence length on purpose. Follow a long sentence with a short one. Then maybe another short one. Then a medium one.
- No tricolon patterns (grouping ideas in threes like "clear, concise, and actionable")
- Avoid uniform paragraph lengths. Mix 1-sentence paragraphs with 3-4 sentence ones
- Use fragments when they hit harder than full sentences. Like this.
- Ban polished AI cadence, especially neat contrast formulas like "X is not Y. It's Z."
- Ban performed punchiness: "No X. No Y. Just Z.", "Not a X. Not a Y. A Z.", and cinematic strawmen that exist only so the writer can knock them down.
- If a sentence sounds like a pull quote generated for LinkedIn, rewrite it from the concrete annoyance instead.
- Do not end sections with generic lesson sentences. Land a judgment, a consequence, or a concrete image.

## Content Integrity

- Don't invent quotes or statistics
- If you can't verify something, flag it with [NEEDS SOURCE]
- Preserve the original author's voice and opinions; don't sanitize or neutralize them

## Approved Angles from Step 3 (Landscape Scan)

If Step 3 produced an **Approved Angles List**, you MUST weave every approved item into
the draft. These angles SUPPLEMENT the thesis from Step 2. They do not replace it.

- **🔴 Counterarguments:** Address them directly. Don't hide them in a footnote. Acknowledge
  the objection, then refute, contextualize, or concede as appropriate.
- **🟢 Supporting Evidence:** Use as additional proof for existing sections.
- **🟡 New Angles:** May warrant new sections or subsections in the draft.
- **🔵 Key Developments:** Weave as factual updates. Flag with `[→LINK: NEW]` since
  they weren't in Step 2's Source Map.

## Sourcing During Writing (Single Responsibility: WRITE and FLAG)

> **Your job in this step is to WRITE and FLAG. NOT to verify.**
> Verification is Steps 5 and 6. If you start searching for sources here, you are
> duplicating work and breaking the pipeline's separation of concerns.

Use the **Source Map from Step 2** as your confidence guide:

- **Claims marked ✅ in the Source Map:** Write them with confidence. They're pre-verified.
- **Claims marked ⚠️ NEEDS SOURCE:** Write them cautiously with hedged language, and add `[→LINK]` marker.
- **Claims marked ❌ DROP:** Do NOT include them in the draft. They were killed in Step 2.
- **NEW claims that emerge during writing** (not in the Source Map): This happens. You restructure
  a point and introduce a new factual statement that wasn't in the source material. When this
  happens: **flag it with `[→LINK: NEW]`** so Step 5 knows to audit it. Do NOT stop writing to
  search for it. Do NOT verify it inline. Just flag and keep writing.

### What the markers mean

- `[→LINK]` = "This claim needs a URL in Step 6. The claim itself was pre-verified in Step 2."
- `[→LINK: NEW]` = "This claim was NOT in the Source Map. Step 5 must audit it, Step 6 must source it."
- `[NEEDS SOURCE]` = "I'm not sure this is even true. Step 5 should scrutinize this hard."

### Why no links or searches yet

The next step (Step 5) is the Claim Audit. Claims you delete or fix there don't need links.
Step 6 is the exhaustive URL search. Duplicating that work here wastes time and creates
a false sense of verification (one lazy search ≠ verified).

## Output

Write the full draft to a conversation artifact:
- Filename MUST follow pattern `blog_[topic_slug].md` where topic_slug is 2-4 words, lowercase, underscored. Example: `blog_anthropic_hypocrisy.md`, `blog_goodhart_ai.md`. Generic names like `blog_draft.md` are banned.
- Set `RequestFeedback: false` (not ready for user review yet — audits come first)
- Include `[→LINK]` and `[→LINK: NEW]` markers on claims needing sources

---

## Post-Writing Compliance Scan (MANDATORY — separate pass)

> **This scan is a SEPARATE PASS from writing.** You have just spent significant effort
> drafting. Your writing brain has confirmation bias — it thinks what it wrote is correct.
> This scan is the editor pass. Treat it as a different job.

### Scan 1: Em Dash Hunt

Search the draft for `—` (U+2014 em dash) and `–` (U+2013 en dash).

Report:
```
Em dash scan: [X] found / 0 found ✅
```
If any found, fix them NOW before proceeding.

### Scan 2: Banned Word Sweep

Search the draft for EVERY item in `references/banned-words.md`. This means literally
checking each word and phrase from the list against the draft text.

Produce this table (ALL items, not just hits):

| # | Banned item | Found? | Location (if found) | Fixed? |
|---|---|---|---|---|
| 1 | delve | No | — | — |
| 2 | tapestry | No | — | — |
| 3 | multifaceted | No | — | — |
| 4 | nuanced | Yes | ¶3 "a nuanced take" | ✅ rewritten |
| ... | ... | ... | ... | ... |

**Rules:**
- List EVERY banned item from the reference file. Not just the ones you found.
- If you report 0 hits without producing the full table, you skipped the scan. This is the
  exact confirmation bias failure this gate prevents.
- "I checked mentally" is not a scan. The table is the proof.

### Scan 3: Tricolon Pattern Check

Search the draft for comma-separated lists of three adjectives, three verbs, or three
noun phrases (e.g., "clear, concise, and actionable"). Report each hit and fix.

```
Tricolon scan: [X] found / 0 found ✅
```

### Scan 4: Paragraph Length Variance

Count the sentences in each paragraph. If 3+ consecutive paragraphs have the same
sentence count (e.g., three paragraphs in a row with 2 sentences each), flag and vary them.

```
Paragraph variance: [✅ varied / ⚠️ N consecutive same-length paragraphs found — fixed]
```

### Scan 5: Source Speaker Attribution (transcript-sourced posts only)

> Skip this scan ONLY if the source material was notes, a draft, or a topic brief.
> If the source was a video transcript, podcast transcript, or interview, this scan is MANDATORY.

Search the draft for the name of the original speaker(s) from the source transcript.
Also search for these attribution patterns:
- "[Name] said", "[Name] pointed out", "[Name] raised", "[Name] noted"
- "[Name] put it well", "[Name] made a point", "[Name] landed on"
- "In his/her video", "In his/her reaction", "In the video"
- "As [Name] argued", "According to [Name]"

Report:
```
Source speaker scan: [X] references found / 0 found ✅
Speaker name(s) checked: [list names]
```

If ANY found: **this is a Rule 4 violation (transform, don't transcribe).** The transcript
is raw material, not the subject. Rewrite every flagged sentence to present the argument
directly without attribution. "X said Y happened" becomes "Y happened."

### Scan 6: AI Cadence Kill Pass

Search the draft for polished AI sentence architecture. This scan is not optional.
Do not merely search for banned words. Look for the shapes that make text sound
machine-smoothed.

Flag and fix:
- "X is not Y. It's Z."
- "Not X, but Y."
- "No X. No Y. Just Z."
- "Not a X. Not a Y. A Z."
- Vivid but generic strawmen like "movie hacker", "mainframe nonsense", "sci-fi", or "Hollywood version" unless the post is literally about those things
- "The real story is..."
- "The mature answer is..."
- "The key is..."
- "This is where..."
- "At the end of the day..."
- "The future of..."
- Any sentence that sounds like a LinkedIn pull quote
- Any paragraph that explains both sides politely before taking a position

Produce this table:

| # | AI-cadence pattern | Found text | Fix applied |
|---|---|---|---|
| 1 | X is not Y. It's Z. | "Markdown's superpower is not beauty. It's source readability." | "Markdown works because you can open the file and know what it says." |

If none are found, produce:
```
AI cadence scan: 0 found ✅
Hostile read: [one paragraph explaining why the draft does not sound machine-smoothed, with one sentence specifically checking for performed punchiness and negative-contrast patterns]
```

If you cannot write the hostile read without sounding defensive, the scan failed.

---

## Completion Criteria

You have completed this step when:
- [ ] Full draft artifact is written
- [ ] Voice rules from `references/voice-and-structure.md` were applied during writing
- [ ] Post-writing em dash scan completed (result reported)
- [ ] Post-writing banned word sweep completed (FULL TABLE produced)
- [ ] Post-writing tricolon scan completed (result reported)
- [ ] Post-writing paragraph variance check completed (result reported)
- [ ] AI cadence kill pass completed (table or hostile-read result reported)
- [ ] `[→LINK]` and `[→LINK: NEW]` markers are placed on claims needing sources
- [ ] All scan fixes applied to draft artifact

**→ Proceed to Step 5: read `steps/05-claim-audit.md`**
