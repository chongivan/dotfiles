---
name: pic2svg
description: 'Convert a local raster image to an editable SVG on Ivan’s Mac. Invoke /pic2svg or $pic2svg with an image path, or use help (h), convert (c), or selfcheck (sc).'
---

# Pic2SVG

Trace images locally with the installed 8-bit Baidu Unlimited-SVG model.

## Commands

<!-- commands:start -->
| Command | Short | What it does |
|---|---|---|
| `help` | `h` | Show this list of commands. |
| `convert <image> [output.svg]` | `c` | Convert a local image to an editable SVG. |
| `selfcheck` | `sc` | Refresh the command table and check the skill files. |
<!-- commands:end -->

## How to read a request

- With no arguments, `help`, or `h`, reply with the command table above exactly. Use no tools and add no other text.
- With `convert` or `c`, pass the remaining paths to the converter. A request starting with an image path is shorthand for the same command.
- With `selfcheck` or `sc`, run `python3 ~/.agents/skills/skill-god/scripts/sg.py selfcheck pic2svg` and report its result. Run this after editing any skill file. Edit commands in `commands.json` and let selfcheck generate the table.

## Convert

From the current project, run the installed command with each path as a separate argument.

```sh
"$HOME/.local/bin/pic2svg" "input.png" "output.svg"
```

Omitting the output saves a sibling file with the input name and an `.svg` extension. The converter checks the SVG and refuses to overwrite an existing file. Follow the project's asset placement rules and link the result. When reporting fidelity for diagrams, compare numbers and labels with the source.
