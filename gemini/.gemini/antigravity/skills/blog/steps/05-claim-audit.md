# Step 5 — Claim Audit Gate

> **Rules in play (from SKILL.md):**
> - R10: NEVER overstate evidence for rhetorical effect. Tone and facts are independent.
> - R11: The claim table and link audit tables are NOT optional. If you skip them, the user should reject the output.
> - R2: NEVER use em dashes. Zero tolerance. The number one AI tell.

> **This gate is MANDATORY. You may NOT skip it. You may NOT present the artifact without it.**

## ⛔ PHASE 2 SKIP PREVENTION — READ THIS FIRST

> **Phase 2 (Pattern Scans) is the MOST COMMONLY SKIPPED part of this step.**
> You will feel "done" after Phase 1's claim table. You are NOT done.
> Phase 2 has 4 mandatory scans. Each scan MUST produce a visible result in your response.
> If your response contains the claim table but NOT all 4 scan results, you skipped Phase 2.
> **The user should reject any output missing Phase 2 scan results.**

This gate exists because of a specific, documented failure: the workflow once produced
"Every single one of them is fake" when the source never said that and the evidence
didn't support it. Tone made the claim sound right. It was wrong.

**TONE IS TONE. FACTS ARE FACTS. They are separate concerns.**
You can be punchy, combative, and opinionated. You CANNOT overstate what the evidence
shows. DHH style means confident delivery of TRUE claims, not confident delivery of
INVENTED claims.

## Why This Is Structured (Not a Mental Checklist)

The original version of this gate was a list of things to "check." It didn't work
because the same brain that wrote the overstatement was asked to catch it in the same
breath. Confirmation bias won every time.

This version forces **structured decomposition**: you must extract every claim into a
visible table and re-evaluate each one independently. You cannot hand-wave. You cannot
skim. You must produce the table or you have not completed this step.

---

## Phase 1: Claim Extraction Table (MANDATORY OUTPUT)

Re-read the draft artifact line by line. For every sentence that states something as fact
(not opinion, not rhetorical question), extract it as a numbered claim.

**Pay special attention to `[→LINK: NEW]` markers** — these are claims that emerged during
writing and were NOT pre-verified in Step 2's Source Map. They require extra scrutiny.

For each claim, fill in ALL columns below. No empty cells.

| # | Claim (exact text from draft) | Source | Evidence strength | Claim strength | Match? | Verdict |
|---|---|---|---|---|---|---|
| 1 | "82 of those tasks download uv via curl" | Berkeley paper, line X | Specific: "82 tasks" | Specific: "82 tasks" | ✅ exact | KEEP |
| 2 | "Every single one of them is fake" | None — invented | N/A | Universal absolute | ❌ fabricated | **DELETE** |
| 3 | "30%+ of evaluation runs" | METR blog | "30%+" | "30%+" | ✅ exact | KEEP |
| 4 | "threshold around 2,850 stars" | Not in any source | N/A | Specific number | ❌ invented | **DELETE** |

### Column definitions

- **Source**: Where in the source material does this come from? Cite the specific document and location. If you can't point to it, write "None — invented."
- **Evidence strength**: What does the source ACTUALLY say? Quote or paraphrase the source's exact claim. Use the source's own quantifiers.
- **Claim strength**: What does YOUR draft say? Copy the exact phrasing from your draft.
- **Match?**: Does the claim strength match or stay within the evidence strength?
  - ✅ exact = perfect match
  - ✅ weaker = your claim is weaker than the evidence (fine)
  - ⚠️ stronger = your claim is stronger than the evidence (FIX REQUIRED)
  - ❌ fabricated = no source at all (DELETE or rewrite as opinion)
- **Verdict**: KEEP, FIX (with specific fix), or DELETE

### After building the table

- Every row marked FIX or DELETE → apply the fix to the draft artifact

### The Zero-Finding Gate (MANDATORY if all verdicts are KEEP)

A blog post with 15+ factual claims and 0 issues is **statistically suspect**. In quality
auditing, this pattern is called "pencil whipping" — the auditor checked boxes without
actually scrutinizing. You MUST complete this gate if your table has 0 FIX/DELETE rows:

1. **Hostile Reader Challenge:** Go back through the table row by row. For EACH claim,
   answer: *"How would a motivated critic challenge this?"*
   - Add a column to the table: `Hostile Reader Challenge`
   - Fill it for EVERY row, even ones you're confident about
   - Example: `"82 of 89 tasks" → Critic: "Is this the final count or a preliminary run?"`

2. **Justification:** After completing the challenge column, write a 2-3 sentence
   justification for the zero finding. Example:
   > "All 18 claims trace directly to specific, quantified statements in the source
   > material. No universal quantifiers were used. The hostile reader challenges
   > confirmed the claims stay within evidence bounds."

3. **If you cannot write a credible justification, you missed something.** Go back.
   The justification is not a formality — it's your proof that the audit was real.

---

## Phase 2: Pattern Scans

After the claim table, run these four mechanical scans on the draft:

### QUANTIFIER SCAN (MANDATORY — produce results in response)

Search the draft for: "every", "all", "none", "always", "never", "no one", "everyone",
"not a single", "zero", "100%", "impossible"

For each hit, check: does the evidence LITERALLY support the universal?
- If YES (e.g., "100% on all 89 tasks" from a specific paper) → keep
- If NO → weaken to match ("most", "many", "often", "repeatedly")

**You MUST report results in this exact format:**
```
QUANTIFIER SCAN: [N] universal quantifiers found
- "[word]" in ¶[X]: [KEEP/FIX] — [reason]
- "[word]" in ¶[X]: [KEEP/FIX] — [reason]
```
If 0 found, report: `QUANTIFIER SCAN: 0 universal quantifiers found ✅`

### INVENTED QUOTES SCAN (MANDATORY — produce results in response)

Search the draft for any text in quotation marks or dramatic standalone declarations.
For each one: did the source actually say this, or did you write it?
- If you wrote it → it's editorial voice. Make sure it reads as YOUR opinion, not sourced fact.
- If it echoes the source in different words → do NOT present it as a quote.

**You MUST report results in this exact format:**
```
INVENTED QUOTES SCAN: [N] quoted items found
- "[quote]" — Source: [actual source or "editorial voice"]
- "[quote]" — Source: [actual source or "editorial voice"]
```

### OPINION vs. FACT SCAN (MANDATORY — produce results in response)

Search the draft for strong declarative statements that could be read as factual claims.
For each one: is this YOUR opinion/analysis, or is it presented as if it's an evidence-backed fact?
- If it's your opinion → fine, but the reader should be able to tell it's opinion from context
- If it's presented as fact → it needs a source. If no source, it needs the claim table treatment.

**You MUST report results in this exact format:**
```
OPINION vs FACT SCAN: [N] borderline statements found
- "[statement]" — [OPINION (ok) / FACT (needs source)]
```
If 0 borderline found, report: `OPINION vs FACT SCAN: 0 borderline statements found ✅`

### EM DASH SCAN (MANDATORY — produce results in response)

Search the draft for `—` (U+2014) and `–` (U+2013). These are the #1 AI writing tell.
- If found: **HARD FAIL.** Fix immediately. Replace with periods, commas, or restructure.

**You MUST report results in this exact format:**
```
EM DASH SCAN: [N] found
```
If 0 found: `EM DASH SCAN: 0 found ✅`

## Phase 2 Completion Proof (MANDATORY — produce in response)

> **This table is your receipt that you actually ran Phase 2.**
> If this table is missing from your response, Phase 2 was skipped.

```
## Phase 2 Scan Summary
| Scan | Items Found | Fixed | Report Line |
|---|---|---|---|
| Quantifier | [N] | [N] | QUANTIFIER SCAN: ... |
| Invented Quotes | [N] | [N] | INVENTED QUOTES SCAN: ... |
| Opinion vs Fact | [N] | [N] | OPINION vs FACT SCAN: ... |
| Em Dash | [N] | [N] | EM DASH SCAN: ... |
```

**If ANY row has a blank "Report Line", you skipped that scan. Go back.**

---

## Phase 3: Apply Fixes

Take every FIX and DELETE from Phases 1 and 2. Apply them all to the draft artifact.
Re-read the draft one more time after fixes.

---

## Presenting the Claim Audit

Show the claim table, ALL 4 scan reports, AND the Phase 2 Completion Proof table in your
response message (NOT in the artifact).
Format: "**Claim Audit: X claims checked, Y fixed, Z deleted. Phase 2: 4/4 scans complete.**"
followed by the table and scan results.

## Hard Rules

- A punchy false claim is worse than a boring true claim. Always.
- If you catch yourself upgrading "some" to "all" for rhetorical punch, STOP. That is fabrication.
- "State opinions as facts" means YOUR OPINIONS. It does NOT mean "state invented claims as facts."
- The claim table is NOT optional. If you present a blog artifact without showing the claim table, you skipped the gate. The user should reject the output.
- **The 4 Phase 2 scans are NOT optional.** If you present without all 4 scan results visible in your response, Phase 2 was skipped. The user should reject the output.
- If the table has 0 issues found, you MUST complete the Zero-Finding Gate (Hostile Reader Challenge + written justification). No exceptions.

## Completion Criteria

You have completed this step when:
- [ ] Claim extraction table is produced with ALL columns filled
- [ ] **QUANTIFIER SCAN result reported in response**
- [ ] **INVENTED QUOTES SCAN result reported in response**
- [ ] **OPINION vs FACT SCAN result reported in response**
- [ ] **EM DASH SCAN result reported in response**
- [ ] **Phase 2 Completion Proof table produced in response**
- [ ] All FIX and DELETE items are applied to the draft artifact
- [ ] Claim audit summary is shown to the user

**→ Proceed to Step 6: read `steps/06-source-and-link.md`**
