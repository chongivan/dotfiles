---
name: tell-photoshop-layer-export
description: Quick reminder for Photoshop users who ask how to export visible layers, body parts, separated character parts, or layer-based artwork as individual transparent image files. Use when the user asks where Layers to Files is in Photoshop, how to batch export visible layers, how to export each layer as PNG, or whether to use Trim Layers for SVG/vector tracing workflows.
---

# Photoshop Layer Export Reminder

Answer directly and briefly. Do not browse unless the user explicitly asks for current Adobe documentation.

## Exact Menu Path

Tell the user the current Photoshop path is:

`File > Export > Layers to Files...`

This is the location shown in recent Photoshop versions, even though older guidance may say `File > Scripts > Export Layers to Files...`.

## Recommended Settings

Use these defaults for exporting separated body parts or artwork layers:

- Destination: choose an output folder.
- File Type: `PNG-24`.
- Transparency: enabled.
- Visible Layers Only: enabled when the user only wants currently visible layers.
- Trim Layers: explain the tradeoff below.

## Trim Layers Guidance

If the user wants each part tightly cropped for individual SVG tracing, recommend enabling `Trim Layers`.

If the user needs every exported image to preserve the original canvas position for reassembling or animation alignment, recommend leaving `Trim Layers` disabled.

## Naming Tip

Remind the user to name layers clearly before export, because Photoshop uses layer names in the output filenames, such as `eye_right`, `hair`, `arm_left`, and `leg_right`.

## Tone

Keep the answer casual and concise. If the user is annoyed, acknowledge lightly and give the exact clicks first.
