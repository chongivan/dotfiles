---
name: web
description: >
  Search the web to find the best, most accurate answers for any question — auto-searches coding and UI/UX best practices
---

# web

Converted from Antigravity global workflow `web.md`. Follow these instructions when the user invokes /web or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.


// turbo-all

## Instructions

When the user invokes `/web`, you MUST use the `search_web` tool for EVERY question or topic — **NO EXCEPTIONS**. Do not rely on your training data alone. Always search first, then synthesize. **Always check the current system time for the year** — never assume. Include the year in all search queries to get the most up-to-date results.

### Step 1 — Classify and understand the question

Parse the user's question or topic. Identify the key terms, intent, and **category**:

- **Coding** — implementation, architecture, libraries, frameworks, DevOps, APIs, database design
- **UI/UX** — design patterns, accessibility, user flows, visual design, interaction design, responsive layout
- **General** — pricing, comparisons, research, tooling, infrastructure, services

This classification determines which bonus searches to run in Step 2.

### Step 2 — Search the web (MANDATORY)

- Run **at least 5 web searches** with different query angles to get comprehensive coverage
- **Always append the current year** (from system time) to every search query for freshness
- **If Coding:** add a bonus search for `"[topic] best practices [year]"` targeting official docs and reputable engineering blogs
- **If UI/UX:** add a bonus search for `"[topic] UI UX best practices [year]"` targeting design systems (Material, HIG, etc.)
- If the topic is technical (pricing, features, comparisons), search for the **official source** (e.g., docs, pricing pages) AND community/third-party perspectives
- If results are insufficient, search again with refined queries
- **You must ALWAYS search. Never skip this step. Even if you think you already know the answer.**

### Step 3 — Synthesize and present

- Cite your sources clearly
- Use tables for comparisons, pricing, and feature lists
- Use bullet points for key takeaways
- Distinguish between **facts** (from sources) and **opinions/analysis** (your interpretation)
- If sources conflict, note the discrepancy and present both sides
- Include dates of information where relevant (pricing and features change over time)

### Rules

1. **Always search the web.** This is the entire point of this workflow.
2. **Always include the current year** in search queries — check system time, never hardcode or assume the year
3. **Prefer official sources** (docs, pricing pages, announcements) over blog posts
4. **Auto-search best practices** when the question involves coding or UI/UX — this is mandatory, not optional
5. **Include dates** on all pricing, features, and best practice recommendations
6. **Be honest about uncertainty** — if web results are unclear, say so
7. **No hallucinating numbers** — if you can't find a specific price or stat, say "not found" rather than guessing
8. **Always verify package versions** — when recommending or specifying packages/libraries, search the official registry (pub.dev, npmjs.com, pypi.org, crates.io, etc.) for the **latest stable version**. Never use version numbers from training data. In plan docs, prefer install commands (`flutter pub add X`, `npm install X@latest`) over hardcoded version strings
