---
name: domain-search
description: Check domain name availability programmatically — hybrid RDAP + WHOIS, reliable across gTLDs and ccTLDs
---

// turbo-all

## Phase 0 — Self-Update (recursive)

<!-- Last verified: 2026-04-04 -->

Ask the user:
> **Run self-update?** I can search the web for the latest domain checking methods before proceeding. **(y/n)**

If **no**, skip to Step 1. If **yes**:

1. Run these web searches (limit to 3 for speed):
   - `"RDAP WHOIS domain availability check best practices [CURRENT_YEAR]"`
   - `"programmatic domain name availability check latest tools methods [CURRENT_YEAR]"`
   - `"self-improving AI workflow self-update best practices [CURRENT_YEAR]"` ← meta-search

2. Compare findings against the instructions below:
   - If `rdap.org` has been replaced or deprecated → update the endpoint in Step 3
   - If new ccTLDs have added RDAP support → move them from the ccTLD list to gTLD
   - If new popular TLDs have emerged → update the default TLD list in Step 2
   - If better rate-limiting strategies are found → update the sleep interval
   - If a better self-update pattern is found → update **this Phase 0 section itself**
   - **Scope guardrail**: Update content sections and this self-update section. **Never modify the skill's core steps, flow, or logic.**
   - Report: `🔄 Self-Update: [X methods checked, Y updated] | Meta: [self-update pattern checked] | Last verified: [DATE]`

3. If web search returns nothing useful, report `🔄 Self-Update: checked, no changes found` and proceed.

---

## Overview

### Why hybrid RDAP + WHOIS?

**RDAP** (`rdap.org`) is the modern successor to WHOIS — fast, returns structured JSON, uses HTTP status codes. But it **only works reliably for gTLDs** (generic TLDs like .com, .app, .dev). For **ccTLDs** (country-code TLDs like .io, .co), RDAP returns HTTP 404 because the TLD is not in the IANA bootstrap registry — which is **indistinguishable from "domain available"**, causing **false positives**.

This skill uses:
- **RDAP** → for gTLDs (ICANN-mandated, 100% reliable)
- **WHOIS** (`whois` command) → for ccTLDs (legacy but universal)

---

## Script

**Location:** `~/.gemini/antigravity/skills/domain-search/scripts/domain-check.sh`

```bash
# Single name, default TLDs (.com, .app, .dev, .io, .co)
./domain-check.sh ivanchong

# Multiple names
./domain-check.sh lecto calmo readr

# Custom TLDs
./domain-check.sh ivanchong -t com,io,app,dev,co,me,xyz,ai
```

The script automatically:
- Routes gTLDs (.com, .app, .dev, .net, .org, .xyz, .me) through **RDAP**
- Routes ccTLDs (.io, .co, .ai, .sh, .gg, .tv, .cc) through **WHOIS**
- Handles rate limiting (0.3s for RDAP, 1s for WHOIS)
- Retries on HTTP 429
- Outputs a colored table with status and method used

### Dependencies

- `curl` — for RDAP queries (pre-installed on macOS)
- `whois` — for ccTLD queries (pre-installed on macOS)
- No API keys, no auth, no external packages

### Updating the script

The script maintains its own list of RDAP-supported TLDs in the `RDAP_TLDS` variable. To check if a TLD should be added:

```bash
curl -s https://data.iana.org/rdap/dns.json | python3 -c "
import sys, json
data = json.load(sys.stdin)
tlds = sorted(set(t for s in data['services'] for t in s[0]))
print('\n'.join(tlds))
" | grep -i "YOURTLD"
```

---

## Step 1 — Gather Candidates

Ask the user for their list of brand name candidates. If they've already provided names in context, use those.

Parse the names into a clean list. Strip whitespace, lowercase everything.

---

## Step 2 — Define TLDs to Check

Default TLD set (check all of these for each name):

```
gTLDs:  .com .app .dev
ccTLDs: .io .co
```

Ask: **"Check default TLDs (.com, .app, .dev, .io, .co), or customize?"**

If the user wants more, classify them correctly:

**Common gTLDs** (use RDAP): `.com`, `.net`, `.org`, `.app`, `.dev`, `.xyz`, `.me` (gTLD since 2014)
**Common ccTLDs** (use WHOIS): `.io`, `.co`, `.sh`, `.so`, `.ai`, `.gg`, `.tv`, `.cc`

> ⚠️ **When in doubt about a TLD**: check if it appears in the IANA RDAP bootstrap file at `https://data.iana.org/rdap/dns.json`. If it's listed → gTLD path. If not → WHOIS path.

---

## Step 3 — Run Availability Checks

Run the `domain-check.sh` script:

```bash
~/.gemini/antigravity/skills/domain-search/scripts/domain-check.sh <NAMES> -t <TLDS>
```

**Examples:**
```bash
# Single name, default TLDs
~/.gemini/antigravity/skills/domain-search/scripts/domain-check.sh ivanchong

# Multiple names
~/.gemini/antigravity/skills/domain-search/scripts/domain-check.sh lecto calmo readr

# Custom TLDs
~/.gemini/antigravity/skills/domain-search/scripts/domain-check.sh ivanchong -t com,io,app,dev,co,me,xyz,ai
```

---

## Step 4 — Check Prefix Variants (Optional)

If no clean `.com` domains are available, offer to check prefix variants:

> **No .com available for your top picks. Want me to check prefix variants?**
> - `get<name>.com` / `get<name>.app`
> - `use<name>.com` / `use<name>.app`
> - `try<name>.com` / `try<name>.app`
> - `read<name>.com` (if reading-related)
> - `<name>app.com` / `<name>app.co`

Run the appropriate check (RDAP or WHOIS) based on the TLD.

---

## Step 5 — Present Results

Format results as a markdown table grouped by availability:

```markdown
## ✅ Available Domains

| Domain | Brand Name | TLD | Method | Notes |
|---|---|---|---|---|
| lecto.io | Lecto | .io | WHOIS | Tech-standard TLD |

## ❌ Taken Domains

| Domain | TLD | Registered | Expires | Registrar |
|---|---|---|---|---|
| lecto.com | .com | 2020-01-01 | 2025-01-01 | GoDaddy |
```

Then provide a **recommendation summary**:
- Rank available domains by desirability: `.com` > `.app` > `.io` > `.co` > `.dev` > others
- Flag any names that have BOTH `.com` and `.app` available (rare and valuable)
- Note if a `.com` is taken but `.io`/`.app` are open (common pattern for startups)
- Note any domains expiring soon (potential future availability)

---

## Step 6 — Social Handle Check (Optional)

Ask: **"Want me to also check social media handle availability for your top picks?"**

If yes, check these platforms using `read_url_content`:
- **Twitter/X:** `https://x.com/<handle>` — 404 = likely available
- **Instagram:** Not reliably checkable without auth
- **GitHub:** `https://api.github.com/users/<handle>` — 404 = available

Note: Social handle checks are less reliable than domain checks. Always verify manually before committing.

---

## Rules

1. **Use RDAP for gTLDs, WHOIS for ccTLDs** — RDAP returns false positives (HTTP 404) for ccTLDs not in the IANA bootstrap registry. Never trust RDAP for ccTLDs.
2. **Always sleep between requests** — 0.3s for RDAP, 1s for WHOIS
3. **Use `httpcode` not `status`** as the variable name (zsh has `status` as read-only)
4. **Never use a browser** — everything runs via `curl` and `whois` in the terminal
5. **Present results in tables** — always group by available/taken, include the check method used
6. **Warn about parking:** A domain being "available" means it's not registered. Some registrars may front-run searches — avoid checking via retail registrar search tools (GoDaddy, Namecheap web UI)
7. **.app domains require HTTPS** — this is enforced by the TLD. Note this for the user if they pick a `.app` domain
8. **Always verify top picks manually** — before purchasing, double-check via `lookup.icann.org` or a registrar
9. **When adding new TLDs**: check `https://data.iana.org/rdap/dns.json` — if the TLD is listed, use RDAP; if not, use WHOIS

---

## Appendix: TLD Classification Reference

Last updated: 2026-04-04

| TLD | Type | Check Method | WHOIS Server (if needed) |
|---|---|---|---|
| .com | gTLD | RDAP | — |
| .net | gTLD | RDAP | — |
| .org | gTLD | RDAP | — |
| .app | gTLD (Google) | RDAP | — |
| .dev | gTLD (Google) | RDAP | — |
| .xyz | gTLD | RDAP | — |
| .io | ccTLD (BIOT) | WHOIS | whois.nic.io |
| .co | ccTLD (Colombia) | WHOIS | whois.registry.co |
| .ai | ccTLD (Anguilla) | WHOIS | whois.nic.ai |
| .sh | ccTLD (St. Helena) | WHOIS | whois.nic.sh |
| .so | ccTLD (Somalia) | WHOIS | whois.nic.so |
| .gg | ccTLD (Guernsey) | WHOIS | whois.gg |
| .tv | ccTLD (Tuvalu) | WHOIS | whois.nic.tv |
| .cc | ccTLD (Cocos) | WHOIS | ccwhois.verisign-grs.com |
| .me | gTLD | RDAP | — |
