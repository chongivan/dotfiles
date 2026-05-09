---
name: new-sale
description: >
  Start a new client sale — scaffold project, analyse brief, build proposal and quotation
---

# new-sale

Converted from Antigravity global workflow `new-sale.md`. Follow these instructions when the user invokes /new-sale or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.


// turbo-all

This workflow kicks off a new client sales engagement. Follow every step in order.

---

## Step 1: Scaffold the project folder structure

Create the following directories and files in the current workspace root:

```
00_input_dump/
01_comms/emails/
02_attachments/from_client/
02_attachments/INDEX.md          ← empty, to be filled later
05_proposal/
04_requirements/
06_notes/
PROJECT_OVERVIEW.md              ← create with placeholder template (see Step 2)
README.md                        ← one-line: "# [Project Name] — Sales Engagement"
.agent/workflows/gd.md           ← copy the git diff workflow if it exists globally
```

Ask the user for the **project name** and **client name** before creating files.

---

## Step 2: Create PROJECT_OVERVIEW.md from template

Create `PROJECT_OVERVIEW.md` with these sections pre-filled with placeholders:

```markdown
# 🏢 [Project Name]

> **Living document** — last updated: [today's date]
> This is the go-to briefing for the engagement. Updated as new info comes in.

---

## TL;DR

[One paragraph summary — fill in after reading the brief]

---

## Who's Who

| Who | Role | Contact |
|-----|------|---------|
| **[Client Company]** | End client | |
| **[Intermediary, if any]** | | |
| **The Adventus Consultants** | Our company | |

---

## The Big Picture

[What needs to be built — fill in after reading the brief]

---

## Our Scope

[What we're responsible for]

### Not Our Scope

[What other vendors handle]

---

## Key Documents

| Document | Location | What It Is |
|----------|----------|------------|
| | | |

---

## Open Questions

- [ ]

---

## Changelog

| Date | Change |
|------|--------|
| [today] | Project created |
```

---

## Step 3: Ingest the client brief

Ask the user:
> "Drop the client brief, email, or attachments into `00_input_dump/`. Let me know when they're ready and I'll process them."

Once files are in `00_input_dump/`:
1. Read every file
2. Move/copy emails to `01_comms/emails/` using naming convention: `YYYY-MM-DD_HHMM_<in|out>_<slug>.md`
3. Move/copy attachments to `02_attachments/from_client/YYYY_MM_DD/`
4. Update `02_attachments/INDEX.md` with what each file is
5. Fill in `PROJECT_OVERVIEW.md` — TL;DR, Who's Who, Big Picture, Scope, Key Documents

---

## Step 4: Analyse requirements

Now read the skill file at `~/.gemini/antigravity/skills/sales-proposal/SKILL.md` and follow **Phase 2: Brief Analysis** and **Phase 3: Scope & Quotation**.

Key actions:
1. Extract functional and non-functional requirements
2. Identify gaps and draft questions for the client
3. **Challenge every claim** — if there's no evidence from a client doc, flag it
4. Present the requirements summary and open questions to the user

---

## Step 5: Build the quotation

Follow **Phase 3** from the skill:
1. Ask the user for man-day rate and any pricing constraints
2. Define line items grouped by stage
3. Identify optional add-ons and price them separately
4. Generate the quotation Excel using openpyxl
5. Create pricing tables for the proposal

---

## Step 6: Draft the proposal

Follow **Phase 4** from the skill:
1. Create `05_proposal/proposal.md` using the proposal structure
2. Follow all tone guidelines — no AI-sounding language
3. Evidence-check every claim
4. Reference the pricing section for optional items
5. Present the draft to the user for review

---

## Step 7: Quality review

Follow **Phase 5** from the skill:
1. Evidence audit — can every claim be traced to a source?
2. AI language scan — flag and rewrite anything that sounds generated
3. Consistency check — company names, currency, dates, stage numbering
4. Present findings to the user

---

## Done

Once the user is satisfied with the proposal and quotation, suggest:
- `git init` and first commit if not already a repo
- Any remaining open questions to send to the client
