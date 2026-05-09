# Step 8 — SEO Title & Meta

> **This step runs AFTER the link audit (Step 7) and BEFORE presenting the final artifact.**
> The draft is complete, audited, and linked. Now optimize how it appears in search.

> **Why this is a separate step:** SEO titles depend on the finished content. Keywords,
> angles, and claims shift during writing and auditing. Generating titles before the draft
> is final leads to mismatched headlines. This step runs last so it works from the real article.

---

## Before You Start

You need the finished, audited draft artifact from Step 7. Re-read it now if your context
is stale. You are extracting keywords and angles from the ACTUAL content, not from memory.

---

## Phase 1: Keyword Extraction

Scan the finished draft and identify:

1. **Primary keyword phrase** — The 2-4 word phrase a reader would type into Google to find
   this article. This is the #1 search term. There is only one.
   - Example: "GitHub merge queue bug", "AI benchmark fraud", "Anthropic pricing"

2. **Secondary keyword phrases (3-5)** — Related terms people might also search. These
   inform title variations but don't all need to appear in the title.
   - Example: "merge queue incident", "GitHub outage April 2026", "CVE-2026-3854"

3. **Core angle** — What makes this post different from every other article on the topic?
   The unique thesis or perspective.

### Output: Keyword Block

Produce this block in your response (not internally):

```
## 🔑 KEYWORD EXTRACTION
- Primary keyword: [phrase]
- Secondary keywords: [list 3-5]
- Core angle: [one sentence]
- Estimated word count: [N]
```

---

## Phase 2: Generate 10 SEO Titles

Generate exactly 10 title candidates. Each title MUST follow these hard constraints:

### Hard Constraints (every title must pass ALL of these)

| Constraint | Rule | Why |
|---|---|---|
| **Character limit** | 50-60 characters (check with a count) | Prevents SERP truncation |
| **Keyword position** | Primary keyword in first 5 words | Front-loading improves ranking + scanability |
| **Accuracy** | Title must match what the article actually delivers | Misleading titles = high bounce rate = ranking penalty |
| **No banned words** | No words from `references/banned-words.md` | Pipeline consistency |
| **No clickbait** | No "You won't believe" / "Shocking" / "This changes everything" | Technical audience will bounce |
| **No brackets** | Prefer parentheses over square brackets | Google is more likely to strip/rewrite bracketed content |

### Title Formulas (use a MIX — not all the same formula)

Each title should use a DIFFERENT formula from this list. Do NOT generate 10 variations
of the same structure. Variety gives the user real choices.

| Formula | Pattern | Best For |
|---|---|---|
| **Event + Explanation** | `[Event]: What Happened and Why It Matters` | Breaking news, incidents, postmortems |
| **Event + Impact** | `[Event]: [Number] [Things] Affected` | Data-driven incident coverage |
| **Hard Truth** | `[Keyword]: Why [Consensus] Is Wrong` | Contrarian/opinionated takes |
| **Provocation** | `[Strong Claim About Keyword]` | DHH-style editorial voice |
| **How/What** | `How [Keyword] [Broke/Changed/Revealed] [Thing]` | Explanatory deep dives |
| **Question** | `[Question About Keyword]?` | Targets "People Also Ask" |
| **Consequence** | `[Keyword] and What It Means for [Audience]` | Industry analysis |
| **Specificity** | `[Number] [Things] About [Keyword] [Modifier]` | When you have countable items |
| **Verdict** | `[Keyword]: [Definitive Take]` | Expert opinion/review |
| **Subversion** | `[Keyword] [Did X], and [Unexpected Consequence]` | Narrative hook with twist |

### Output: Ranked Title Table

Produce this table in your response. Rank by SEO strength (best first).

| Rank | Title | Chars | Formula Used | SEO Score Rationale |
|---|---|---|---|---|
| 1 | "..." | 55 | Event + Explanation | Exact match for primary keyword, matches informational intent, clean SERP display |
| 2 | "..." | 48 | Provocation | Strong CTR hook, primary keyword in first 3 words, but may trigger Google rewrite |
| ... | ... | ... | ... | ... |

**SEO Score Rationale must address ALL of these:**
- Does the primary keyword appear in the first 5 words?
- Is it within 50-60 characters?
- Does it match the most likely search intent (informational, commercial, navigational)?
- Does it accurately describe the article content?
- Would it stand out in a SERP full of competitor titles on the same topic?

---

## Phase 3: User Selection

Present the ranked table to the user and ask them to pick a number (1-10).

**Do NOT pick for the user.** This is a creative decision. Present the data, let them choose.

If the user asks for your recommendation, give it with reasoning, but still let them decide.

---

## Phase 4: Title Tag vs H1 Decision

After the user picks a title, decide whether the Title Tag (for SERP) and H1 (on-page
headline) should be the same or different.

### When to keep them the same
- The chosen title is ≤60 characters AND reads well as a page headline
- The title is clear and descriptive without needing more context

### When to make them different
- The SEO title is too keyword-dense to read naturally as a headline
- The user's voice/brand benefits from a punchier on-page headline
- The SEO title is optimized for search but sounds robotic on the page

If different, produce both:
- **Title Tag (SERP):** The SEO-optimized version (≤60 chars)
- **H1 (on-page):** The reader-facing headline (can be longer, more expressive)

Ensure they have "family resemblance" — same core topic, compatible framing.

---

## Phase 5: Meta Description

Generate a meta description that complements the chosen title.

### Hard Constraints

| Constraint | Rule |
|---|---|
| **Length** | 150-155 characters (not more) |
| **Front-load value** | Most important info in first 120 characters (mobile truncation) |
| **Include primary keyword** | At least once, naturally |
| **Complement, don't repeat** | Don't just restate the title — expand on it |
| **CTA or hook** | End with a reason to click |
| **No banned words** | Same list as the title |

### Output

```
## 📝 META DESCRIPTION
[the description, with character count]
```

---

## Phase 6: Apply to Draft

After user confirms:

1. Update the draft artifact's H1 with the chosen title (or H1 variant if different)
2. Add a frontmatter block or comment at the top with:
   - `title:` (the SEO title tag)
   - `description:` (the meta description)
3. Set `RequestFeedback: true` on the artifact

---

## Anti-Rewrite Checklist

Before finalizing, verify these reduce the chance of Google rewriting your title:

- [ ] Title tag and H1 convey the same core message
- [ ] Title is 50-60 characters (not too short, not too long)
- [ ] No keyword stuffing (primary keyword appears once)
- [ ] Title accurately describes the page content
- [ ] No square brackets (use parentheses if needed)

---

## Completion Criteria

You have completed this step when:

- [ ] Keyword extraction block produced (primary + secondary + angle)
- [ ] 10 SEO titles generated with ranked table
- [ ] All 10 titles pass hard constraints (50-60 chars, keyword in first 5 words, accurate)
- [ ] User has selected a title
- [ ] Title Tag vs H1 decision made
- [ ] Meta description generated (150-155 chars)
- [ ] Draft artifact updated with chosen title and meta description
- [ ] Anti-rewrite checklist passed
- [ ] Artifact presented with `RequestFeedback: true`

**→ Proceed to Step 9: read `steps/09-illustrations.md`**
