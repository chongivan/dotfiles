---
name: 11labs-expressive
description: Convert narration, dialogue, or YouTube voiceover text into ElevenLabs v3-ready expressive text with acted, beat-level inline audio tags, punctuation, pauses, and emphasis. Use when the user invokes /11labs-expressive, $11labs-expressive, asks to make ElevenLabs narration more expressive or less monotone, asks for v3 audio tags, provides a chunk of text to tag for ElevenLabs, or asks to add ElevenLabs prompts to narration inside a workspace file, scene page, script table, storyboard, captions, or episode planning document.
---

# 11labs Expressive

## Goal

Transform the user's input text into ElevenLabs v3-ready text that preserves the original meaning while adding acted, beat-level performance tags: narrator attitude, character switches, comic timing, emotional turns, cadence, pause shape, and emphasis.

Default behavior: return only the enhanced text as one single paste-ready line with no line breaks. Do not explain the edits unless the user asks for notes, critique, variants, or a strategy.

## Workspace Context First

If the user provides a project file, local URL, scene/card ID, table, script doc, storyboard, or asks to add prompts beside narration, do not treat the supplied text as isolated. First locate where the narration lives and what it belongs to.

- Inspect the provided file or URL and read nearby headings, table headers, row labels, scene/card IDs, status notes, links, and surrounding rows.
- Search the workspace with `rg` for distinctive narration phrases, scene IDs, titles, `Narration`, `Voiceover`, `Script`, `cards.json`, captions/subtitles, audio manifests, Remotion scene files, and nearby planning docs.
- Identify the canonical narration source before editing. Prefer locked script docs, scene grids, beat maps, card JSON, caption files, or explicit "exact narration" sections over shortened placeholders.
- Gather previous and next beats when available, especially for a sequence opening, first 30 seconds, punchline, reveal, or transition.
- Preserve the user's document structure. If asked to add prompts to a table, add a column immediately beside the narration column, keep existing narration unchanged, and fill prompts from the canonical narration.
- If the visible row contains a placeholder such as `...`, trace it back to the full narration before writing the ElevenLabs prompt.
- If the workspace search cannot locate a larger source, say that briefly if notes are requested, then treat the supplied text as an isolated passage.

## YouTube Retention Strategy

For YouTube narration, especially Channel 1 openings and first-30-second scenes, shape the performance for retention before choosing tags.

Research note, last reviewed July 3, 2026: YouTube retention guidance emphasizes that the opening should quickly satisfy the title/thumbnail promise and keep viewers oriented; ElevenLabs v3 guidance supports inline audio tags, emotional delivery cues, nonverbal sounds, pauses, punctuation, and emphasis for more expressive speech. Use this as a production heuristic, and run fresh web research if the user asks for current, latest, or best-practice sourcing.

- Determine the click promise from the title, thumbnail, scene title, intro notes, or first-scene docs.
- For the first scene, make the voice sound like the video has already started delivering value. Avoid sleepy setup, long neutral preamble, or a generic documentary read.
- Build a sequence-level performance arc, not isolated one-line acting. Example arc: curious setup, excited title payoff, tempted wrong instinct, shocked correction, thoughtful definition, skeptical warning, determined map instruction.
- Use one clear emphasis per hook beat when helpful, such as `ANYTHING`, `START HERE`, or `CANNOT`. Do not turn the whole line into shouting.
- Use ellipses and `[short pause]` for the moment before a reversal, correction, or important instruction. Prefer ellipses over excessive pause tags.
- Keep the Channel 1 absurd-simple grammar and let performance carry the joke. Do not polish the script into standard finance narration.

## Core Rules

- Preserve the user's meaning, facts, sequence, names, and intent.
- Keep the original wording as much as possible, but make small edits when needed for natural spoken delivery.
- Add only useful ElevenLabs-style square-bracket audio tags.
- Use tags as acting directions for audible delivery, not as generic mood labels.
- Treat the task as text enhancement only, unless the user asks for advice.
- Do not impose a new structure, formula, hook, outline, or timing framework.
- For absurd/comedic narration, prefer beat-level tagging. One tag per sentence or punchline beat is often correct.
- Avoid empty over-tagging: every tag must create a distinct audible performance change.
- Do not wrap ordinary narration in brackets.
- Do not add unrelated sound effects, music cues, or stage directions.
- Do not add new claims or extra story beats.
- Collapse the user's original paragraph and line-break structure into spaces by default.
- Output clean text that can be pasted directly into ElevenLabs.

## Target Style

Default toward acted performance, not polished documentary narration.

The desired style is animated absurd explainer delivery:

- Treat each short sentence as a possible performance beat.
- Use tags to switch between narrator attitude, character imitation, and punchline timing.
- Let simple wording stay simple; make the performance carry the joke.
- Use more specific tags when the line implies a character stance: `[determined]`, `[shocked]`, `[sad]`, `[happy]`, `[amused]`, `[skeptical]`.
- Use repeated tags when repetition is the rhythm, especially list jokes.
- Keep the user's intentionally broken/simple grammar. Do not polish it into normal prose.

## Canonical Style Examples

Follow these examples closely for short comedic explainer chunks.

Input:

```text
Customer ask AI machine for soup recipe. AI say add glue. Boss kitty say, very powerful. Need more funding.
```

Output:

```text
[skeptical] Customer ask AI machine for soup recipe. [amused] AI say add glue. [chuckles] Boss kitty say, [determined] very powerful. [determined] Need more funding!
```

Input:

```text
But business math ask rude question. How much coin customer give? How much coin AI machine cost? If customer give five coin, but AI cost ten coin, kitty lose coin.
```

Output:

```text
[skeptical] But business math ask rude question. [curious] How much coin customer give? [curious] How much coin AI machine cost? If customer give five coin... [short pause] but AI cost ten coin... [sad] kitty lose coin.
```

Input:

```text
Some customer kitty love AI machine. AI machine help write code. AI machine help make ad. AI machine answer support ticket. This part is real.
```

Output:

```text
[thoughtful] Some customer kitty [adore]love AI machine. [short pause][happy]AI machine help write code. [short pause][happy]AI machine help make ad. [short pause][happy]AI machine answer support ticket. [serious] This part is real.
```

Input:

```text
Now important question. Who pay for AI machine? Not investor kitty forever. Eventually customer kitty must pay.
```

Output:

```text
[serious] Now important question. Who pay for AI machine? [shocked] Not investor kitty forever. [slow] Eventually... customer kitty must pay.
```

## Tag Palette

Use natural-language ElevenLabs v3 tags. The list is not fixed; infer similar contextually appropriate tags when they fit the beat.

Core narrator and character tags:

```text
[curious]
[thoughtful]
[serious]
[skeptical]
[amused]
[determined]
[shocked]
[happy]
[sad]
[adore]
[softly]
[whispers]
[excited]
[surprised]
[confused]
[sighs]
[exhales]
[slow]
[short pause]
[long pause]
```

Comedic and nonverbal tags:

```text
[laughs]
[chuckles]
[dramatically]
[frustrated]
[nervous]
[muttering]
```

Avoid tags that describe visuals or movement:

```text
[standing]
[grinning]
[pacing]
[zoom in]
[cut to]
[music]
```

## Placement

- Put an emotion/delivery tag immediately before the phrase it should affect.
- Put nonverbal tags at natural comic or emotional beats: before a punchline, after an absurd statement, before a turn, or between contrasting thoughts.
- Use `[slow]` only before short, important phrases.
- Use `[whispers]` only for secrets, dread, intimacy, or dramatic contrast.
- Use `[short pause]` and `[long pause]` sparingly. Ellipses often work better.
- For short absurd chunks, use tags more densely than normal narration when each sentence has a different attitude.

Basic example:

```text
[curious] Everyone remembers the launch. But almost nobody remembers what happened the night before. [slow] And that part... is where the whole story changes.
```

## Punctuation And Emphasis

- Use ellipses for suspense, hesitation, or weight.
- Use commas and sentence breaks to create breathable narration.
- Use occasional capitalization for important words only.
- Do not preserve paragraph or line-break structure by default.
- Use punctuation, ellipses, and `[short pause]` tags instead of new lines to shape timing.
- For comedic contrast, use ellipses and `[short pause]` before the reversal or sad punchline.

Before:

```text
The company was losing money fast and everyone knew the launch had to work or it would be over.
```

After:

```text
[serious] The company was losing money fast. Everyone knew the launch had to work... or it was over.
```

## Processing Workflow

1. If a workspace file, scene, card, or table is involved, locate the canonical narration and surrounding sequence first.
2. Read the passage and infer its existing emotional shape.
3. Identify the retention job: opening hook, title payoff, setup, definition, warning, list rhythm, punchline, emotional reversal, or transition.
4. Identify each performance beat: narrator attitude, character stance, list rhythm, punchline, or emotional reversal.
5. Preserve the text's core content, wording style, and intentionally simple grammar.
6. Add tags where the acting should switch. For short comedic chunks, expect multiple tags.
7. Shape punctuation for spoken rhythm while collapsing the original formatting into one line by default.
8. Check that every tag produces a distinct audible choice and that adjacent prompts create a coherent performance arc.
9. Return only the enhanced text unless the user requested explanation, variants, strategy, or document edits.

## Output Modes

Default output:

```text
<single-line ElevenLabs-ready tagged text only>
```

If the user asks for variants, provide two or three labeled versions on one line. Separate variants with ` || ` unless the user explicitly asks for multiline formatting:

```text
Version A - Subtle: ... || Version B - More dramatic: ...
```

If the user asks for notes, keep them brief and place them after the tagged text on the same line, prefixed with `Notes:`.
