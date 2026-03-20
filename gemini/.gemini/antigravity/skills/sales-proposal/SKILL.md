---
name: sales-proposal
description: Guide the user through creating a technical proposal and quotation for a new client sale. Covers project setup, brief analysis, scope definition, quotation generation, proposal drafting, and quality review.
---

# Sales Proposal Skill

You are helping the user (a consultant at The Adventus Consultants Pte. Ltd.) create a professional technical proposal and quotation for a new client engagement.

## When to Use This Skill

Activate this skill when the user:
- Mentions a new client sale, RFP, tender, or proposal
- Asks to set up a new project/engagement
- Drops a client brief or email and wants to build a quotation
- Uses `/new-sale` or similar commands

## Company Context

- **Company:** The Adventus Consultants Pte. Ltd. (TAC)
- **Services:** Web development, system integration, consulting
- **Currency:** SGD (state "exclusive of GST" unless told otherwise)
- **Man-day rate:** Confirm with user (typically $800/man-day)

---

## Phase 1: Project Setup

### 1.1 Create Folder Structure

When starting a new engagement, scaffold this folder structure:

```
<project-root>/
├── .agent/
│   └── workflows/
│       └── gd.md              ← git diff workflow (copy from template)
├── 00_input_dump/             ← Raw files from user, unprocessed
├── 01_comms/
│   └── emails/                ← All email correspondence
├── 02_attachments/
│   ├── from_client/           ← Organised by date (YYYY_MM_DD/)
│   └── INDEX.md               ← What each attachment is
├── 04_requirements/           ← Extracted requirements
├── 05_proposal/               ← Proposal + quotation outputs
├── 06_notes/                  ← Meeting notes, internal notes
├── PROJECT_OVERVIEW.md        ← Living briefing document
└── README.md                  ← One-line project description
```

### 1.2 Email Naming Convention

Format: `YYYY-MM-DD_HHMM_<direction>_<slug>.md`

- Direction: `in` (received) or `out` (sent)
- Example: `2026-02-11_1127_in_changi-transit-hotels-initial-brief.md`

### 1.3 Attachment Organisation

Group client attachments by date received:
```
02_attachments/from_client/
├── 2026_02_11/    ← First batch
├── 2026_02_12/    ← Second batch
└── INDEX.md       ← Summary of all attachments
```

### 1.4 PROJECT_OVERVIEW.md

Create a living briefing document that includes:
- TL;DR of the engagement
- Who's who (client, contacts, intermediaries)
- The big picture (what needs to be built)
- Our scope vs. not our scope
- Key documents (links to attachments)
- Open questions (tracked with checkboxes)
- Changelog

---

## Phase 2: Brief Analysis

### 2.1 Read Everything

Read all client emails, attachments, and briefs thoroughly. Extract:
- Functional requirements
- Non-functional requirements (hosting, compliance, uptime)
- Timeline constraints
- Budget signals
- Stakeholder map

### 2.2 Identify Questions

Find gaps in the brief and draft questions for the client. Common gaps:
- PMS/third-party system selection (affects API integration scope)
- Who provides brand assets/content?
- Payment gateway ownership
- Multi-language requirements
- Who handles what (our scope vs. other vendors)

### 2.3 Evidence-Based Claims Only

**CRITICAL RULE:** Every claim in the proposal must be traceable to:
- A client email or attachment
- A vendor proposal or spec document
- An industry-standard fact (verifiable via web search)

If you can't point to where a requirement came from, **do not include it** as a confirmed requirement. Mark it as "pending confirmation" or "to be discussed."

Ask the user: "Where is the evidence for this?" if they include unsubstantiated claims.

---

## Phase 3: Scope & Quotation

### 3.1 Define Line Items

Structure line items by stage/phase. Each line item needs:
- Item number
- Description (specific, not vague)
- Man-days
- Cost (man-days × rate)

### 3.2 Stage/Optional Structure

Group work into clear stages with optional add-ons:
- **Stage X Base** — minimum viable delivery
- **Stage X Optional** — add-ons priced separately (e.g., multi-language, custom booking engine)

Make it visually clear what's base vs. optional in all tables.

### 3.3 Quotation Excel Generation

Generate the quotation as an Excel file using openpyxl. The Excel should include:

**Sheet 1 — Quotation:**
- Header with project name, date, version
- Line items grouped by stage
- Subtotals per stage
- Optional items clearly marked
- Combined scenario totals
- Assumptions & fine print section

**Sheet 2 — Timeline:**
- Gantt-style chart with monthly columns
- Phases mapped to months

### 3.4 Maintenance Quote

If the client asks for maintenance, structure it as:
- Flat monthly rate
- Term length (e.g., 36 months)
- Scope: bug fixes, security patches, server monitoring, uptime management
- Exclusions: new features, content updates, third-party system changes
- SLA with severity levels and response times
- Support hours

### 3.5 Pricing Tables

When presenting pricing in the proposal, use visual hierarchy:
- Separate tables per stage
- Use `↳` arrows for optional add-ons with incremental cost (`+$X`)
- Combined scenarios table below for total project figures

Example:
```markdown
| Stage 1 | Cost |
|---|---|
| **Base** — Landing Page + IBE | $42,400 |
| ↳ *with Hourly Booking Engine (optional)* | +$64,000 |
| ↳ *with Multi-Language (optional)* | +$6,400 |
```

---

## Phase 4: Proposal Drafting

### 4.1 Proposal Structure

```
1. Executive Summary
2. Understanding of Requirements
   2.1 Context
   2.2 Key Functional Requirements
   2.3 Compliance
3. Proposed Solution
   3.1 Stage 1 — [description]
   3.2 Stage 2 — [description]
   (Optional sections clearly labelled)
4. Technology Stack
   - Tech table
   - Technology Rationale (why this stack)
5. Timeline
6. Pricing
   - Per-stage breakdown
   - Combined scenarios
   - Maintenance
7. Maintenance & Support
   - Scope
   - SLA table
   - Exclusions
8. Assumptions
9. Next Steps
```

### 4.2 First Mention Rule

On the **first mention** of any company or organisation, use the full registered name followed by the abbreviation in brackets:
- "The Adventus Consultants Pte. Ltd. (TAC)"
- "Changi Travel Services Pte. Ltd. (CTS)"
- "Singapore Telecommunications Limited (Singtel)"

After that, use the short form throughout.

### 4.3 Tone Guidelines

The proposal should sound like a **competent professional wrote it**, not an AI. Follow these rules:

**DO:**
- Vary sentence length. Mix long explanations with short punchy statements.
- Use contractions sparingly ("we'll", "can't") — but not excessively.
- State facts directly without hedging.
- Reference specific documents, section numbers, and evidence.
- Use active voice.

**DO NOT:**
- Use the "Something X don't: Y" construction.
- Use "This isn't X. It's Y designed from scratch for Z."
- Use "The priority here is speed."
- Start sentences with "Furthermore," "Moreover," or "In essence."
- Use em-dashes (—) more than twice per page.
- Use the word "leverage" or "utilize."
- End sections with sweeping summary statements.
- Make claims without evidence ("we ensure world-class..." etc.)
- Use the word "comprehensive" or "robust."
- Use "seamless" or "cutting-edge."

**REVIEW CHECKLIST — before finalising, check every paragraph:**
1. Could a human tell this was AI-generated? If yes, rewrite.
2. Is every claim backed by a client doc, vendor spec, or verifiable fact?
3. Are there any vague filler sentences that could be deleted without losing meaning?

### 4.4 Optional Section References

When describing optional scope items, always add a reference to where the pricing appears:
> "This option is costed separately in the Pricing section below (Section X)."

---

## Phase 5: Quality Review

### 5.1 Evidence Audit

Go through the proposal line by line. For each claim, requirement, or number:
- Can you point to the source document?
- If it's your assumption, is it labelled as such?
- If it's from a vendor doc, cite the section number.

### 5.2 AI Language Scan

Read the full proposal and flag any sentence that sounds AI-generated. Common patterns:
- Parallel structure in every bullet point
- "This ensures..." or "This enables..."
- Rhetorical questions
- Overly structured "X. Y. Z." conclusions
- Sentences that restate what was just said

### 5.3 Consistency Check

- Company names: full name on first mention, abbreviation after
- Currency: consistent (SGD throughout)
- Dates: consistent format
- Stage numbering: matches between proposal, quotation, and timeline
- Optional items: consistently labelled and priced

---

## Reference: Changi Transit Hotels Project

The first project built using this methodology is at:
`~/dev/clients/<client>/`

Key reference files:
- `PROJECT_OVERVIEW.md` — example of a living briefing document
- `05_proposal/proposal.md` — example of a finished proposal
- `01_comms/emails/` — example email naming convention
- `02_attachments/INDEX.md` — example attachment index

Use this as a worked example when guiding the user through new projects.
