---
name: test
description: >
  audit test coverage, write missing tests, or run existing tests
---

# test

Converted from Antigravity global workflow `test.md`. Follow these instructions when the user invokes /test or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.


## Overview

This workflow analyzes the project's test coverage, identifies gaps, and gives the user a choice of what to do. It always starts with best-practice research via `/web` to ensure tests follow current standards.

## Step 0 — Research best practices (MANDATORY)

Before doing ANYTHING, use `/web` to search for:
- `"[framework] [runtime] testing best practices [current year]"` (e.g., "Hono Cloudflare Workers Vitest testing best practices 2026")
- `"[framework] test patterns [current year]"` (e.g., "Vitest D1 R2 integration test patterns 2026")

Use the findings to inform what tests should exist and how they should be written.

## Step 1 — Scan the project

1. Identify the project's tech stack (framework, runtime, test framework, etc.)
2. Find existing test files: `find . -type f -name "*.test.*" -o -name "*.spec.*" | sort`
3. Find the test config (e.g., `vitest.config.ts`, `jest.config.ts`, etc.)
4. Read `package.json` for test scripts and test-related dependencies
5. If no test framework is installed, note this as a gap

## Step 2 — Audit existing tests

For each test file found:
- Count test cases (`it(` / `test(`)
- Note what they cover (which routes, functions, or modules)
- Check if they actually run: `npm test` or equivalent

For each source file (`src/**/*.ts`):
- Check if a corresponding test file exists
- Identify exported functions/routes that have NO test coverage

## Step 3 — Present choices to the user

Present the audit findings and give the user **two clear choices**:

---

### 📊 Test Coverage Audit

**Stack:** [e.g., Hono + Cloudflare Workers + Vitest]
**Test files:** N found
**Source files:** M total, X with tests, Y without tests

#### What's tested
| File | Tests | Coverage |
|---|---|---|
| `src/routes/uploads.ts` | `uploads.test.ts` (5 tests) | Photo upload, voice upload, validation |

#### What's NOT tested
| File | What needs tests |
|---|---|
| `src/lib/file-validation.ts` | Magic byte checking, MIME validation, size limits |
| `src/routes/uploads.ts` | Error cases, edge cases |
| `src/index.ts` | Health check, 404 handling |

---

### Choose an option:

**Option 1 — Write missing tests**
> I'll write tests for the files listed above. You review and approve before they're saved.

**Option 2 — Run existing tests**
> I'll run the test suite and show you the results. If there are failures, I'll help fix them.

---

> [!IMPORTANT]
> Always wait for the user to pick an option. Do NOT proceed with both.

## Step 4a — Write missing tests (if Option 1)

1. For each untested file, write comprehensive tests covering:
   - **Happy path** — normal expected usage
   - **Edge cases** — empty inputs, boundary values, large files
   - **Error cases** — invalid inputs, missing fields, auth failures
   - **Integration** — routes with mocked bindings (D1, R2, KV, etc.)

2. Follow these conventions:
   - Use `describe` blocks grouped by function/route
   - Use clear test names: `it('should reject files larger than 10MB')`
   - Mock external bindings, don't rely on real infrastructure
   - Each test should be independent (no shared state between tests)

3. If no test framework is installed yet, install and configure it first:
   - For Cloudflare Workers: `vitest` + `@cloudflare/vitest-pool-workers`
   - Create `vitest.config.ts` with Workers pool config
   - Add `"test": "vitest"` to `package.json` scripts

4. Show the user what tests were written and ask for approval

## Step 4b — Run existing tests (if Option 2)

1. Run the test suite: `npm test` (or `npx vitest run`)
2. Present results clearly:
   - ✅ Passing tests
   - ❌ Failing tests (with error messages)
   - ⚠️ Skipped tests
3. If there are failures, offer to fix them

## Step 5 — Update docs (ALWAYS do this after Step 4a or 4b)

After tests are written or run, update the project documentation:

### 5a — Update phase table

Find the phase doc (e.g., `docs/01_phases/phase-1-mvp.md`) and update the **Tests** column:
- No test files exist for this feature → `—`
- All tests pass → `✅ N pass` (where N is the total number of passing tests)
- Some tests fail → `❌ X/N fail` (where X is failing, N is total)

### 5b — Update plan doc (optional but recommended)

If the relevant plan doc (e.g., `docs/02_plans/002-r2-storage.md`) doesn't already have a `## Test Summary` section, add one at the end (before Tasks). Format:

```
## Test Summary

| Test File | Tests | What's covered |
|---|---|---|
| `test/file-validation.test.ts` | 31 pass | MIME allowlist, magic bytes, size limits |
| `test/routes.test.ts` | 14 pass | Upload photo/voice, serve, validation, D1 metadata |

**Last run:** YYYY-MM-DD — ✅ All N tests pass
```
