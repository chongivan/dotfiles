# Step 5 — Source and Link

> **This step runs AFTER the Claim Audit.** You are only sourcing claims that survived Step 4.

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

**After each search result:** If the search returns a promising domain, construct candidate URLs from the FULL slugs visible in the results. If the search only returns redirect URLs (vertexaisearch.cloud.google.com), try `read_url_content` on the most likely domain + slug combinations.

**Escalation protocol (MANDATORY if first 5 queries fail):**

- Query #6-8: Broaden to adjacent publications. If tech blogs fail, try newsletters (Platformer, Pragmatic Engineer, The Information). If those fail, try international outlets (The Decoder, Nikkei Asia, The Register).
- Query #9-10: Try the Wayback Machine pattern: `site:web.archive.org [topic]`. Try social media aggregators: `site:reddit.com [topic]`, `site:news.ycombinator.com [topic]`.
- After 10 failed queries: You may use a rich placeholder. But the placeholder MUST list ALL 10 queries you ran and their results.

### 2. Apply the URL Gate (from `references/url-gate.md`)

For every URL you want to use:

1. The URL MUST come from one of these sources ONLY:
   - A search result that contains the FULL, EXACT URL (not a redirect, not a domain)
   - A `read_url_content` (AG) / `WebFetch` (CC) response that successfully loaded (200)
   - User-provided URLs from the conversation

2. Call `read_url_content` (AG) / `WebFetch` (CC) on the exact URL:
   - **200 OK with relevant content** → VERIFIED. Insert the link.
   - **Any error (404, 403, 500, timeout)** → BANNED. Do NOT use it. Period.
   - **200 OK but generic/index page (JS-rendered shell, no article body)** → BANNED. The "direct support test" requires the reader to find proof within 10 seconds. A homepage fails this.

3. If you cannot get a VERIFIED URL after exhaustive search:
   - **Option A:** Use a RICH placeholder (see `references/url-gate.md` for format)
   - **Option B:** Rewrite the sentence so it doesn't need a link
   - There is NO Option C where you guess a URL. EVER.

### 3. Insert verified links

Replace `[→LINK]` markers with actual inline links using proper anchor text:
- Use descriptive anchor text: `[Anthropic's terms of service](url)` not `[click here](url)`
- Link inline, right where the claim is made
- Link to primary sources (the tweet, not a blog about the tweet)

### 4. Apply link rules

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

## Anti-Laziness Self-Check (MANDATORY before marking complete)

Before you check the completion boxes, answer these questions honestly:

1. **For every `[NEEDS LINK]` placeholder:** Did I run at least 5 different search queries? List them.
2. **For every failed URL:** Did I try at least 3 alternative publications/domains? List them.
3. **Did I try site-specific searches on at least 5 major tech outlets?** (arstechnica, theverge, techcrunch, wired, theregister, platformer.news, pragmaticengineer.com)
4. **Would a human journalist find this URL in under 2 minutes?** If yes and you didn't find it, you were lazy. Go back.

If you cannot answer YES to all four, you have not completed this step.

---

## Completion Criteria

You have completed this step when:
- [ ] Every `[→LINK]` marker is resolved
- [ ] Every URL in the draft has been verified via `read_url_content` / `WebFetch`
- [ ] Zero duplicate URLs exist
- [ ] Rich placeholders used where verification failed (with 5+ search queries documented)
- [ ] Anti-laziness self-check passed
- [ ] Draft artifact is updated with all links

**→ Proceed to Step 6: read `steps/06-link-audit.md`**
