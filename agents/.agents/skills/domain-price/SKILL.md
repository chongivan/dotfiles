---
name: domain-price
description: >
  Compare domain registration and renewal prices across registrars — find the cheapest place to buy and hold specific domains
---

# domain-price

Converted from Antigravity global workflow `domain-price.md`. Follow these instructions when the user invokes /domain-price or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.


// turbo-all

## Phase 0 — Self-Update (recursive)

<!-- Last verified: 2026-04-04 -->

Ask the user:
> **Run self-update?** I can search the web for the latest registrar pricing changes and new discount registrars before proceeding. **(y/n)**

If **no**, skip to Step 1. If **yes**:

1. Run these web searches (limit to 3 for speed):
   - `"cheapest domain registrar pricing comparison [CURRENT_YEAR]"`
   - `"domain registrar renewal pricing changes new entrants [CURRENT_YEAR]"`
   - `"self-improving AI workflow self-update best practices [CURRENT_YEAR]"` ← meta-search

2. Compare findings against the registrar list below:
   - If a new low-cost registrar has emerged → add to the registrar list in Step 2
   - If a known registrar has changed pricing model → update notes
   - If a registrar has shut down or been acquired → remove or update
   - If a better self-update pattern is found → update **this Phase 0 section itself**
   - **Scope guardrail**: Update registrar list, pricing notes, and this self-update section. **Never modify the workflow's core steps, flow, or logic.**
   - Report: `🔄 Self-Update: [X registrars checked, Y updated] | Meta: [self-update pattern checked] | Last verified: [DATE]`

3. If web search returns nothing useful, report `🔄 Self-Update: checked, no changes found` and proceed.

---

## Overview

Use `/domain-price` after `/domain-search` finds available domains. This workflow compares registration and renewal prices across multiple registrars to find the best deal.

**Pipeline:** `/domain-search` (availability) → `/domain-price` (pricing) → purchase

---

## Step 1 — Gather Domains

Ask the user which specific domains to price-check. They should be exact domain names (e.g., `ivanchong.io`, not just `ivanchong`).

If coming from `/domain-search`, use the "Available" results directly.

---

## Step 2 — Search Prices

For each domain, search prices across these registrars (ordered by typical cost-effectiveness):

### Tier 1 — Low-cost leaders (always check these)
| Registrar | Pricing Model | Notes |
|---|---|---|
| **Cloudflare** | At-cost (no markup) | Requires CF nameservers. Best renewal prices. |
| **Spaceship** | Low-margin, frequent promos | By Namecheap founders. Often cheapest Y1 with promo codes. |
| **Porkbun** | Near-cost, transparent | Free WHOIS privacy, SSL, email forwarding. |

### Tier 2 — Popular alternatives (check if Tier 1 doesn't support the TLD)
| Registrar | Pricing Model | Notes |
|---|---|---|
| **Namecheap** | Promo Y1, higher renewals | Good UI. Renewals often 2x the promo price. |
| **Dynadot** | Competitive, no frills | Free WHOIS privacy. |
| **NameSilo** | Flat, no tricks | Consistent pricing, no surprise renewals. |

### How to search

Run **one search per TLD** being checked (not per domain — domains on the same TLD have the same price):

```
"cheapest .[TLD] domain registration renewal price [CURRENT_YEAR]"
```

Also check the aggregator:
```
site:tld-list.com [TLD] cheapest registration renewal
```

And check individual registrars if search results are unclear:
- `site:cloudflare.com domain pricing [TLD]`
- `site:spaceship.com [TLD] pricing`
- `site:porkbun.com [TLD] pricing`

### Promo codes

Search for active promo codes:
```
"[REGISTRAR] promo code domain [CURRENT_YEAR]"
site:tld-list.com promo codes [REGISTRAR]
```

Note: Promo codes are often **limit 1 per customer** and first-year only.

---

## Step 3 — Present Comparison

Format results as **two tables**: one for registration (Year 1), one for renewal (ongoing).

### Registration (Year 1)

```markdown
| Registrar | domain1.tld | domain2.tld | domain3.tld | Total | Promo? | Free Privacy |
|---|---|---|---|---|---|---|
| Cloudflare | $X.XX | $X.XX | $X.XX | $XX.XX | — | ✅ (GDPR) |
| Spaceship | $X.XX | $X.XX | $X.XX | $XX.XX | CODE123 | ✅ |
| Porkbun | $X.XX | $X.XX | $X.XX | $XX.XX | — | ✅ |
```

### Renewal (per year, ongoing)

```markdown
| Registrar | domain1.tld | domain2.tld | domain3.tld | Total/yr |
|---|---|---|---|---|
| Cloudflare | $X.XX | $X.XX | $X.XX | $XX.XX |
| Spaceship | $X.XX | $X.XX | $X.XX | $XX.XX |
| Porkbun | $X.XX | $X.XX | $X.XX | $XX.XX |
```

### 3-Year Total Cost (TCO)

Calculate: `Registration + (2 × Renewal)` for each registrar to show true cost of ownership.

```markdown
| Registrar | 3-Year TCO | Strategy |
|---|---|---|
| Cloudflare | $XXX.XX | Best long-term |
| Spaceship → CF | $XXX.XX | Cheap Y1, transfer to CF for renewals |
| Porkbun | $XXX.XX | Good middle ground |
```

---

## Step 4 — Recommendation

Provide a clear recommendation with three strategies:

1. **Cheapest Year 1** — where to register if budget is the top priority now
2. **Cheapest long-term** — where to register for lowest ongoing cost (usually Cloudflare)
3. **Hybrid** — register cheap at Spaceship/Porkbun Y1, transfer to Cloudflare before renewal

Include relevant warnings:
- ⚠️ `.dev` and `.app` domains **require HTTPS** (HSTS preloaded)
- ⚠️ Cloudflare requires using their nameservers
- ⚠️ Promo codes are usually limit 1 per customer, first year only
- ⚠️ Transfer to a new registrar requires the domain to be >60 days old
- ⚠️ Some registrars charge a transfer fee (check before committing to hybrid strategy)

---

## Rules

1. **Always compare BOTH registration AND renewal prices** — first-year promos are meaningless without renewal context
2. **Always calculate 3-year TCO** — this is the real cost
3. **Always note promo code limitations** — per-customer limits, expiry dates
4. **Always include free features** — WHOIS privacy, SSL, email forwarding
5. **Never use stale prices** — always search the web, never rely on training data
6. **Always include the current year** in search queries
7. **If prices conflict between sources** — note the discrepancy and cite both
8. **Round to 2 decimal places** in all tables
9. **Flag registrars with known issues** — e.g., GoDaddy upsells, Namecheap renewal spikes
