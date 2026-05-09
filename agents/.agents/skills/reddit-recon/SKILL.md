---
name: reddit-recon
description: >
  Scout relevant subreddits for a topic, study their culture and rules, and prepare a posting strategy — AI-driven reconnaissance before your first post
---

# reddit-recon

Converted from Antigravity global workflow `reddit-recon.md`. Follow these instructions when the user invokes /reddit-recon or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.


## Phase 0 — Self-Update (recursive)

<!-- Last verified: 2026-03-28 -->

Ask the user:
> **Run self-update?** I can search the web for the latest Reddit posting best practices, subreddit discovery methods, and self-improvement patterns before proceeding. **(y/n)**

If **no**, skip to Step 1. If **yes**:

1. Run these web searches (limit to 3 for speed):
   - `"Reddit subreddit discovery best practices [CURRENT_YEAR]"`
   - `"Reddit posting culture rules analysis methods [CURRENT_YEAR]"`
   - `"self-improving AI workflow self-update best practices [CURRENT_YEAR]"` ← meta-search

2. Compare findings against the instructions below:
   - If a new discovery method is found → update the relevant step
   - If Reddit has changed its rules, CQS system, or spam filters → update accordingly
   - If a better self-update pattern is found → update **this Phase 0 section itself**
   - **Scope guardrail**: Update content sections and this self-update section. **Never modify the workflow's core steps, flow, or logic.**
   - Report: `🔄 Self-Update: [X methods checked, Y updated] | Meta: [self-update pattern checked] | Last verified: [DATE]`

3. If web search returns nothing useful, report `🔄 Self-Update: checked, no changes found` and proceed.

---

## Step 1 — Understand the Mission

Ask the user:

> **What's your posting purpose?** Tell me:
> 1. **What** are you posting about? (project, question, discussion, content, etc.)
> 2. **Why** are you posting? (get feedback, promote something, find collaborators, build reputation, etc.)
> 3. **Who** is your target audience? (developers, hobbyists, beginners, specific tech stack users, etc.)
> 4. **Do you already know any relevant subreddits?** (list them if so)

Parse the user's answers to extract:
- **Topic keywords**: 3-5 core terms describing the subject
- **Audience keywords**: terms describing the ideal reader
- **Intent**: feedback, promotion, discussion, recruiting, etc.
- **Known subs**: any subreddits the user already has in mind (these become "seed subs")

Confirm your understanding with the user before proceeding:

```
🎯 Mission Brief:
- Topic: [summary]
- Intent: [what you want to achieve]
- Audience: [who you're targeting]
- Seed subs: [any known subs, or "none — full discovery needed"]
```

---

## Step 2 — Scout Relevant Subreddits

This is the core discovery phase. Use **multiple search strategies** in parallel to build a comprehensive subreddit map.

### 2.1 — Direct Topic Search
Run 3-5 web searches using the topic keywords:
```
"[TOPIC] subreddit Reddit [CURRENT_YEAR]"
"[TOPIC] best subreddits community Reddit"
"[TOPIC] reddit.com/r/ site:reddit.com"
"where to post about [TOPIC] Reddit [CURRENT_YEAR]"
```

### 2.2 — Audience-Based Search
Search for where the target audience hangs out:
```
"[AUDIENCE] subreddits community Reddit [CURRENT_YEAR]"
"[AUDIENCE] Reddit community recommendations"
```

### 2.3 — Pain-Point / Problem Search
Search for the problem the post solves:
```
"[PROBLEM/PAIN POINT]" site:reddit.com
"how do you" OR "what do you use for" [TOPIC] site:reddit.com
```
Note which subreddits host these discussions — those are high-relevance targets.

### 2.4 — Seed Sub Expansion (if user provided seed subs)
For each known subreddit, search for:
```
"subreddits similar to r/[SEED_SUB]"
"r/[SEED_SUB] related communities"
```
Also mention: check the sidebar of each seed sub for "Related Subreddits" links.

### 2.5 — Tool-Assisted Discovery
Suggest the user can optionally verify/expand results using:
- **Anvaka's Map of Reddit** → https://anvaka.github.io/map-of-reddit/ (visual overlap map, free)
- **NicheProwler** → https://nicheprowler.com (subreddit finder by keyword, free tier)
- **r/findareddit** → post a request for community recommendations

### 2.6 — Compile the Subreddit Map

Present findings as a ranked table:

```
📍 Subreddit Map — [TOPIC]

| # | Subreddit | Members | Relevance | Fit Score | Notes |
|---|-----------|---------|-----------|-----------|-------|
| 1 | r/[name]  | ~XXk    | [why relevant] | ⭐⭐⭐⭐⭐ | [key observation] |
| 2 | r/[name]  | ~XXk    | [why relevant] | ⭐⭐⭐⭐  | [key observation] |
| ...
```

**Fit Score criteria:**
- ⭐⭐⭐⭐⭐ = Perfect match: active, right audience, allows this type of post
- ⭐⭐⭐⭐ = Strong match: good audience, may have restrictions to navigate
- ⭐⭐⭐ = Decent match: relevant but large/noisy or strict rules
- ⭐⭐ = Marginal: only tangentially related
- ⭐ = Long shot: might work with heavy tailoring

**Categorize subs into three tiers:**
- 🏆 **Primary targets** (post here first — best fit, highest engagement potential)
- 🥈 **Secondary targets** (post here after primaries, tailor content for each)
- 👀 **Watch list** (lurk and comment here to build presence, post later)

Ask the user: **"Does this map look right? Any subs to add or remove?"**

---

## Step 3 — Deep Recon on Primary Targets

For each **primary target subreddit** (and optionally secondaries), perform a cultural deep-dive by searching for and analyzing:

### 3.1 — Rules & Governance
Search for: `r/[SUBNAME] rules posting guidelines self-promotion [CURRENT_YEAR]`
Check:
- [ ] Sidebar rules (new Reddit AND old.reddit.com)
- [ ] Wiki/FAQ existence
- [ ] Pinned posts / megathreads
- [ ] Required post flair
- [ ] Self-promotion policy
- [ ] Minimum karma / account age requirements
- [ ] Dedicated "showcase" or "feedback" threads

### 3.2 — Cultural Analysis
Search for: `r/[SUBNAME] top posts what kind of content [CURRENT_YEAR]`
Analyze:
- [ ] Top posts (All Time) — what format/tone/titles dominate?
- [ ] Top posts (Past Month) — what's currently trending?
- [ ] Comment-to-upvote ratio — discussion-heavy or consumption hub?
- [ ] Dominant post format — text / link / image / video?
- [ ] Tone — formal / casual / sarcastic / technical / meme-heavy?
- [ ] Emoji usage — accepted or frowned upon?
- [ ] Any "showcase day" restrictions?

### 3.3 — Community Health
- [ ] How frequently are new posts made? (daily = active, weekly = slow)
- [ ] Are moderators responsive and active?
- [ ] Are there power users who shape the culture?
- [ ] Any recent drama or rule changes?

Present the recon for each sub:

```
🔍 Recon Report: r/[SUBNAME]

📋 Rules Snapshot:
- Self-promo: [allowed / restricted / banned / showcase threads only]
- Flair required: [yes/no — which ones]
- Min karma/age: [if found]
- Special rules: [anything noteworthy]

🎨 Culture Snapshot:
- Vibe: [e.g., "technical, helpful, no-nonsense"]
- Top format: [e.g., "text posts with code snippets"]
- Title style: [e.g., "descriptive, specific, no clickbait"]
- Engagement: [e.g., "high comment-to-upvote ratio, discussion-heavy"]

⚠️ Watch Out For:
- [specific pitfall 1]
- [specific pitfall 2]

✅ Recommended Approach:
- Post type: [text / link / image]
- Title formula: [specific suggestion matching this sub's style]
- When to post: [if timing data found]
```

---

## Step 4 — Account Health Check

Remind the user to verify their account is ready:

```
🏥 Account Health Checklist:
- [ ] Email verified
- [ ] Check CQS tier at r/WhatIsMyCQS (aim for Moderate or above)
- [ ] Sufficient karma for target subs (comment 10+ times first if low)
- [ ] No recent bans or warnings
- [ ] Post history doesn't look like a spam/promo-only account
```

If the user's account is new or low-karma, provide a **credibility-building plan**:
1. Identify 3-5 threads in each primary sub where they can leave helpful comments
2. Suggest the 10:1 rule: 10 genuine comments before 1 post
3. Recommend sorting by "New" or "Rising" for maximum comment visibility

---

## Step 5 — Craft the Posting Strategy

Based on all recon data, generate a tailored posting plan:

```
📝 Posting Strategy

🏆 PRIMARY: r/[sub1]
- Post type: [text / link / image]
- Suggested title: "[specific title matching this sub's style]"
- Key angle: [what to emphasize for this audience]
- Timing: [best day/time if known]
- Prep needed: [e.g., "leave 5 helpful comments first"]

🥈 SECONDARY: r/[sub2]
- Post type: [adjust for this sub's culture]
- Suggested title: "[different angle for this audience]"
- Key angle: [what to emphasize differently]
- Timing: [stagger 2-4 hours after primary]

📋 Universal Rules:
- DON'T copy-paste the same post everywhere — tailor each one
- DO engage with every comment on your posts
- DON'T post to all subs within minutes — space them out
- DO be transparent that you're the creator (if applicable)
- DON'T use clickbait titles — be specific and value-driven
```

### Post Body Template (if applicable)
If the user is sharing a project, provide a filled-in template:

```markdown
[Problem statement — 1-2 sentences about the pain point]

I built **[Project Name]** to solve this. Here's what it does:
- [Feature 1: benefit]
- [Feature 2: benefit]

**Why I built it:** [2-3 sentence personal story]

[Demo: GIF, screenshot, or video link]

**Tech stack:** [brief mention]

Code is open source: [GitHub link]

I'd love feedback — especially on [specific aspect]. What would you do differently?
```

---

## Step 6 — Summary & Next Steps

Present the final brief:

```
🎯 Reddit Recon Complete — Summary

📍 Subreddits identified: [X total]
  🏆 Primary: [list]
  🥈 Secondary: [list]
  👀 Watch list: [list]

🔍 Deep recon completed: [X subs analyzed]

📝 Posting strategy: Ready
  - Post to [primary sub] first
  - Then [secondary sub] after [X] hours
  - [any other sequencing]

🏥 Account health: [ready / needs prep]

📋 Next steps:
1. [First action — e.g., "Leave 5 comments in r/sub1 this week"]
2. [Second action — e.g., "Post to r/sub1 on Monday morning EST"]
3. [Third action — e.g., "Post tailored version to r/sub2 Monday evening"]
4. Engage with all comments within first 2 hours
```

Ask: **"Ready to execute, or want to adjust anything?"**

---

## Rules

1. **Always ask the user's purpose first** — never assume what they're posting about
2. **Always use web searches** to discover and analyze subreddits — don't rely on stale knowledge
3. **Never recommend posting without recon** — at minimum, check rules and culture
4. **Tailor advice to each sub** — generic advice is useless; be specific per community
5. **Be honest about gaps** — if a sub's rules are unclear, say so
6. **Respect the user's time** — if they already know their subs, skip discovery and go straight to deep recon (Step 3)
7. **Always include the self-promotion warning** — Reddit's #1 killer of new posts
