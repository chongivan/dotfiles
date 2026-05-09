# URL Gate — NEVER Hallucinate URLs

> **HARD GATE. NO EXCEPTIONS. A URL is either VERIFIED or BANNED. There is no third state.**

This is the number one failure mode of the blog workflow. It has happened before and it was unacceptable.

---

## Why This Happens (Understand the Root Cause)

- `search_web` (AG) / `WebSearch` (CC) returns grounding redirect URLs (`vertexaisearch.cloud.google.com/grounding-api-redirect/...`), NOT the actual destination URLs in plain text.
- **These redirect URLs CAN be resolved.** `read_url_content` follows the redirect and loads the real page. This is the correct approach. USE IT.
- The failure pattern: instead of passing the redirect URL to `read_url_content`, you pattern-match: "the source is anthropic.com" + "the topic is Mythos" = "the URL must be anthropic.com/research/claude-mythos-preview". That is FABRICATION. You invented a path. It doesn't exist. You do this EVERY time and you are WRONG every time.
- **The fix is simple:** Take the `vertexaisearch.cloud.google.com/grounding-api-redirect/...` URL from search citations → pass it to `read_url_content` → it resolves to the real page → you have a verified URL. No guessing required.

---

## The Gate (Mandatory for Every Single URL)

### 1. Find the URL

It MUST come from one of these sources and NOWHERE else:
- **A `search_web` redirect URL resolved via `read_url_content`:** Take the `vertexaisearch.cloud.google.com/grounding-api-redirect/...` URL from search citations, pass it to `read_url_content`. It follows the redirect and loads the real page. This is the PRIMARY method.
- A `search_web` / `WebSearch` result that contains the FULL, EXACT URL (not a redirect, not a domain name, the actual path)
- A `read_url_content` / `WebFetch` response that successfully loaded a page (200 status)
- User-provided URLs from the conversation (verified in their browser)

### 2. Verify the URL

Call `read_url_content` (AG) / `WebFetch` (CC) on the exact URL. Check the result:
- **200 OK with relevant content** → URL is VERIFIED. You may use it.
- **404, 403, 500, timeout, or any error** → URL is BANNED. You may NOT use it. Period. Not "I'll use it anyway with a note." Not "It probably works in a browser." BANNED.
- **You tested it, got a 404, and used it anyway last time.** That is the exact failure this gate prevents. If it 404s, it's dead to you.

### 3. If You Cannot Get a Verified URL

You have exactly two options:
- **Option A: Use a RICH placeholder** (see format below)
- **Option B: Rewrite the sentence so it doesn't need a link** (state the fact, cite the organization by name, let the reader Google it)
- There is NO Option C where you guess a URL. EVER.

### 4. NEVER Reconstruct a URL from Domain + Topic

This is the core failure pattern. You see "schneier.com" in search results and construct "schneier.com/blog/archives/2026/04/anthropic-mythos.html". THAT PATH IS FABRICATED. You made it up. The fact that it "looks right" is exactly why it's dangerous. If the full path didn't come from a search result or a successful `read_url_content` / `WebFetch`, it doesn't exist as far as you're concerned.

**The correct approach:** Your `search_web` results contain `vertexaisearch.cloud.google.com/grounding-api-redirect/...` citation URLs. Pass those DIRECTLY to `read_url_content`. It follows the redirect and loads the real page. You get the verified content AND the real URL without guessing anything.

---

## Rich Placeholder Format

Every `[NEEDS LINK]` placeholder MUST include:

1. **Proof you searched:** List the exact search queries you ran
2. **What you found:** If you verified the content exists (e.g., confirmed quote text from multiple sources), state the verified content
3. **Why it failed:** Explain specifically why you couldn't get the URL (e.g., "site is JS-rendered, `read_url_content` returns 404 on all tested paths")
4. **Ready-to-paste search query:** Give the user the exact search string to paste into Google or the platform

### Good placeholder example

```
[NEEDS LINK - @mattpocockuk tweet]
Verified quote: "I have never before experienced, from any developer tool, such a frustrating lack of clarity over the basic terms of usage."
Searched: "mattpocockuk lack of clarity anthropic" (web), "site:x.com mattpocockuk" (web), x.com/search (blocked by JS)
Search X for: from:mattpocockuk "lack of clarity" anthropic
```

### Bad placeholder (NEVER do this)

```
[NEEDS LINK - Matt Pocock tweet/thread]
```

No search terms, no verified content, no guidance. This is lazy and banned.

---

## Additional Rules

- **GitHub repos are the worst offender.** Never guess an org/repo path. Always search for it.
- **Every link must pass the "direct support test":** does clicking this link prove THIS specific sentence? If not, the link is wrong.
- **A topically-related link is NOT a source.** Linking to Anthropic's ToS page when the sentence claims "Open Code was forced to remove their integration" is lazy garbage. The ToS page doesn't prove the removal happened.
- **A wrong link is worse than no link.** Use `[NEEDS LINK]` if you can't find exact proof. The user will respect the honesty.
- **The test is simple: if a reader clicks the link, will they find proof of the claim within 10 seconds?** If the answer is "maybe, if they dig through the page" or "not really, but it's related," that link fails.
