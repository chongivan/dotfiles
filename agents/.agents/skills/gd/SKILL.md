---
name: gd
description: Show git status and diff, scan changed files for secrets, then propose separate atomic commits in logical order. Use when the user invokes /gd, asks for git diff review, wants a commit plan, or asks to commit staged, unstaged, or untracked changes.
---

# Git Diff Commit Planner

Review a repository's current changes and propose atomic commits. If the user provides a path, scope every command and every proposed commit to that path only.

## Gather Changes

1. Run `git status --short --untracked-files=all [path]`.
2. Run `git diff --stat [path]`.
3. Run `git diff [path]` for unstaged tracked changes.
4. Run `git diff --cached [path]` when staged changes exist.
5. For untracked files, inspect enough content or filenames to describe what they are.

Before planning commits, list every changed file from `git status` as the master checklist. Every listed file must appear in exactly one proposed commit. Do not include files outside `git status`.

## Security Gate

Scan all changed files before proposing commits. If any likely secret is found, stop and alert the user. Never show the secret value; show file, line, and pattern type only.

Check for:

- Secret token patterns: `AKIA`, `AIza`, `sk-[A-Za-z0-9]{20}`, `ghp_`, `github_pat_`, `sk-proj`, `BEGIN.*PRIVATE KEY`
- Hardcoded credentials: `(password|passwd|secret|api_key|access_key|client_secret)\s*[:=]\s*["']`
- Sensitive filenames: `.env`, `.pem`, `.key`, `.p12`, `.credentials`, `id_rsa`, `client_secret`

If clean, state: `Security audit: passed (no secrets detected)`.

## Build Commit Plan

Review the conversation context and every diff. Group changes so each commit:

- represents one logical unit of work
- leaves the repo in a coherent state
- does not mix unrelated concerns
- includes every file from the master checklist exactly once

Commit order:

1. Config / infra
2. Schema / migrations
3. Core logic / features
4. Tests
5. Docs
6. Style / cleanup

Use Conventional Commit messages. Lowercase after the type, imperative mood, no period, one `-m` flag, under 72 characters.

## Present Plan

Show:

```text
N commits:

---

Commit 1 of N - <type>: <message>

Files:
- <file>

Command:
git add <files> && git commit -m "<type>: <message>"
```

Ask whether to commit or edit the plan. If the user says to commit and push, commit sequentially and then push.

## After Commit

After committing, show a concise table with hash, commit message, and file count. If pushed, include the pushed range.
