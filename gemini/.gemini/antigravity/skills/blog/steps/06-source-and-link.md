# Step 6 — Source and Link

> **Rules in play (from SKILL.md):**
> - R6: NEVER make up a URL. Every URL must pass `read_url_content` with 200 status.
> - R5: Link your claims. Every factual claim needs proof. The URL gate is binary.
> - R9: ZERO duplicate URLs. One link per source, on the strongest claim.

> **This step runs AFTER the Claim Audit.** You are only sourcing claims that survived Step 5.

## ⛔ HARD GATE — READ THIS FIRST

> **A post over 1500 words with fewer than 3 verified links is UNSOURCED GARBAGE.**
> If you finish this step with fewer than 3 links, you have FAILED. Go back and search harder.
> A single-source blog post is an opinion piece, not a fact-checked article.
> This gate is checked at the END of this step. If you fail it, you repeat the step.

## Before You Start

Load this reference file NOW:

**Read** `references/url-gate.md` — The NEVER hallucinate URLs hard gate

Use `view_file` (AG) / `Read` (CC) to load it. Do NOT proceed until you have read it.

---

## Process

Re-read the draft artifact. Find every `[→LINK]` marker and every surviving factual claim that needs a source.

For EACH claim that needs a link:

### 1. Search for the source (EXHAUSTIVE — NOT LAZY)

> **You MUST run a MINIMUM of 5 varied search queries per unresolved claim.**
> This is not a suggestion. This is a hard floor. If you resolve a URL on query #2, great — 
> move on. But if you haven't found a working URL, you MUST keep searching until you hit 5.
> Only after 5 failed query variations may you fall back to a rich placeholder.

**Query variation strategies (use ALL of these, not just the first one that comes to mind):**

1. **Exact phrase search:** `"Meta Claudeonomics dashboard" leaked`
2. **Site-specific search:** `site:platformer.news claudeonomics` or `site:arstechnica.com claudeonomics`
3. **Author/publication search:** `Casey Newton claudeonomics Meta tokens`
4. **Date-bounded search:** `Meta token leaderboard 2025` or `Meta AI usage internal dashboard April 2025`
5. **Alternative terminology:** Try synonyms, different phrasings, related terms. If "Claudeonomics" fails, try "Meta internal AI token leaderboard" or "Meta employees token consumption ranking"
6. **Aggregator/archive search:** Try `site:arstechnica.com`, `site:theverge.com`, `site:techcrunch.com`, `site:wired.com` — major outlets that rewrite wire stories
7. **Academic/preprint search:** `site:arxiv.org`, `site:scholar.google.com` for research claims

**After each search result:** The `search_web` tool returns citation URLs as redirect links
(`vertexaisearch.cloud.google.com/grounding-api-redirect/...`). These redirects resolve to the
real destination URL. **Use them directly:**

1. Copy the full `vertexaisearch.cloud.google.com/grounding-api-redirect/...` URL from the citation
2. Pass it to `read_url_content` — it follows the redirect and loads the actual page
3. If it returns 200 with relevant content → you now have a verified source AND the real URL
4. If it returns 403/404 → the destination site is bot-blocked, proceed to human escalation (Step 2a)

> ⛔ **NEVER construct a URL by guessing the slug from a domain + topic.**
> `read_url_content` follows redirects. Use the redirect URL directly. Do NOT
> invent paths like `openai.com/index/some-guessed-slug`. This is the #1 failure
> mode and it is now BANNED. See `references/url-gate.md` for the full explanation.

**Escalation protocol (MANDATORY if first 5 queries fail):**

- Query #6-8: Broaden to adjacent publications. If tech blogs fail, try newsletters (Platformer, Pragmatic Engineer, The Information). If those fail, try international outlets (The Decoder, Nikkei Asia, The Register).
- Query #9-10: Try the Wayback Machine pattern: `site:web.archive.org [topic]`. Try social media aggregators: `site:reddit.com [topic]`, `site:news.ycombinator.com [topic]`.
- After 10 failed queries: **ESCALATE TO USER (see below).** Do NOT jump to rich placeholders.

### 2a. ⛔ HUMAN ESCALATION GATE — MANDATORY BEFORE PLACEHOLDERS

> **If 3+ URLs failed with 403/bot-blocking (NOT 404), the content likely EXISTS but
> is blocked from automated access. You MUST ask the user before giving up.**
>
> This is NOT optional. Do NOT rationalize skipping it ("the claims have named attributions").
> A linkless section is a linkless section. Ask for help.

**Tier 1 — Candidate URL Verification (try this first):**

Present the user with your best candidate URLs as **clickable markdown links**.
The user will click them in their browser to verify which ones land on actual articles.

Format your request EXACTLY like this:

```
I found these candidate URLs but they're bot-blocked (403). Can you click them
and tell me which ones load the actual article?

**For [claim description]:**
1. [reuters.com/technology/...](https://www.reuters.com/technology/...)
2. [techcrunch.com/2026/...](https://techcrunch.com/2026/...)
3. [theverge.com/2026/...](https://www.theverge.com/2026/...)
```

**Tier 2 — Google Search Links (if Tier 1 fails or you have no candidate URLs):**

If you have NO candidate URLs (all 404, not 403), give the user **pre-filled Google
Search links** so they can find the article in 10 seconds.

Construct the URL as: `https://www.google.com/search?q=YOUR+SEARCH+TERMS`

Format your request EXACTLY like this:

```
I couldn't find a working URL for [claim]. Can you click this Google search and
grab the first result that covers it?

→ [Google: OpenAI $122 billion funding round March 2026](https://www.google.com/search?q=OpenAI+122+billion+funding+round+March+2026)
```

**Rules for human escalation:**
- Batch ALL unresolved claims into ONE message. Do NOT ask one at a time.
- Maximum 5 claims per escalation (if you have more, you didn't search hard enough).
- Wait for the user's response before proceeding.
- If the user provides a working URL, verify it with `read_url_content` if possible.
  If it returns 403, TRUST THE USER — they verified it in their browser. Insert the link.

**After human escalation, if still unresolved:**

### 2b. Rich Placeholder (LAST RESORT — after human escalation)

If the user ALSO cannot find a working URL (or explicitly says "skip it"):

3. If you cannot get a VERIFIED URL after exhaustive search AND human escalation:
   - **Option A:** Use a RICH placeholder (see `references/url-gate.md` for format)
   - **Option B:** Rewrite the sentence so it doesn't need a link
   - There is NO Option C where you guess a URL. EVER.

### 3. Apply the URL Gate (from `references/url-gate.md`)

For every URL you want to use (including user-provided URLs from escalation):

1. The URL MUST come from one of these sources ONLY:
   - A search result that contains the FULL, EXACT URL (not a redirect, not a domain)
   - A `read_url_content` (AG) / `WebFetch` (CC) response that successfully loaded (200)
   - User-provided URLs from the conversation (verified in their browser)

2. Call `read_url_content` (AG) / `WebFetch` (CC) on the exact URL:
   - **200 OK with relevant content** → VERIFIED. Insert the link.
   - **Any error (404, 403, 500, timeout)** → BANNED. Do NOT use it. Period.
   - **EXCEPTION:** If the user manually verified the URL in their browser during
     human escalation (Step 2a), a 403 from `read_url_content` is acceptable.
     The user's browser verification overrides the bot-blocked response.
   - **200 OK but generic/index page (JS-rendered shell, no article body)** → BANNED. The "direct support test" requires the reader to find proof within 10 seconds. A homepage fails this.

### 4. Insert verified links

Replace `[→LINK]` markers with actual inline links using proper anchor text:
- Use descriptive anchor text: `[Anthropic's terms of service](url)` not `[click here](url)`
- Link inline, right where the claim is made
- Link to primary sources (the tweet, not a blog about the tweet)

### 5. Apply link rules

- **ZERO duplicate URLs.** Every URL may appear exactly ONCE in the entire post. Keep the one on the strongest claim.
- **Don't over-link.** Common knowledge, audience-known pricing, and opinions do NOT need links.
- **Direct support test:** Does clicking this link prove THIS specific sentence? If not, find the right source or remove the link.

---

## Final Scan

After all links are inserted:

1. **Unverified URL scan:** Search the draft for any URL you did NOT run through `read_url_content` / `WebFetch`. If you find one, STOP. Verify it now or replace with placeholder.
2. **Duplicate URL scan:** Search for any URL that appears more than once. Keep the strongest, remove the rest.
3. **Remaining marker scan:** Search for any `[→LINK]` markers still in the draft. Each one must be resolved (link inserted, placeholder added, or sentence rewritten).

---

## MANDATORY OUTPUT: Search Log Table

> **5 SEARCHES PER CLAIM. LIST THEM. NO LIST = STEP FAILED.**

Before marking this step complete, you MUST produce this table in your response
for EVERY factual section of the post. This table is your RECEIPT. Without it,
Step 6 is not complete and you may NOT proceed to Step 7.

| Section | Claim needing link | Query 1 | Query 2 | Query 3 | Query 4 | Query 5 | URL found | Verified? |
|---|---|---|---|---|---|---|---|---|
| Example | "658 repos affected" | `github blog merge queue postmortem 2026` | `site:github.blog merge queue incident` | `site:theregister.com github merge queue` | `"658 repositories" merge queue` | `github CTO availability april 2026` | github.blog/2026-04-28-... | ✅ 200 |

**Rules for this table:**
- Every section with 3+ factual claims MUST have at least one row
- Every row MUST have all 5 query columns filled (even if URL found on query 2)
- If a section has 0 links after this, the row must explain WHY with query results
- Empty cells = you were lazy = step failed

---

## Anti-Laziness Self-Check (MANDATORY before marking complete)

Before you check the completion boxes, answer these questions honestly:

1. **For every `[NEEDS LINK]` placeholder:** Did I run at least 5 different search queries? List them.
2. **For every failed URL:** Did I try at least 3 alternative publications/domains? List them.
3. **Did I try site-specific searches on at least 5 major tech outlets?** (arstechnica, theverge, techcrunch, wired, theregister, platformer.news, pragmaticengineer.com)
4. **Would a human journalist find this URL in under 2 minutes?** If yes and you didn't find it, you were lazy. Go back.

If you cannot answer YES to all four, you have not completed this step.

---

## ⛔ MINIMUM LINK DENSITY CHECK

Count your total verified links. Check against the hard gate:
- Post > 1500 words → minimum 3 links
- Post > 3000 words → minimum 5 links
- If BELOW minimum → **you failed this step. Search harder. Do not proceed.**

---

## Completion Criteria

You have completed this step when:
- [ ] Every `[→LINK]` marker is resolved
- [ ] Every URL in the draft has been verified via `read_url_content` / `WebFetch`
- [ ] Zero duplicate URLs exist
- [ ] Rich placeholders used where verification failed (with 5+ search queries documented)
- [ ] **Search Log Table produced in response (mandatory artifact)**
- [ ] **Minimum link density check passed**
- [ ] Anti-laziness self-check passed
- [ ] Draft artifact is updated with all links

**→ Proceed to Step 7: read `steps/07-link-audit.md`**
