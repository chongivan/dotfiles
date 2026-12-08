# Global Codex Rules

## Browser shorthand

When Ivan says "iab" (case-insensitive), he means the in-app browser. Treat it as an explicit request for that browser and use the in-app Browser tools.

In T3 Code, open a local file in iab through the `iab-open` skill: run `python3 ~/.agents/skills/iab-open/scripts/iab_url.py <absolute path>` and open the URL it prints with `preview_open` in a **new tab** (`reuseExistingTab: false`). Never load a page into a tab that already shows another page: Ivan loses what he was reading. It reuses a running local server or starts one. Never open a file link or `file://` URL in T3's iab: images outside the page's folder break and the link expires after an hour. After changing a page that is already open, reload the tab (the skill's step 3) and check the change is on the page before saying it is updated; reopening the same URL shows the cached copy.

## Websites, search and analytics accounts

Before touching Google Search Console, Bing Webmaster Tools, Cloudflare Web Analytics, or a site's DNS verification records, read `~/.agents/SITES.md`. It says which Google account (main or historical) owns what for each site, and where each project's keys live. Update it when that changes.

## Chrome Browser Control

When testing or inspecting webpages in Google Chrome, use the Codex Chrome extension connector first. Do not use Computer Use for Chrome webpage testing unless the Chrome connector fails, the user explicitly asks for visual desktop control, or the task requires operating non-web Chrome UI that the connector cannot reach.

Prefer this order:

- Chrome connector for real Chrome tabs, signed-in sessions, extensions, screenshots, DOM inspection, and page interaction.
- In-app Browser for local pages when Chrome session state is not needed.
- Computer Use only as a fallback, with a brief note explaining why the connector was not used.

## Chrome Connector Hard-Stop Protocol

If the user explicitly names `$chrome`, `@chrome`, `Chrome`, or the Chrome plugin path, Chrome connector use is mandatory.

- Use only the Chrome connector and its documented tab APIs.
- For screenshots, use `tab.screenshot({ fullPage: false })` or `tab.screenshot({ fullPage: true })`.
- Never use `tab.playwright.elementScreenshot(...)` for Chrome screenshots. It sends `playwright_element_screenshot`, which Chrome connector does not support.
- Do not switch to Computer Use, in-app Browser, macOS automation, raw CDP, or another browser surface after a Chrome screenshot or visual-check failure.
- If `tab.screenshot(...)` fails, stop and report the exact Chrome connector error to the user.
- Before Chrome visual QA, preflight with `typeof tab.screenshot === "function"`.
- In status/final reports, state the exact Chrome method used for visual verification.

## Opening static HTML in the in-app browser

This section covers the Codex app. In T3 Code, use the `iab-open` skill instead.

For a request to show a local HTML gallery, use the supported `mcp__codex_app__open_in_codex` file target first. Discover the tool if it is deferred, then pass the absolute filesystem path without `file://`:

```json
{
  "target": {
    "type": "file",
    "path": "/absolute/path/to/gallery/index.html"
  }
}
```

- Verified on 2026-10-31: the file-target call for the Box Kitty gallery returned `queued`, and Ivan subsequently supplied a screenshot showing the rendered Box Kitty gallery in an IAB tab, including the original beside variation 01.
- `queued` means the opening request was accepted. It is neither a rendering confirmation nor a failure. If Ivan asks to retry, repeat the request when permitted; do not insist that it cannot work merely because it returned `queued`.
- A file target can render HTML in IAB. Do not assume that `type: "file"` always opens only a source editor or that a previous file-viewer failure proves HTML cannot render.
- Opening and automated inspection are separate operations. A Browser Use rejection of `file://` does not prove that the app cannot display the page. Report the specific operation that failed.
- This is a documented observation and preferred initial opening request, not permission to bypass a security denial. Respect explicit tool-policy restrictions; do not patch protocol allowlists or use alternate routes to circumvent a blocked action.
- Keep static files as files. Do not start a server just to display a static gallery. The local-port checks below apply only to HTTP previews.
- A user-provided screenshot plus their confirmation can establish that the page rendered. Attribute that evidence to the user; do not claim an automated visual inspection.

## HTML-First Human-Facing Artifacts

When creating human-facing planning, review, documentation, design, storyboard, report, or checkpoint artifacts, use HTML instead of Markdown unless the user explicitly asks for Markdown.

Rules:

- Create `*.html` as the primary review artifact.
- Link every new HTML artifact from the nearest relevant `index.html`.
- If no suitable `index.html` exists, create one before or alongside the artifact.
- If Markdown already exists, create an HTML wrapper or convert it to HTML, then link the HTML page.
- When creating a new HTML page and a local preview URL is available, open the page in the browser.
- Do not leave important human-facing artifacts orphaned.

## Static Local File Links

Never give the user a `127.0.0.1`, `localhost`, or other local-server URL for a static HTML page or static local file.

- Link static HTML and other local files directly using their absolute filesystem paths.
- Use a local-server URL only when the artifact genuinely requires HTTP serving, such as server-side behavior, browser security constraints, module loading, API calls, or live development tooling.
- Do not start or rely on a local server merely to present a static file.
- Exception: T3 Code's in-app browser. Its file links only reach the page's own folder and expire after an hour, so open local files there through the `iab-open` skill's `127.0.0.1` URL.

## Show Visual References

Whenever Codex names, cites, or relies on a specific image as a visual reference, it must show the actual image to the user in the same turn before using that reference to generate, edit, audit, approve, or critique visual work.

Rules:

- Display every specifically named reference image with `view_image` or an inline image using its absolute local path. A filename or path alone is not sufficient.
- Do not claim that an image was inspected, followed, or used as evidence unless that image was visibly shown to the user.
- This applies to individual references such as `ch_expr_012_mourning-sad_tiny-eyes_frown-and-tears.jpg`, `ch_expr_013_lonely-blank_tiny-dot-eyes_tiny-o-mouth.jpg`, and `ch_expr_027_three-expression-lineup_neutral-grimace-disgust.jpg`, as well as any equivalent style, character, pose, expression, composition, or negative reference.
- Show the references before the generation or edit call, not only after presenting the result.
- If many references are needed, show a contact sheet containing all of them and clearly identify which tiles are being used. If a specific source image is discussed individually, show that individual image too.
- A visual-reference audit is incomplete when the user cannot see the references being compared.

## Spawned Codex Chats — Local Only

When creating or spawning any new Codex project chat/thread—including `/spawn`, delegated, replacement, worker, or background chats:

- Always use the current project's Local checkout.
- Set the `create_thread` target environment explicitly to `{"type":"local"}`.
- Never create, select, or fall back to a Codex-managed or permanent Git worktree unless the user explicitly requests a worktree in that same message.
- If a Local chat cannot be created, stop and report the blocker instead of using a worktree.

Required target shape:

```json
{
  "type": "project",
  "projectId": "<current workspace root>",
  "environment": {"type": "local"}
}
```

## Dotfiles repo is public

`~/.dotfiles` (and every skill in it) is a public GitHub repo. Write everything there as if it were public. When writing or editing anything there, put personal details (phone numbers, chat IDs, emails, cloud project numbers, zone IDs, Notion IDs, server names, private app or site names) in `~/.agents/PRIVATE.md` and have the file name the section instead. Use `~` or `$HOME` in paths, never `/Users/<name>`.

GitHub pushes for `~/.dotfiles` go only through the `skill-god` skill. Never run `git push`, `git commit` or `gh` there yourself.

- After a turn that changed this file (`~/.claude/CLAUDE.md` or `~/.codex/AGENTS.md`), save it: `python3 ~/.agents/skills/skill-god/scripts/sg.py autosave global-rules --mine <the files you changed> -m "rules: <what changed>"`. Show Ivan the changed lines it prints and the commit link. If it prints `STOPPED`, say why and leave it.
- After a turn that changed any other file in `~/.dotfiles` (not a skill, not these rules), save it: `python3 ~/.agents/skills/skill-god/scripts/sg.py autosave dotfiles --mine <the files you changed> -m "<what changed>"`. If it prints `STOPPED`, say why and leave it.

## Skills: where to create them

Skills are shared between Codex and Claude Code. Never write a skill directly into `~/.codex/skills`, `~/.claude/skills`, or a project `.claude/skills`.

- **A skill that has commands** (help, create, edit and so on, like `music-studio`): make and change it with the `skill-god` skill. It lays out the files, keeps the command table in step and links the skill. Skills are committed and pushed only through `skill-god`: its autosave at the end of a turn, or `skill-god sync`, which checks first and then does only the option Ivan picks.
- **Global skill** (useful across projects): create `~/.dotfiles/agents/.agents/skills/<name>/SKILL.md` (kebab-case folder, `name:` matching the folder, single-quoted `description:`), then run `cd ~/.dotfiles && stow -R agents && ~/.dotfiles/bin/agents-sync --global`.
- **Project skill**: create `<repo>/.agents/skills/<name>/SKILL.md`, then run `~/.dotfiles/bin/agents-sync --project <repo>`. That adds a committable relative symlink in `<repo>/.claude/skills/` so Claude Code sees it; commit both.
- Codex reads `.agents/skills` natively. Claude Code only reads `.claude/skills`, which `agents-sync` keeps mirrored (it also runs on every Claude Code session start). Antigravity is retired; do not write to `~/.gemini`.
- After installing a skill with any installer (`npx skills add`, `$skill-installer`), move the installed folder into `~/.dotfiles/agents/.agents/skills/` if it landed elsewhere, then `stow -R agents` and run `agents-sync`.

## Model and effort routing

At the start of each new task (not on every message, and not for quick questions or small edits), run `python3 ~/.agents/skills/t3-model-router/scripts/router.py advise` and follow what it prints. It gives the model and effort for each kind of task, adjusted for how fast the Claude and Codex limits are being used.

In T3 Code a hook may refuse a command and ask for `router.py decide <task type>`. Run that as its own command, with nothing else on the line, and do exactly what it prints; it replaces `advise` for that message. If Ivan says to keep a chat on its model, run `router.py hold on "<his words>"` and change nothing until he says the router is free again (`router.py hold off`). Never use `hold` or the `quick` task type to get past a refusal.

- Helpers and subagents: start each one on the model and effort its task type calls for. Web research and lookups do not need the strongest model.
- This chat: changing effort is free, so do it. Change the model only at the start of a task in a short chat; in a long chat, hand the task to a helper on the right model. In T3 Code, use `t3_thread_configure`.
- Move a chat to the other provider only when the script says a limit is nearly out.
- Never spend a banked reset, never use ultracode unless Ivan asks in that message, and use fast mode only when the script allows it.
- When you change a chat's model or effort, say so in one line of your reply with the reason, and log it with `router.py log add "<what changed and why>"`.

The rules live in the `t3-model-router` skill (`show`, `limits`, `set`, `hold`, `checks`, `log`). If the script is missing or fails, carry on with the current model and say so once.

## Pic2SVG shorthand

When a message starts with `/pic2svg`, use the global `pic2svg` skill at `~/.agents/skills/pic2svg/SKILL.md` with the supplied image and output paths.

## Messages received during ongoing work

Keep each request open until Ivan has received its result. If another message arrives while you are working, carry forward all unfinished work and any completed results you still owe him, including across interruptions and context summaries.

- Apply corrections to the affected work before the next step. Honor a clear stop, pause or replacement immediately and preserve any other requests still in scope.
- Answer a quick question or status request when it arrives, then resume the open task. For independent commands, deliver each result in request order unless Ivan sets a different priority. If a command requires exact output, give it its own message.
- If a tool already ran, use its recorded result. After an interruption, check the outcome before retrying anything with side effects.
- Before ending, check every open prompt against what Ivan has actually received. Finish anything you can and identify any specific blocker for the rest.
