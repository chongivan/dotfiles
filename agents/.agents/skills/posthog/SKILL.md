---
name: posthog
description: Use the official PostHog CLI to query analytics, investigate funnels, manage dashboards, or set up tracking. Invoke with /posthog or $posthog; use the active project's context.
---

# PostHog

Use the official `posthog-cli`, preferring CLI capability first and minimal context consumption second. Do not add MCP alongside it unless a concrete required operation is unavailable through the CLI.

## Short invocation

- `/posthog` with a clear analytics task already in the conversation: carry out that task.
- `/posthog` without a task: verify the CLI and project connection, then give a short read-only summary of the last seven complete days versus the preceding seven: measured visitors, key funnel losses and confirmed first purchases, where those events exist. State the reporting timezone. Do not invent metrics or assume collection is installed.
- If not authenticated or the project is ambiguous, report the one missing setup step. Never silently query or modify a different project. Infer the project from repository documentation and existing non-secret configuration where possible.

## Installation and credentials

The executable is installed independently of this skill. On Ivan's Mac it is installed globally with npm under the mise-managed Node runtime. The runtime used at setup is `~/.local/share/mise/installs/node/24.13.1/bin`; resolve the active installation rather than assuming this version never changes.

Check `command -v posthog-cli` and `posthog-cli --version`. If PATH lookup fails, resolve the mise-managed Node/npm runtime and its global prefix before declaring it missing. Do not reinstall on every invocation. If installation or an update is requested, use `npm install -g @posthog/cli@latest` with the active runtime. Homebrew is an official alternative, but its installation was blocked by outdated Apple Command Line Tools on this Mac. Do not install a second copy or upgrade Apple tools just to run PostHog.

Use `posthog-cli login --help` before starting requested authentication. Login stores credentials in `~/.posthog/credentials.json`. Never print that file, copy credentials into the skill, commit them, or request pasted secrets in chat. Environment-based authentication is also supported; do not dump environment variables. Check help for region/project selection rather than assuming the US region.

## Discover only the needed tools

Use the installed CLI's help as the authority for exact syntax. Starting points documented by PostHog:

```sh
posthog-cli api search funnel
posthog-cli api info TOOL_NAME
posthog-cli api schema TOOL_NAME FIELD_PATH
posthog-cli api call --json TOOL_NAME 'JSON_ARGUMENTS'
```

Search the specific task, inspect its schema and execute it. Never guess tool names or argument shapes. Read `posthog-cli api --agent-help` once if the command model is unclear; do not repeatedly load the entire catalog or every schema. Limit query dates, rows and columns. Filter or summarize JSON locally before returning results to model context. Avoid silently truncated output and distinguish errors from empty data.

Authentication scopes and project features constrain available tools. For a missing capability, inspect current official documentation before proposing another transport. Do not run the wizard, install remote skills, or rewrite AGENTS.md merely to query data.

## Interpretation and changes

Report counts alongside rates; define denominators and conversion windows. Keep new purchases separate from renewals, page views separate from visitors, and share intent separate from recipient opens. Mark incomplete cohorts and attribution gaps. Use verified billing events for money; browser success screens are not payment truth.

A bare invocation authorizes read-only inspection, not dashboard edits, flags, recording, tracking installation, or deployment. Perform requested changes within the user's scope. Use schema-supported dry runs for mutations where useful; destructive CLI operations may require `--confirm`. Analytics queries themselves do not instrument a website.

For SDK work, inspect the active app and its event/consent plan first. Allowlist properties, sanitize URLs and errors, exclude credentials and private message content, and make analytics failure non-blocking. Never enable replay as an incidental setup default.

## Sources

- CLI and agent commands: https://github.com/PostHog/posthog/blob/master/cli/README.md
- Product documentation: https://posthog.com/docs
