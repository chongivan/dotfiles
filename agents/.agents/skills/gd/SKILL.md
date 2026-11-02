---
name: gd
description: Show git status and diff, scan changed files for secrets, then propose separate atomic commits in logical order. Use when the user invokes /gd, asks for git diff review, wants a commit plan, or asks to commit staged, unstaged, or untracked changes.
---

# Git Diff Commit Planner

Review a repository's current changes and propose atomic commits. If the user provides a path, scope every command and every proposed commit to that path only.

## Codex Adaptation Notes

This skill is converted from the Antigravity `gd` workflow. Preserve the original workflow closely, with only these Codex-specific adjustments:

- Ignore Antigravity-only markers such as `// turbo-all`.
- Do not perform the Antigravity model-switch step. Codex model switching is controlled by the user/app, not this skill.
- Use local search commands such as `rg` or `git grep` for the security audit instead of Antigravity `grep_search`.
- In final summaries, use clickable Markdown links for GitHub/GitLab commit hashes when a remote URL is available.

## Step 1 - Gather Changes

1. Run `git status --short --untracked-files=all [path]`.
2. Run `git diff --stat [path]`.
3. Run `git diff [path]` for unstaged tracked changes.
4. Run `git diff --cached [path]` when staged changes exist.
5. For untracked files, inspect enough content or filenames to describe what they are. Untracked files are equally part of the commit plan.

Verification gate: before security scanning or planning, list every file from `git status` as the master checklist, including modified, staged, deleted, renamed, and untracked files. Every file in this checklist must appear in exactly one proposed commit. Do not include files outside `git status`.

## Step 2 - Security Audit

This is a hard gate. If likely secrets are found, stop. Do not proceed to commit planning. Never show the secret value; show only file, line, and pattern type.

Scan all changed files for these patterns:

- Secret token patterns: `AKIA`, `AIza`, `sk-[A-Za-z0-9]{20}`, `ghp_`, `github_pat_`, `sk-proj`, `BEGIN.*PRIVATE KEY`
- Hardcoded credentials: `(password|passwd|secret|api_key|access_key|client_secret)\s*[:=]\s*["']`
- Sensitive filenames among untracked or changed files: `.env`, `.pem`, `.key`, `.p12`, `.credentials`, `id_rsa`, `client_secret`

Run independent scans in parallel when possible. Prefer scanning changed files directly with `rg` or `git grep`; do not pipe a giant `git diff` into grep.

If any check returns matches, report:

```text
SECRETS DETECTED - BLOCKING COMMIT

| Check | Finding |
|-------|---------|
| Secret patterns | Found: [file:line - pattern type, NOT value] |
| Hardcoded credentials | Found: [file:line - variable name only] |
| Sensitive files | Found: [filename] |

DO NOT COMMIT. Recommended actions:
1. Remove the secret from the code
2. Use environment variables or a secret manager instead
3. Add the file to .gitignore if it should never be tracked
4. If already committed elsewhere, revoke/rotate the credential immediately
```

If clean, state exactly:

```text
Security audit: passed (no secrets detected)
```

## Step 3 - Review Conversation Context

Before grouping changes, review the conversation context to understand:

- What tasks were performed and in what order
- Which files are logically related
- What the intent behind each change was

## Step 4 - Group Into Atomic Commits

Read every line of the relevant diff output. Group all changes into separate atomic commits where each commit:

- represents one logical unit of work, such as one feature, fix, refactor, docs update, or config change
- leaves the repo in a coherent state
- does not mix unrelated concerns
- includes every file from the verification checklist exactly once

Do not drop untracked files. Do not include files that are not in `git status`.

Commit ordering rules, first to last:

1. Config / infra: `.gitignore`, CI, build config, dependency changes
2. Schema / migrations: database changes that other code depends on
3. Core logic / features: main code changes
4. Tests: test additions or modifications
5. Docs: documentation, implementation notes, audits
6. Style / cleanup: formatting, linting, dead code removal

Within the same priority level, order by dependency: if commit B depends on commit A's files, A goes first.

## Commit Message Rules

Use Conventional Commits:

- lowercase after the type, for example `feat: add...`, not `feat: Add...`
- imperative mood, for example `add`, not `added`
- no period at the end
- keep under 72 characters
- scope is optional but helpful, for example `feat(auth): add session refresh`
- use exactly one `-m` flag with a single-line message

Common types:

- `feat:` new feature
- `fix:` bug fix
- `docs:` documentation only
- `style:` formatting, no code change
- `refactor:` code restructuring
- `chore:` maintenance tasks such as gitignore, deps, config
- `wip:` work in progress, only when the user explicitly asks
- `db:` database schema or migration changes

## Step 5 - Present The Commit Plan

First state the total count as `N commits:`. Then present each commit in order, separated by horizontal rules, using this shape:

```text
N commits:

---

Commit 1 of N - <type>: <one-line message>

Files:
- <file>

Command:
git add <file1> <file2> && git commit -m "<type>: <message>"

---

Commit 2 of N - <type>: <one-line message>
...
```

Ask: `Commit all N? Or edit the plan first?`

If the user confirms with `yes`, `ok`, `commit`, or similar, execute all commits sequentially. If the user says `commit and push` or similar, execute all commits and proceed to push without asking again.

## Step 6 - Push And Summary Table

After all commits succeed, ask `Push to origin? (y/n)` unless the user already asked to push.

Post-push reporting is a mandatory pause point. Before any final answer after a push:

1. Run `git remote get-url origin`.
2. Run `git log --format='%h%x09%s' -N`, where `N` is the number of commits created.
3. Get the pushed range from the successful `git push` output.
4. Run `git status --short --untracked-files=all`.
5. Render the concise summary table below before saying the task is done.

After committing, or after pushing if requested, show a concise summary table:

```text
# If commit only:
N commits

# If commit + push:
N commits pushed - <old>..<new> <local-branch> -> <remote-branch>

| # | Hash | Commit | Files |
|---|------|--------|-------|
| 1 | [a47ae9e](https://github.com/Org/repo/commit/a47ae9e) | docs: restructure notes | 2 |
```

Summary table rules:

- Hash: use the short hash, linked to the commit on GitHub/GitLab when possible.
- Commit: full single-line commit message.
- Files: number of files changed in that commit.
- Push range: include the `old..new` range from `git push` output in the header when pushed.

To build commit links:

1. Run `git remote get-url origin`.
2. Convert SSH remotes like `git@github.com:Org/repo.git` to `https://github.com/Org/repo`.
3. Convert HTTPS remotes ending in `.git` by removing `.git`.
4. For GitHub/GitLab, link as `[short_hash](https://host/Org/repo/commit/short_hash)`.
5. If the remote cannot be converted confidently, show the plain hash.

## Final Checks

After commit/push, run `git status --short --untracked-files=all` and mention whether the working tree is clean. If files remain, briefly list them.
