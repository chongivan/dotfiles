# Step 7 — Link Audit Gate

> **Rules in play (from SKILL.md):**
> - R6: NEVER make up a URL. Every URL must pass `read_url_content` with 200 status.
> - R9: ZERO duplicate URLs. One link per source, on the strongest claim.
> - R11: The claim table and link audit tables are NOT optional. If you skip them, the user should reject the output.

> **This gate is MANDATORY. You may NOT skip it. You may NOT present the artifact without it.**

## ⛔ LINKLESS SECTION GATE — READ THIS BEFORE ANYTHING ELSE

> **If ANY section has 3+ factual claims and ZERO links, you have FAILED.**
> Go back to Step 6 and run the full search protocol for that section.
> Do NOT rationalize. Do NOT say "it's covered by a link in another section."
> Each section must stand on its own. No receipts = no credibility.
> **This is checked AGAIN in Phase 1 below. You will be caught.**

This gate runs AFTER sourcing (Step 6) and BEFORE presenting the artifact.
It answers two questions:
1. Does every sentence that NEEDS a link have one? Does every link that exists earn its place?
2. Is every anchor text clear, descriptive, and accessible?

---

## Phase 0: Sentence Inventory (MANDATORY FIRST STEP)

Before building the link necessity table, you must create a numbered inventory of every
factual sentence in the draft. This prevents the documented failure where only existing
links were audited and sentences needing links were silently skipped.

### How to build the inventory

1. Re-read the draft line by line
2. Number every sentence that makes a factual statement, references an event, cites a
   statistic, quotes someone, or names a source
3. Do NOT number pure opinion sentences, rhetorical questions, or transitional phrases
4. Record the count: **"Sentence inventory: N factual sentences identified"**

This count becomes the ROW-COUNT VALIDATION for Phase 1. The link necessity table
MUST have at least N rows (one per inventoried sentence, plus any already-linked sentences).
If your table has fewer rows than your inventory, you skipped sentences. Go back.

---

## Phase 1: Link Necessity Table (MANDATORY OUTPUT)

For every sentence in the inventory AND every sentence that already HAS a link, fill in
this table:

| # | Sentence (abbreviated) | Has link? | Category | Needs link? | Reasoning | Verdict |
|---|---|---|---|---|---|---|
| 1 | "UC Berkeley researchers built an agent..." | Yes → Berkeley blog | Primary source | Yes | Anchors the entire section | ✅ KEEP |
| 2 | "82 of those tasks download uv via curl" | No | Detail from linked source | No | Already covered by Berkeley link above | SKIP |
| 3 | "Apple makes iPhones" | No | Common knowledge | No | Audience knows this | SKIP |
| 4 | "OpenAI dropped SWE-bench Verified" | No | Specific event | Yes | Reader needs proof of this claim | ❌ ADD |
| 5 | "$200/month" | No | Known pricing | No | Target audience knows this | SKIP |

### Category definitions

- **Primary source** — the original thing being discussed (paper, repo, tweet, announcement)
- **Evidence** — proves a specific factual claim (stat, event, quote)
- **Deep dive** — lets reader explore a subtopic (optional, use judgment)
- **Common knowledge** — audience already knows, no link needed
- **Opinion/analysis** — your argument, no citation needed
- **Detail from linked source** — already covered by another link in the same section

### The decision rule

> "If the reader CANNOT verify this claim without the link, AND they WOULD WANT TO,
> it needs a link. If they can Google it in 5 seconds or already know it, it doesn't."

### Row-Count Validation

**After building the table, count the rows.** The count must be >= the sentence inventory
count from Phase 0. If it's less, you missed sentences. Go back to the inventory and find
the gaps.

### After building the table

- Every ✅ KEEP → proceed to Phase 2 (anchor text check)
- Every ❌ ADD → you need to find a URL. **Apply the FULL search protocol from Step 5,
  inlined below.** Do NOT shortcut this because you're in Step 7.

#### ❌ ADD: Inline Search Protocol (from Step 6)

For each ADD item, you MUST:

1. **Run minimum 5 varied search queries** using these strategies:
   - Exact phrase from the claim
   - Site-specific search (site:arxiv.org, site:github.com, etc.)
   - Author + topic search
   - Date-bounded search (if the claim is time-specific)
   - Terminology variant search (different words for same concept)

2. **Verify the URL** using the URL Gate (`references/url-gate.md`):
   - Fetch with `read_url_content` — must return real content, not a JS shell
   - Content must directly support the specific claim

3. **If 5 queries fail, escalate to 10** adding:
   - Archive.org searches
   - Social aggregator searches (HN, Reddit)
   - Academic database searches

4. **If 3+ URLs returned 403 (bot-blocked), ESCALATE TO USER:**
   - Present candidate URLs as clickable links for the user to verify in their browser
   - If no candidate URLs exist, provide pre-filled Google search links:
     `https://www.google.com/search?q=YOUR+SEARCH+TERMS`
   - Batch all unresolved claims into ONE escalation message
   - See Step 6, section 2a for the exact format

5. **If all 10 queries fail AND user escalation fails:** Insert a Rich Placeholder documenting:
   - All search queries attempted
   - Why each failed
   - Whether user was asked (and their response)
   - The claim remains in the draft, unsourced, with a visible `[UNVERIFIED]` marker

> **Why this is inlined:** By the time you reach Step 7, Step 6's instructions are
> buried in your context history. You WILL default to one lazy search unless the
> protocol is right here in front of you. This is not duplication — it's enforcement.

#### Linkless Section Gate (ENFORCED — see top of file)

This is NOT a suggestion. Re-read the gate at the top of this file.
If a section has 3+ factual claims and zero links, you MUST add at least one link for the
strongest claim in that section. If you cannot find a verified URL after the full search
protocol, add a Rich Placeholder. A linkless section of factual claims is a section
without receipts.

**Do NOT say "this section's claims are covered by a link in another section."**
That is the exact rationalization this gate exists to prevent.

---

## Phase 2: Anchor Text Table (MANDATORY OUTPUT)

For every link in the draft (existing + newly added), evaluate the anchor text:

| # | Current anchor text | Screen reader test | "What will I find?" test | Claim-as-anchor? | Better alternative | Verdict |
|---|---|---|---|---|---|---|
| 1 | "built an automated agent" | ⚠️ vague — "built" what? | ⚠️ could be anything | No | "systematically exploited eight major benchmarks" | FIX |
| 2 | "approximately 6 million suspected fake stars" | ✅ clear standalone | ✅ the key finding | ✅ yes | — | KEEP |
| 3 | "METR found" | ❌ "found" what? | ❌ vague | No | "reward-hacked in 30%+ of evaluation runs" | FIX |
| 4 | "click here" | ❌ meaningless | ❌ no info | No | (rewrite sentence entirely) | FIX |

### The three tests (every anchor must pass all three)

**Test 1: Screen Reader Test**
If someone navigates the post by jumping link-to-link (as screen readers do), would
each anchor make sense IN ISOLATION? If the anchor is "here", "link", "source", "found",
or any word that means nothing without the surrounding sentence, it FAILS.
- ❌ FAIL: "click here", "source", "link", "this", "here", "found"
- ✅ PASS: "Berkeley's benchmark audit", "Anthropic's terms of service", "METR's reward-hacking findings"

**Test 2: "What Will I Find?" Test**
Does the anchor tell the reader WHAT they'll see when they click? Not the topic.
Not the domain. The actual content on the other side.
- ❌ FAIL: "METR" (who? which page?), "the paper" (which one?)
- ✅ PASS: "METR's reward-hacking findings", "the fake stars study on arXiv"

**Test 3: Claim-as-Anchor (preferred for evidence links)**
For evidence links in an opinionated blog, the most powerful pattern is making
the claim itself the anchor. The link IS the receipts:
- ✅ `[achieved near-perfect scores on all of them](url)` — bold claim, click for proof
- ✅ `[24.4% of its runs simply ran git log](url)` — the number IS the evidence
- ✅ `[59.4% of audited problems had flawed tests](url)` — damning stat, click to verify

Not every link needs this pattern (primary source links, deep-dive links are fine with
descriptive anchors). But for EVIDENCE links — where a claim needs proof — prefer
claim-as-anchor.

### After building the table

- Every FIX → update the anchor text in the draft artifact
- Every KEEP → no changes needed
- Final read-through to make sure the links flow naturally in prose

---

## Presenting the Link Audit

Show the link audit summary in your response message alongside the claim audit summary.
Format: "**Link Audit: X links checked, Y anchor texts fixed, Z links added.**"
followed by the anchor text table.

## Phase 3: Adversarial Self-Check (MANDATORY — do this BEFORE presenting)

Answer ALL of these in your response message. Not internally. IN THE RESPONSE.

1. **Total link count:** How many verified links are in this post?
2. **Word count estimate:** Is this post over 1500 words? If yes, do you have ≥3 links?
3. **Zero-link sections:** List every section with zero links. For each:
   - How many factual claims does it have?
   - If 3+: **you failed. Go back to Step 6 for this section. Do not present.**
   - If <3: Explain why no link is needed (opinion, common knowledge, etc.)
4. **Honest gut check:** If you showed this post to the user right now, would they
   say "where are the links?" If the answer is yes, you are not done.

> **If you cannot pass all 4 checks, DO NOT present the artifact.**
> Go back to Step 6 and search harder for the failing sections.

---

## Now Present the Artifact

After completing this step:
1. Update the draft artifact with all link audit fixes
2. Set `RequestFeedback: true` on the artifact
3. Present both audit summaries in your response message:
   - **Claim Audit** (from Step 5)
   - **Link Audit** (from this step)
4. Tell the user: "Blog post is ready for review. Leave inline comments on anything you want changed."
5. Do NOT summarize the blog post back to the user. They can read it themselves.

## Hard Rules

- A vague anchor is worse than no link. "Click here" or "source" is banned.
- Every anchor must pass all three tests.
- The link necessity table and anchor text table are NOT optional. If you skip them, the gate was skipped.
- Do NOT over-link. Common knowledge, audience-known pricing, and your own opinions do NOT need links.
- One link per source, on the strongest claim.
- The sentence inventory count MUST match the table row count. If it doesn't, you skipped sentences.

## Completion Criteria

You have completed this step when:
- [ ] Sentence inventory is produced with count
- [ ] Link necessity table is produced with row count >= inventory count
- [ ] All ❌ ADD items have verified URLs inserted (or rich placeholders)
- [ ] Anchor text table is produced for every link
- [ ] All FIX items are applied to the draft artifact
- [ ] Artifact is presented with `RequestFeedback: true`
- [ ] Both audit summaries are shown in response message

**→ Proceed to Step 8: read `steps/08-seo-title.md`**
