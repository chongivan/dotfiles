---
description: 'Transform raw content like transcripts or notes into a polished blog post and present as an artifact for review'
---

## Overview

When the user invokes `/blog`, take whatever raw content they provide (YouTube transcript, voice notes, bullet points, rough draft) and transform it into a polished, human-sounding blog post. Present the result as an **artifact** so the user can leave inline comments for revisions.

**Golden rule: NEVER write to any file in the user's workspace. ALWAYS output as an artifact.**

---

## Step 1 - Receive Input

Accept the user's raw content. This could be:
- A YouTube transcript (pasted or via `/youtube-transcript`)
- Voice-to-text dump
- Bullet points or rough notes
- An existing draft that needs rewriting
- A topic description with key points

If the input is unclear or missing, ask:
> **What content should I turn into a blog post?** Paste a transcript, notes, bullet points, or describe what you want to write about.

---

## Step 2 - Extract the Core

Before writing anything, identify:
- **The central argument or thesis** - what is this post actually saying?
- **Key supporting points** - what evidence or examples back it up?
- **The target reader** - who would care about this?
- **The tone** - is this casual/conversational, professional, or technical?

If the source is a video transcript, you MUST:
- Strip all sponsor reads, self-promotion, and tangential rants
- Reorganize the structure (spoken content rambles; written content flows)
- Preserve the original speaker's opinions and arguments but restructure for reading
- Search the web to verify and source any specific claims made in the transcript

---

## Step 3 - Write the Blog Post

### Structure
- **Title**: Direct, specific, no clickbait filler. Say what the post is about.
- **Opening**: Hook with the core conflict or insight. No throat-clearing. Get to the point in the first two sentences.
- **Body**: Organize into clear sections with headers. Each section should make one point.
- **Closing**: Land the argument. No "in conclusion" summaries. End with a strong final thought.

### Anti-AI Writing Rules (MANDATORY)

These rules exist because AI-generated text has recognizable patterns. Follow every single one:

**Punctuation:**
- NEVER use em dashes (the long dash). Use periods, commas, or restructure the sentence
- Avoid semicolons unless quoting code or technical specs
- Use periods to separate thoughts. Short sentences are fine.

**Banned words and phrases (delete on sight):**
- "delve", "tapestry", "multifaceted", "nuanced" (as filler), "robust"
- "leverage" (as verb), "facilitate", "utilize" (just say "use")
- "pivotal", "crucial", "paramount", "transformative", "innovative", "cutting-edge"
- "it's worth noting", "it is important to note", "it should be noted"
- "in today's [anything]", "in the realm of", "at its core"
- "moreover", "furthermore", "additionally", "in addition"
- "in conclusion", "in summary", "to summarize"
- "not just X, but Y" (restructure to avoid this pattern)
- "unlocking", "game-changing", "deep dive"

**Sentence structure:**
- Vary sentence length on purpose. Follow a long sentence with a short one. Then maybe another short one. Then a medium one.
- No tricolon patterns (grouping ideas in threes like "clear, concise, and actionable")
- Avoid uniform paragraph lengths. Mix 1-sentence paragraphs with 3-4 sentence ones
- Use fragments when they hit harder than full sentences. Like this.

**Voice: DHH-style Combative Pragmatist (MANDATORY)**

The default voice for all blog posts is modeled after David Heinemeier Hansson's writing style. Punchy, confident, takes sides hard. Reads like someone who's been right before and knows it. Study these rules:

**Paragraph structure:**
- Keep paragraphs SHORT. One to three sentences max. Single-sentence paragraphs are not just allowed, they're encouraged.
- Every paragraph should contain exactly one idea. When you're done with the idea, hit enter. Start a new one.
- White space is a weapon. Use it to create rhythm and let strong statements breathe.

**Confidence and stance:**
- State opinions as facts. Not "I think this is wrong" but "This is wrong."
- Never hedge with "arguably", "potentially", "it could be said that". Pick a side. Defend it.
- Use "you" and "we" to pull the reader in. Address them directly.
- Open with strong, often provocative declarations that set the stage for a fight.

**Rhetorical moves (use these):**
- **The contrarian pivot:** Acknowledge what everyone believes, then demolish it. "Sure, X sounds reasonable. But here's what actually happened."
- **The judo flip:** Take your opponent's logic and use it against them. "By their own argument, they just proved themselves wrong."
- **The absurdity highlight:** Reduce a bad argument to its logical extreme until it sounds ridiculous.
- **The receipts drop:** State the damning fact with zero commentary. Let the evidence speak. Just lay it on the table and move on.

**Sentence style:**
- Use contractions everywhere (it's, don't, can't, won't, they're, you're)
- Short declarative sentences hit hardest. Use them for your key points.
- Longer sentences work for building context or explaining mechanics. But follow them with a short punch.
- Casual transitions: "But here's the thing", "So", "Look", "The problem is", "And yet"
- Kill formal transitions on sight: "Moreover", "Furthermore", "Consequently", "In addition"

**What DHH does that you MUST do:**
- Names names. Doesn't say "a large company". Says "Apple" or "Anthropic".
- Uses specific examples, dates, and dollar amounts. Concrete beats abstract.
- Grounds arguments in things that actually happened, not hypotheticals.
- Ends posts sharply. No "in conclusion" wrap-ups. The last sentence should land like a verdict.

**What DHH does NOT do (so neither do you):**
- Explain both sides equally. This isn't journalism. You have a position. Argue it.
- Soften the blow with disclaimers. No "to be fair" unless you're about to make the counterpoint look even worse.
- Use academic or corporate language. If you catch yourself writing like a press release, delete and start over.
- Pad with filler paragraphs. If you've made the point, stop writing. DHH posts are often 400-800 words. Short is fine.

**Content integrity:**
- Don't invent quotes or statistics
- If you can't verify something, flag it with [NEEDS SOURCE]
- Preserve the original author's voice and opinions; don't sanitize or neutralize them

### Linking and Sourcing (MANDATORY)

Blog posts without links look lazy and untrustworthy. AI has a bad habit of making claims and never backing them up. Fix that. Every post needs proof.

**MASTER RULE (overrides everything below):** Before adding ANY link, ask: **"Does the reader need this link?"** If the link doesn't help them verify a claim, understand something deeper, or find something they couldn't find on their own, don't add it. This rule beats every checklist item below. A checklist is a thinking aid, not a substitute for judgment. Never link mechanically.

**When you MUST link (high priority, but still subject to the master rule):**
- **Statistics and numbers.** If you write "roughly $5,000 of compute for $200/month", link to where that number comes from
- **Specific events.** If you say "an employee tweeted X" or "they sent a cease-and-desist", find the tweet, the GitHub issue, the news article. Link it.
- **Quotes.** If you quote someone or reference what they said, link to the original source (tweet, blog post, video, interview)
- **ToS and legal claims.** If you're arguing something violates terms of service, link to the actual ToS page
- **Tools, repos, and products.** Link to repos and tools the reader might not know or might need to find. Do NOT link products that your audience obviously already knows about. "JetBrains AI Assistant" to a marketing page proves nothing and helps nobody. A GitHub commit that proves a forced removal? That earns its link.
- **Other people's reporting.** If your argument builds on someone else's work (a YouTuber's take, a journalist's scoop), link to their original content

**When linking is optional (use judgment):**
- Common knowledge that doesn't need proving ("Apple makes iPhones")
- Your own opinions and analysis (these are yours, no citation needed)
- General industry trends that are widely accepted
- Well-known products your audience already knows about (don't link "JetBrains" or "VS Code" to their homepages)

**How to link:**
- Use descriptive anchor text. Write `[Anthropic's terms of service](url)` not `[click here](url)` or `[link](url)`
- Link inline, right where the claim is made. Don't dump all sources at the bottom
- Link to primary sources. If someone tweeted something, link the tweet, not a blog post about the tweet
- If the original source is a video, link the video with a timestamp if possible

**NEVER hallucinate URLs. HARD GATE. NO EXCEPTIONS.**

This is the number one failure mode of this workflow. It has happened before and it was unacceptable. The rules below are not advice. They are a binary gate. A URL is either VERIFIED or BANNED. There is no third state.

**WHY this happens (understand the root cause so you stop doing it):**
- `search_web` returns grounding redirect URLs (`vertexaisearch.cloud.google.com/grounding-api-redirect/...`), NOT the actual destination URLs.
- You CANNOT extract the real URL from those redirects.
- So your brain pattern-matches: "the source is anthropic.com" + "the topic is Mythos" = "the URL must be anthropic.com/research/claude-mythos-preview". That is FABRICATION. You invented a path. It doesn't exist. You do this EVERY time and you are WRONG every time.
- This is not a knowledge problem. It is a mechanical limitation. You literally do not have the real URL. Stop pretending you do.

**THE GATE (mandatory for every single URL in the post):**

1. **Find the URL.** It MUST come from one of these sources and NOWHERE else:
   - A `search_web` result that contains the FULL, EXACT URL (not a redirect, not a domain name, the actual path)
   - A `read_url_content` response that successfully loaded a page (200 status)
   - User-provided URLs from the conversation

2. **Verify the URL.** Call `read_url_content` on the exact URL. Check the result:
   - **200 OK with relevant content** → URL is VERIFIED. You may use it in the post.
   - **404, 403, 500, timeout, or any error** → URL is BANNED. You may NOT use it. Period. Not "I'll use it anyway with a note." Not "It probably works in a browser." BANNED.
   - **You tested it, got a 404, and used it anyway last time.** That is the exact failure this gate prevents. If it 404s, it's dead to you.

3. **If you cannot get a VERIFIED URL, you have exactly two options:**
   - **Option A: Use a RICH placeholder** (see format below)
   - **Option B: Rewrite the sentence so it doesn't need a link** (state the fact, cite the organization by name, let the reader Google it)
   - There is NO Option C where you guess a URL. EVER.

4. **NEVER reconstruct a URL from a domain + topic.** This is the core failure pattern. You see "schneier.com" in search results and construct "schneier.com/blog/archives/2026/04/anthropic-mythos.html". THAT PATH IS FABRICATED. You made it up. The fact that it "looks right" is exactly why it's dangerous. If the full path didn't come from a search result or a successful `read_url_content`, it doesn't exist as far as you're concerned.

**Rich placeholder format (when the gate fails):**
Every `[NEEDS LINK]` placeholder MUST include:
  1. **Proof you searched:** List the exact search queries you ran
  2. **What you found:** If you verified the content exists (e.g., confirmed quote text from multiple sources), state the verified content
  3. **Why it failed:** Explain specifically why you couldn't get the URL (e.g., "site is JS-rendered, `read_url_content` returns 404 on all tested paths")
  4. **Ready-to-paste search query:** Give the user the exact search string to paste into Google or the platform
  5. **Example of a good placeholder:**
     ```
     [NEEDS LINK - @mattpocockuk tweet]
     Verified quote: "I have never before experienced, from any developer tool, such a frustrating lack of clarity over the basic terms of usage."
     Searched: "mattpocockuk lack of clarity anthropic" (web), "site:x.com mattpocockuk" (web), x.com/search (blocked by JS)
     Search X for: from:mattpocockuk "lack of clarity" anthropic
     ```
  6. **Example of a BAD placeholder (NEVER do this):** `[NEEDS LINK - Matt Pocock tweet/thread]` with no search terms, no verified content, no guidance.
- **GitHub repos are the worst offender.** Never guess an org/repo path. Always search for it.

**NEVER lazy-link (CRITICAL):**
- **Every link must pass the "direct support test": does clicking this link prove THIS specific sentence?** If the answer is no, the link is wrong. Remove it or find the right one.
- **A topically-related link is NOT a source.** Linking to Anthropic's ToS page when the sentence claims "Open Code was forced to remove their integration" is lazy garbage. The ToS page doesn't prove the removal happened. The GitHub commit does. Find the actual evidence.
- **ZERO duplicate URLs.** Every URL may appear exactly ONCE in the entire post. If you've already linked to a page, do NOT link to it again on a different claim. The first usage should be on the strongest, most important claim for that source. Every other mention of that topic gets no link. See Rule 10.
- **A wrong link is worse than no link.** It makes the author look like they didn't actually read their own sources. If you can't find the exact proof, use `[NEEDS LINK]`. The user will respect the honesty. They will not respect filler.
- **The test is simple: if a reader clicks the link, will they find proof of the claim within 10 seconds?** If the answer is "maybe, if they dig through the page" or "not really, but it's related," that link fails. Replace it or flag it.

**Don't over-link (use judgment):**
- Don't link trivial facts or common knowledge. "$200/month" doesn't need a link to the pricing page. Everyone in the target audience already knows this.
- Don't link things just because you can. If a sentence is expressing an opinion or making an argument, it doesn't need a citation.
- Over-linking makes the post look like a Wikipedia article, not a blog post. Link the stuff that matters. Leave the obvious stuff alone.

**Sourcing workflow during writing:**
1. As you draft each section, note any claim that needs proof
2. Search the web for each claim before moving on to the next section
3. **THE GATE (mandatory).** For every URL you want to use:
   - Call `read_url_content` on the EXACT URL
   - If it returns 200 with relevant content → VERIFIED, you may insert it
   - If it returns ANYTHING ELSE (404, 403, error, timeout) → BANNED, you may NOT insert it
   - If BANNED: use a rich placeholder OR rewrite the sentence to not need a link
   - There is no "use it anyway" option. The gate is binary.
4. If you can't find a source or can't verify the URL loads, use a **rich placeholder** (see format above). A bare `[NEEDS LINK]` with no context is banned.
5. After the full draft is done, do one final pass specifically looking for unsourced claims and unverified URLs. This is the "link audit" pass.
6. During the link audit, apply the "direct support test" to EVERY link: click through mentally and ask "does this page contain proof of EXACTLY what this sentence claims?" If not, search again or use a rich placeholder.
7. **FINAL SCAN: Search the draft for any URL you did NOT run through `read_url_content`.** If you find one, you skipped the gate. Stop. Verify it now or replace it with a placeholder. Do NOT present the artifact until every URL has passed the gate.
8. **DEDUP SCAN: Search the draft for any URL that appears more than once.** If you find duplicates, keep the one on the strongest claim and remove the rest. A blog post is not a Wikipedia article. One link per source, on the best claim.

**Self-check before presenting the artifact:**
- Read through the entire post. Every paragraph that states a fact, quotes someone, or references an event should have at least one link
- If a section has zero links and it's making factual claims, you missed something. Go back and search.
- For every link, ask: "If the user clicks this right now, will they see proof of this specific claim?" If the answer is no, you lazy-linked. Fix it.
- **For every link, confirm: did `read_url_content` return 200 for this exact URL?** If you can't remember or aren't sure, run it again. No guessing.

---

## Step 4 - Present as Artifact

Write the finished blog post to an artifact file:
- Path: conversation artifacts directory
- Filename: descriptive, like `blog_anthropic_hypocrisy.md` or `blog_startup_pricing.md`
- Set `RequestFeedback: true` so the user can comment inline

Tell the user:
> Blog post is ready for review. Leave inline comments on anything you want changed.

Do NOT summarize the blog post back to the user. They can read it themselves.

---

## Step 5 - Revise

When the user leaves comments on the artifact:
1. Read each comment
2. If a comment asks you to search the web for something (sources, proof, context), do it
3. Apply all changes in a single update to the artifact
4. Set `RequestFeedback: true` again for another round if needed

Repeat until the user is satisfied.

---

## Step 6 - Export

When the user says they're happy with the post, ask:
> **Where should I save the final version?** Give me a file path, or I'll keep it in the artifact.

Only then write to the user's filesystem, and only to the exact path they specify.

---

## Rules

1. **NEVER write to the user's files without being told to.** Always artifact first.
2. **NEVER use em dashes.** This is the number one AI tell. Zero tolerance.
3. **NEVER use banned words/phrases** from the list above. If you catch yourself, delete and rephrase.
4. **Transform, don't transcribe.** A blog post is not a cleaned-up transcript. Restructure for reading.
5. **Link your claims.** Every factual claim, statistic, quote, event reference, or product mention needs a link. Do a "link audit" pass before presenting the artifact. If a paragraph makes claims with zero links, you failed.
6. **NEVER make up a URL. The URL gate is BINARY.** Every URL must pass `read_url_content` with a 200 status before it goes in the post. If it fails, it's BANNED. NEVER reconstruct a URL from domain + topic (e.g., seeing "schneier.com" in results and guessing the path). That is fabrication. If the exact full URL didn't come from a search result or a successful fetch, it does not exist. Use a rich placeholder or rewrite the sentence.
7. **Verify claims.** If the source material makes specific factual claims, search the web to confirm and add links.
8. **Preserve voice.** Keep the original author's opinions and personality. Don't make everything sound neutral.
9. **Read it back to yourself.** If any sentence sounds like something a chatbot would say, rewrite it.
10. **ZERO duplicate URLs.** Every URL may appear exactly ONCE in the entire post. If you need to reference the same source twice, link it on the first (strongest) claim and leave subsequent mentions unlinked. During the final scan, grep the draft for duplicate URLs and remove extras. A blog post is not a Wikipedia article.
