# Step 3 — Landscape Scan

> **Rules in play (from SKILL.md):**
> - R4: Transform, don't transcribe. A blog post is not a cleaned-up transcript.
> - R12: NEVER name the source speaker. Community voices are raw material too.
> - R5: Link your claims. Every factual claim needs proof.

> **This step is about DISCOVERY, not VERIFICATION.**
> You are looking for angles, opinions, and perspectives that exist OUTSIDE the source
> material. Step 5 (Claim Audit) and Step 6 (Source and Link) handle verification later.
> Here, you need to find what's out there, think deeply about what would make the
> piece stronger, and recommend the angles to use.

## ⛔ THIS STEP IS MANDATORY — NO EXCEPTIONS

> **You may NOT skip this step. You may NOT proceed to Step 4 without it.**
> Even personal essays and opinion pieces benefit from knowing what the landscape
> looks like. A post that ignores the broader conversation is a post that gets
> torn apart in the comments.
>
> If the topic genuinely has zero external coverage (e.g., a deeply personal
> anecdote with no public dimension), the scan will simply return few results.
> That's fine. The scan still runs. You report what you found (even if it's
> "2 tangentially related threads"). You still recommend what to use.
>
> **"I didn't find much" is a valid scan result. "I didn't look" is not.**

---

## Phase 1: Search Strategy (5-10 queries, no more)

Using the **thesis and topic from Step 2**, run 5-10 web searches to find community
reactions, expert opinions, counterarguments, and industry analysis.

### Mandatory search angles

Run AT LEAST one search for each of these angles:

1. **Community reaction** — `site:news.ycombinator.com [topic] [year]` or `site:reddit.com [topic] [year]`
2. **Expert/industry analysis** — `[topic] analysis opinion [year]`
3. **Counterarguments** — `[topic] criticism OR "disagree" OR "wrong" OR "overblown" [year]`
4. **Official response** — `[topic] official response OR statement OR announcement [year]`
5. **Broader context** — `[topic] trend OR pattern OR "bigger picture" [year]`

Additional searches (up to 10 total) are allowed if the first 5 surface interesting threads.

### Scope control

> **You have a maximum of 10 searches. When they're done, you synthesize. No more searching.**
> The point is broad discovery, not exhaustive coverage. If you haven't found useful angles
> in 10 searches, more searches won't help. Move on.

---

## Phase 2: Group Findings (MANDATORY OUTPUT)

Categorize everything you found into exactly 4 groups:

### 🔴 Counterarguments
Opinions or evidence that **challenge or complicate** the draft's thesis. These are the
most valuable finds because they make the post stronger, not weaker. A post that
anticipates objections is more credible than one that ignores them.

### 🟢 Supporting Evidence
Facts, data, or opinions from OTHER sources that **strengthen claims already in the draft**.
Not just "someone else said the same thing" but concrete new evidence: numbers, timelines,
official statements that the source material didn't mention.

### 🟡 New Angles
Perspectives the source material **didn't cover at all**. These could become new sections
in the draft or add depth to existing sections. Examples: a related incident, a historical
parallel, a regulatory angle.

### 🔵 Key Developments
Concrete actions or events that happened AFTER or OUTSIDE the source material. Examples:
a company response, someone leaving a platform, a policy change, a related outage.

---

## Phase 3: Present the Results (MANDATORY OUTPUT)

Present ALL findings as a numbered list, grouped by category. Each item gets:
- A number (sequential across all categories)
- The category emoji
- A 1-2 sentence summary of the finding
- The source (where you found it)

Example format:

```
## 🔍 LANDSCAPE SCAN RESULTS

### 🔴 Counterarguments
1. 🔴 [Summary of counterargument] — Source: [HN thread / blog post / etc.]
2. 🔴 [Summary of counterargument] — Source: [Reddit / etc.]

### 🟢 Supporting Evidence
3. 🟢 [Summary of supporting fact] — Source: [official blog / report]
4. 🟢 [Summary of supporting fact] — Source: [news outlet]

### 🟡 New Angles
5. 🟡 [Summary of new angle] — Source: [analysis piece]
6. 🟡 [Summary of new angle] — Source: [community discussion]

### 🔵 Key Developments
7. 🔵 [Summary of event/action] — Source: [official announcement]
8. 🔵 [Summary of event/action] — Source: [news report]

Total findings: [N]
Search queries used: [N] of 10 max
```

### Rules for the results

- **Minimum 3 findings, maximum 15.** If you found fewer than 3 useful items, say so
  and explain why. If you found more than 15, cut the weakest ones.
- **Each finding must be independently verifiable.** "People are upset" is not a finding.
  "Mitchell Hashimoto announced Ghostty is leaving GitHub, citing chronic reliability issues"
  is a finding.
- **Do NOT editorialize inside the grouped findings.** Present what you found cleanly
  first, then give your judgment in the recommendation section.
- **Do NOT pre-weave anything into the draft.** This step produces results and a
  recommendation. The next step (Write Draft) weaves the approved items in.

---

## Phase 4: Recommendation (MANDATORY OUTPUT)

After presenting the Landscape Scan Results, do NOT ask the user to pick numbered
items. Instead, think deeply and produce a recommendation:

- Choose the findings that will make the draft strongest.
- Explain why each recommended item earns a place.
- Explain which tempting findings you would skip and why.
- Distill the recommended editorial shape in 1-2 sentences.

Use this format:

```
## 🧭 MY RECOMMENDATION

Use: [numbers]

Why:
- [#] [reason this strengthens the draft]
- [#] [reason this strengthens the draft]

Skip:
- [#] [reason to leave it out]

Editorial shape: [1-2 sentences describing the resulting post]
```

Then ask:

> **Want me to proceed with this recommendation, or change the mix?**

**You MUST wait for the user to respond.** Do NOT proceed to Step 4 until the user
approves the recommendation or gives changes.

If the user is silent for one message, ask once. If still silent, proceed with your
recommendation, since the recommendation is the editorial default.

---

## Output: Approved Angles List

After the user approves or changes the recommendation, produce this summary that
Step 4 (Write Draft) will use:

```
## ✅ APPROVED ANGLES (for Step 4)
| # | Category | Summary | Source hint |
|---|---|---|---|
| 1 | 🔴 Counter | [brief] | [where to search in Step 6] |
| 3 | 🟡 Angle | [brief] | [where to search in Step 6] |
| 7 | 🔵 Development | [brief] | [where to search in Step 6] |

User instruction: [approval of recommendation or any specific guidance the user gave, e.g., "use 7 but don't make it the focus"]
```

> **Step 4 (Write Draft) MUST incorporate every item in this list.** If it is approved
> through the recommendation or user changes, it goes in the draft. The approved angles
> SUPPLEMENT the thesis from Step 2. They do not replace it.

---

## Completion Criteria

You have completed this step when:
- [ ] 5-10 web searches were executed
- [ ] Findings are grouped into the 4 categories (🔴🟢🟡🔵)
- [ ] Numbered Landscape Scan Results are presented to the user
- [ ] Recommendation is produced with use/skip reasoning and editorial shape
- [ ] User has approved or changed the recommendation (or default applied after silence)
- [ ] Approved Angles List is produced with all selected items
- [ ] No findings were pre-woven into the draft (results and recommendation only, no draft changes)

**→ Proceed to Step 4: read `steps/04-write-draft.md`**
