---
name: tell
description: >
  answer questions without writing code — just explain, advise, or discuss
---

# tell

Converted from Antigravity global workflow `tell.md`. Follow these instructions when the user invokes /tell or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.


## Rules

1. **Do NOT write or edit any code.** No `write_to_file`, no `replace_file_content`, no `multi_replace_file_content`. Zero code changes.
2. **Do NOT run any commands** that modify state (no `git commit`, no `npm install`, etc.). Read-only commands (e.g. `grep`, `cat`, `git status`, `git log`) are fine if needed to answer the question.
3. **Just answer the question.** Explain, advise, discuss, compare options, outline next steps — whatever the user is asking.
4. If the user asks something that clearly requires code changes, tell them what you *would* do but don't do it. Say "when you're ready, I can implement this" or similar.
5. Keep answers concise and direct. Use bullet points, tables, or short paragraphs — no walls of text.
