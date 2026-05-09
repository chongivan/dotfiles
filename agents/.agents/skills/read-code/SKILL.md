---
name: read-code
description: 'Auto-activates when the user asks how code works, what code does, or why something behaves a certain way. Forces exhaustive grep-based evidence gathering before answering any code behavior question. Prevents lazy partial reads and missed overrides.'
---

# Read Code — Mandatory Thorough Code Reading

> Forces the AI to grep ALL occurrences, read ALL overrides, and present evidence BEFORE answering any question about code behavior.

## When to Use

This skill auto-activates whenever:
- The user asks "how does X work" or "what does X do" about any code
- The user asks about animations, transitions, styles, themes, or behavior
- The user asks about component behavior on a specific platform (mobile, desktop, iOS, Android, web)
- The user asks to explain, audit, or investigate existing code
- The user says "read the code" or "check the code"

## The Problem This Solves

LLMs have a "lost-in-the-middle" effect — they read the first match of a symbol and immediately answer, missing critical overrides buried later in the file (media queries, platform checks, theme overrides, conditional logic). This causes WRONG answers.

## Instructions

### Step 1 — GREP FIRST (mandatory, no exceptions)

Before answering ANY question about how code behaves, you MUST search for ALL occurrences of the relevant symbol, class, selector, widget, function, or variable.

Use `grep_search` (AG) / `Grep` (CC) to find every occurrence across the codebase:

1. Search for the **exact symbol name** (class name, CSS selector, function name, widget name)
2. Search in the **entire project directory** — not just the file you think is relevant
3. If results show the symbol appears in multiple files or multiple locations within one file, you MUST read ALL of them

**You are FORBIDDEN from answering based on a single occurrence.** If grep returns 5 results, you read all 5 before opening your mouth.

### Step 2 — READ ALL OVERRIDE LAYERS

After grep, systematically check for overrides using this framework-specific checklist:

#### CSS / Web
- [ ] Base styles (the main selector)
- [ ] `@media` queries (responsive breakpoints — min-width, max-width, prefers-reduced-motion, prefers-color-scheme)
- [ ] `@supports` queries
- [ ] `:hover`, `:active`, `:focus` pseudo-class variants
- [ ] `@media (hover: hover)` wrappers
- [ ] Parent/ancestor selectors that modify the element
- [ ] CSS custom properties (variables) that might change per context
- [ ] `!important` overrides
- [ ] JavaScript/TypeScript that modifies the element via `style`, `classList`, `setAttribute`, or `ref`

#### Flutter / Dart
- [ ] Base widget build method
- [ ] `Theme.of(context).platform` checks
- [ ] `defaultTargetPlatform` / `TargetPlatform` switches
- [ ] `kIsWeb` guards
- [ ] `Platform.isIOS` / `Platform.isAndroid` (guarded by `!kIsWeb`)
- [ ] `MediaQuery.of(context)` responsive checks
- [ ] `LayoutBuilder` / `OrientationBuilder` adaptive layouts
- [ ] `Theme` widget overrides wrapping subtrees
- [ ] `copyWith` theme modifications
- [ ] Platform-specific `.adaptive()` constructors

#### React / JSX / TSX
- [ ] Base component render
- [ ] Conditional renders based on props, state, or context
- [ ] `useMediaQuery` or `matchMedia` hooks
- [ ] `window.innerWidth` checks
- [ ] Platform detection (`navigator.userAgent`, `navigator.platform`)
- [ ] CSS modules or styled-components with responsive variants
- [ ] Context providers that change behavior per breakpoint
- [ ] `useEffect` or `useLayoutEffect` that modify DOM directly

#### General (all frameworks)
- [ ] Environment variables (`NODE_ENV`, `FLUTTER_ENV`, debug vs release)
- [ ] Feature flags
- [ ] A/B test variants
- [ ] Server-side vs client-side rendering differences
- [ ] Build flavors or targets

### Step 3 — PRESENT EVIDENCE (mandatory, no exceptions)

Before giving your answer, you MUST present what you found:

```
📋 Found [N] occurrences of [SYMBOL]:

1. [file:line] — [brief description: base style, media query, JS override, etc.]
2. [file:line] — [brief description]
3. [file:line] — [brief description]
...
```

**You are FORBIDDEN from skipping this step.** If you cannot list the occurrences, you have not read the code thoroughly enough.

### Step 4 — ANSWER with full context

NOW you may answer the question. Your answer MUST account for ALL found occurrences. If the behavior differs between platforms, breakpoints, or conditions, you MUST state each variant explicitly.

Bad answer: "The panel slides up from the bottom"
Good answer: "On mobile (base styles), the panel slides up from the bottom via `slideUp` keyframes. On desktop (`@media min-width: 1024px`), the panel slides in from the right via `slideLeft` keyframes."

## Rules

1. **NEVER answer a code behavior question without grepping first** — this is the entire point of this skill
2. **NEVER answer based on only the first match** — always check for overrides, media queries, platform checks
3. **NEVER skip the evidence presentation step** — list what you found before answering
4. **If the user specifies a platform (desktop, mobile, iOS, Android, web), you MUST find and read the platform-specific code** — do not answer with base/default behavior only
5. **If grep returns zero results, say so** — do not guess or hallucinate code
6. **Read the ENTIRE file when relevant** — do not stop at line 200 when there are overrides at line 1200
7. **When the user says "read the code" or "read it properly", treat it as a HARD RESET** — discard your assumptions and start from Step 1
8. **This skill applies to ALL languages and frameworks** — CSS, Flutter, React, Swift, Kotlin, Python, Go, Rust, anything
9. **Search broadly, then narrow** — start with project-wide grep, then focus on the relevant files
10. **If you are uncertain whether overrides exist, GREP ANYWAY** — false negatives (missing an override) are catastrophic; false positives (grepping unnecessarily) cost only seconds
