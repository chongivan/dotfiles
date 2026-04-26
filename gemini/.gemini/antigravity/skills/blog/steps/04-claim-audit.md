# Step 4 — Claim Audit Gate

> **This gate is MANDATORY. You may NOT skip it. You may NOT present the artifact without it.**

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
- If you find 0 issues, you're probably not looking hard enough. Re-read the table.

---

## Phase 2: Pattern Scans

After the claim table, run these three mechanical scans on the draft:

### QUANTIFIER SCAN

Search the draft for: "every", "all", "none", "always", "never", "no one", "everyone",
"not a single", "zero", "100%", "impossible"

For each hit, check: does the evidence LITERALLY support the universal?
- If YES (e.g., "100% on all 89 tasks" from a specific paper) → keep
- If NO → weaken to match ("most", "many", "often", "repeatedly")

List every hit and its verdict.

### INVENTED QUOTES SCAN

Search the draft for any text in quotation marks or dramatic standalone declarations.
For each one: did the source actually say this, or did you write it?
- If you wrote it → it's editorial voice. Make sure it reads as YOUR opinion, not sourced fact.
- If it echoes the source in different words → do NOT present it as a quote.

List every hit and its verdict.

### OPINION vs. FACT SCAN

Search the draft for strong declarative statements that could be read as factual claims.
For each one: is this YOUR opinion/analysis, or is it presented as if it's an evidence-backed fact?
- If it's your opinion → fine, but the reader should be able to tell it's opinion from context
- If it's presented as fact → it needs a source. If no source, it needs the claim table treatment.

---

## Phase 3: Apply Fixes

Take every FIX and DELETE from Phases 1 and 2. Apply them all to the draft artifact.
Re-read the draft one more time after fixes.

---

## Presenting the Claim Audit

Show the claim table and pattern scan results in your response message (NOT in the artifact).
Format: "**Claim Audit: X claims checked, Y fixed, Z deleted.**" followed by the table.

## Hard Rules

- A punchy false claim is worse than a boring true claim. Always.
- If you catch yourself upgrading "some" to "all" for rhetorical punch, STOP. That is fabrication.
- "State opinions as facts" means YOUR OPINIONS. It does NOT mean "state invented claims as facts."
- The claim table is NOT optional. If you present a blog artifact without showing the claim table, you skipped the gate. The user should reject the output.
- If the table has 0 issues found, you are almost certainly wrong. Go back and look harder.

## Completion Criteria

You have completed this step when:
- [ ] Claim extraction table is produced with ALL columns filled
- [ ] Quantifier scan is complete with verdicts listed
- [ ] Invented quotes scan is complete with verdicts listed
- [ ] Opinion vs fact scan is complete
- [ ] All FIX and DELETE items are applied to the draft artifact
- [ ] Claim audit summary is shown to the user

**→ Proceed to Step 5: read `steps/05-source-and-link.md`**
