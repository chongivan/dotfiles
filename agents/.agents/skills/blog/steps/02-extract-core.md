# Step 2 — Extract the Core

> **Rules in play (from SKILL.md):**
> - R10: NEVER overstate evidence for rhetorical effect. Tone and facts are independent.
> - R5: Link your claims. Every factual claim needs proof.
> - R4: Transform, don't transcribe. A blog post is not a cleaned-up transcript.

Before writing anything, identify:

- **The central argument or thesis** — what is this post actually saying?
- **Key supporting points** — what evidence or examples back it up?
- **The target reader** — who would care about this?
- **The tone** — is this casual/conversational, professional, or technical?

## If the source is a video transcript

You MUST:
- Strip all sponsor reads, self-promotion, and tangential rants
- Reorganize the structure (spoken content rambles; written content flows)
- Preserve the original speaker's opinions and arguments but restructure for reading
- **NEVER name the source speaker in the draft.** The transcript is raw material, not
  the subject. You are writing an ORIGINAL blog post that happens to use this transcript
  as source material. "ThePrimeagen said X" is a video recap. "X happened" is a blog post.
  If you catch yourself writing "[Speaker] pointed out" or "[Speaker] raised", you are
  transcribing, not transforming. Delete the attribution and state the argument directly.

---

## Claim Extraction and Pre-Verification (MANDATORY OUTPUT)

> **This is the early-warning system.** Step 5 is the formal Claim Audit, but garbage
> claims that enter the draft unchecked waste everyone's time. This step catches the
> obvious ones BEFORE you write a single sentence around them.

### How to build the Source Map

1. Read through the source material (transcript, notes, etc.)
2. Extract every **specific factual claim** — any statement that could be challenged with "source?"
   - Statistics, percentages, dollar amounts
   - Named events ("Company X did Y")
   - Dates and timelines
   - Quotes attributed to people
   - Technical claims ("this benchmark is exploitable at 100%")
3. Categorize each claim by risk:
   - **Core** — central to the argument. If wrong, the post is wrong. MUST verify.
   - **Supporting** — important but not load-bearing. Should verify.
   - **Peripheral** — color/detail. Verify if easy, flag if not.

### Source Map Table (MANDATORY — do not skip)

| # | Claim (from source material) | Risk | Search query used | Source found? | Verified? |
|---|---|---|---|---|---|
| 1 | "82 of 89 tasks download uv via curl" | Core | "Berkeley benchmark audit uv curl" | Yes — Berkeley blog | ✅ |
| 2 | "281 billion tokens in 30 days" | Core | "Meta Claudeonomics 281 billion tokens" | Yes — multiple outlets | ✅ |
| 3 | "IQuest-Coder claimed 81.4%" | Supporting | "IQuest-Coder SWE-bench 81.4" | Yes — GitHub issue | ✅ |
| 4 | "threshold around 2,850 stars" | Supporting | "fake GitHub stars threshold" | No source found | ❌ DROP |

### Rules for the Source Map

- **Minimum 1 search query per Core claim.** You MUST run `search_web` for each one. Mental verification ("I know this is true") is not verification.
- **If a Core claim cannot be verified, flag it NOW.** Write `❌ DROP` or `⚠️ NEEDS SOURCE` in the table. Do NOT carry unverified Core claims into the draft.
- **You do NOT need to find URLs yet.** That's Step 6. You just need to confirm the claim exists in reality (i.e., search results mention the same fact from independent sources).
- **The table is your proof.** No table = no verification happened. The same brain that read the transcript is not allowed to silently "confirm" claims without searching.

---

## Output

Present your extraction AND source map to the user before proceeding:

```
**Thesis:** [one sentence]
**Key points:** [3-5 bullets]
**Audience:** [who]
**Tone:** [what style]

**Source Map:** [X] claims extracted, [Y] verified, [Z] flagged/dropped
[show the table]
```

### Wait for user confirmation

> After presenting, ASK: **"Does this thesis capture what you want to say? Any claims
> I should add or drop?"** Do NOT proceed to Step 3 until the user confirms or adjusts.
> If the user is silent for one message, ask once. If still silent, proceed with what you have.

## Completion Criteria

You have completed this step when:
- [ ] Thesis is identified
- [ ] Key supporting points are listed
- [ ] Target reader is defined
- [ ] Tone is determined
- [ ] Source Map table is produced with ALL columns filled
- [ ] Every Core claim has at least 1 search query logged
- [ ] Flagged/dropped claims are marked in the table
- [ ] Extraction presented to user and confirmation requested

**→ Proceed to Step 3: read `steps/03-landscape-scan.md`**
