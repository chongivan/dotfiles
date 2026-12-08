---
name: t3-citation-highlight
description: 'Change the color, strength and blink timing of the T3 Code citation flash, kept in a custom T3 Chat theme. Invoked as /t3-citation-highlight or $t3-citation-highlight with a command: help (h), show (s), color (c), strength (st), timing (t), samples (sa), restore (r).'
---

# t3-citation-highlight

When you click a citation in T3 Code, the quoted text flashes. This skill changes that flash. It lives in the theme `t3-chat-bright-highlight` (T3 Chat colors plus extra CSS), because T3's Settings cannot edit it.

**If you change any file in this skill, run `python3 ~/.agents/skills/skill-god/scripts/sg.py selfcheck t3-citation-highlight` before you finish.** Commands are added, renamed or removed only in `commands.json`; selfcheck writes the table below from it.

## Commands

<!-- commands:start -->
| Command | Short | What it does |
|---|---|---|
| `help` | `h` | Show this list of commands. |
| `show` | `s` | Show the current color, peak strength and blink timeline. |
| `color <color name or hex>` | `c` | Change the flash color ("teal", "#1d6670"). |
| `strength <percent>` | `st` | Change how strong the flash is at its peak, 1 to 100. |
| `timing <change>` | `t` | Change the blinks and fade ("blinks later", "no blinks", "slower fade") within the 3 seconds the app allows. |
| `samples [colors or fades to compare]` | `sa` | Show a sample page of colors and fades side by side to choose from. |
| `restore` | `r` | Put the theme back from the saved copy after a reset or on a new Mac. |
| `selfcheck` | `sc` | For agents changing this skill: rewrite the command table in SKILL.md and check nothing is out of step. |
<!-- commands:end -->

How to read a request:

- Nothing after the skill name, or `help` / `h`: reply with the command table above, copied exactly, and nothing else. No tool call, no extra words.
- First word is a command or its short form: do that command.
- Anything else ("make it teal", "blink later"): work out which command was meant and do it.

The script is `~/.agents/skills/t3-citation-highlight/scripts/tch.py` (run with `python3 -I`). `show` and `restore` are `tch.py show` / `tch.py restore`. Every change is `tch.py set` with `--color`, `--strength` or `--keyframes`; it rewrites the theme CSS, saves the settings and refreshes the backup.

**After every `set` or `restore`, reapply the theme:** call `t3_theme_set` with `themeId: "t3-chat-bright-highlight"` and `appearance: "dark"` (Ivan uses dark mode). Without this the app keeps the old flash. Then show the table `tch.py` printed and ask Ivan to click a citation: you cannot see the result. `set` and `restore` also rewrite `assets/`, so finish with skill-god's autosave for this skill.

## color

Turn a color name into a hex code. Ivan is a little color blind: avoid reds and greens, keep white text readable (contrast 4.5:1 or more against `#f9f8fb`). If unsure, offer `samples` first.

## strength

`--strength <1-100>`. 100 means the flash peaks at exactly the chosen color.

## timing

`--keyframes` takes `seconds:strength` pairs, strength 0 to 1, from `0` to `3`, e.g. the current `0:1,0.6:1,0.9:0,1.2:1,1.5:0,1.8:1,2.55:1,3:0` (solid 0.6 s, two blinks, hold, fade). Run `tch.py show` first and change only what Ivan asked. 3 seconds is the ceiling.

## Gotchas

- Never publish the theme with a `theme` object through `t3_theme_set`: it switched the app to light mode and stored dark colors in the wrong slot. Edit the file with `tch.py`, then reapply by `themeId` only.
- The app's own flash only reaches 45% (`--assistant-citation-highlight-opacity`). This theme ignores it and drives `--t3cb-flash` with a CSS animation on `[data-citation-highlighted="true"]`. If an app update renames that attribute or the `t3-assistant-citation` highlight, the flash disappears: check the app's CSS and JS in `app.asar`.
- The app ends the flash at 3 s whatever the theme says.
- Undo everything: pick **T3 Chat** in Settings → Appearance.
