---
name: tell-inkscape-paste-in-place
description: Quick reminder for Inkscape users who ask how to copy an object, layer, SVG part, or body part from one Inkscape document/window into another while preserving the exact original canvas position. Use when the user asks about Paste in Place, same position, same coordinates, copying between Inkscape windows, or Mac Cmd+Option+V / Ctrl+Alt+V shortcut confusion.
---

# Inkscape Paste In Place Reminder

Answer directly and briefly. Do not browse unless the user explicitly asks for current Inkscape documentation.

## Exact Action

Tell the user to use:

`Edit > Paste In Place`

Normal paste is not enough because it places the object near the cursor or in the view/window center. Paste In Place uses the copied object's original SVG/canvas coordinates.

## Steps

1. In the source Inkscape window, select the object/layer/body part.
2. Copy it with `Cmd+C` on Mac, or `Ctrl+C` if Inkscape is using Ctrl shortcuts.
3. Switch to the target Inkscape window/document.
4. Use `Edit > Paste In Place`.

## Shortcuts

Default Inkscape docs list `Ctrl+Alt+V` for Paste in Place.

On Mac, tell the user to try `Cmd+Option+V` if the menu shows Mac-style shortcuts or if `Ctrl+Alt+V` does not work.

If shortcuts are unreliable, tell the user to use the menu command directly: `Edit > Paste In Place`.

## Gotcha

For exact alignment, both documents should have the same page/canvas setup and coordinate system. If the original PNG/SVG exports were trimmed differently, positions may not line up as expected.

## Tone

Keep it casual, precise, and reassuring. Give the exact clicks first.
