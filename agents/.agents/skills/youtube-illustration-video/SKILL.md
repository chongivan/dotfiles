---
name: youtube-illustration-video
description: Create or revise illustration-heavy YouTube explainer videos. Use when planning, designing, storyboarding, recoloring, or building YouTube scenes with cartoon characters, warm editorial palettes, SVG assets, Remotion animation, micro-animations, kinetic typography, animatics, or reference-video style analysis; includes <APP>-specific ADHD reading video guidance.
---

> `<APP>` and `<APP_URL>` stand for the app these videos promote. The real name and URL are under App in `~/.agents/PRIVATE.md`.

# YouTube Illustration Video

Use this skill to make illustration-heavy YouTube explainer videos through an ordered production pipeline. The goal is soft cartoon scenes with micro-animation, not generic motion graphics or UI-card videos.

## Golden Rule

**Do not jump straight into Remotion animation.** First lock the script, then shot list, then style frames, then storyboard, then animatic. Animate only after the animatic works.

## File-Based Source Of Truth

For every video, create or use a project folder. Keep each phase in persistent files. Chat is discussion; files are the source of truth.

Recommended structure:

```text
marketing/youtube/vidNNN-short-name/
├── index.html
├── 00_brief.html
├── 01_reference_ingest.html
├── 02_narration_voice.html
├── 03_script.html
├── 04_shot_list.html
├── 05_style_frames.html
├── 06_storyboard.html
├── 07_animatic/
├── 08_assets/
└── 09_remotion/
```

At the start of each phase:

1. Read all earlier step files that exist.
2. Create or update that phase's HTML file.
3. Treat the file as the checkpoint output.
4. Do not rely on chat memory when the file disagrees with the conversation.
5. Link the phase file from `index.html`; create `index.html` first if missing.

## Execution Sequence

Execute these phases in order. Read only the step file for the phase you are currently doing.

| Step | File | What It Does |
|---|---|---|
| 1 | `steps/01-reference-ingest.md` | Write `01_reference_ingest.html` |
| 2 | `steps/02-narration-voice.md` | Write `02_narration_voice.html` |
| 3 | `steps/03-script-lock.md` | Write `03_script.html` |
| 4 | `steps/04-shot-list.md` | Write `04_shot_list.html` |
| 5 | `steps/05-style-frames.md` | Write `05_style_frames.html` |
| 6 | `steps/06-storyboard.md` | Write `06_storyboard.html` |
| 7 | `steps/07-animatic.md` | Build files under `07_animatic/` |
| 8 | `steps/08-layered-assets.md` | Build/link HTML asset plans under `08_assets/` |
| 9 | `steps/09-remotion-animation.md` | Build files under `09_remotion/` |
| 10 | `steps/10-preview-qa.md` | Update QA notes in the relevant phase file |

After each step, produce a short visible checkpoint:

```text
Step [N] checkpoint:
- File created/updated:
- Decision made:
- Next step:
```

If the user asks for only one phase, do that phase only. If the user asks "what now", identify the earliest unfinished phase.

## Core Direction

Build videos as **illustrated editorial explainers**:

- Character-led scenes first, product UI second.
- Warm cream backgrounds with simple black outlines.
- Muted sage identity plus rare saturated accents.
- Big kinetic typography for retention beats.
- Layered SVGs animated in Remotion with small, readable motion.

Reference vibe: soft YouTube psychology explainer, not cinematic 3D, not stock slideshow, not dashboard UI.

## Narration Voice

Default voice: **calm but magnetic documentary narration**.

Sound like a calm, clever friend explaining the viewer's brain with pictures. Do not sound like a professor, doctor, influencer, app founder, productivity bro, or generic AI explainer.

Narration rules:

- Start inside the viewer's lived experience.
- Use recognition before explanation.
- Use short sentence fragments in the first 30 seconds.
- Create a soft open loop early.
- Delay dense science until the viewer feels seen.
- Use "but" turns to create momentum.
- Add mini cliffhangers every 30-45 seconds.
- Leave room for illustrations; do not describe every visual.
- Stay warm, observant, slightly witty, and validating.
- Avoid shame, hype, cure language, and "ADHD is your superpower" fluff.

Section formula:

```text
Lived moment
→ surprising reframing
→ simple explanation
→ visual metaphor
→ small payoff line
```

## Palette

Use these defaults unless a specific brand update overrides them:

| Role | Hex | Use |
|---|---:|---|
| Warm Canvas | `#F4EFE3` | main background |
| Ink | `#171615` | outlines, main text, eyes |
| Paper | `#FFFDF6` | pages, cards, reading surfaces |
| Soft Line | `#CFC9BA` | background line art |
| <APP> Sage | `#7FA081` | identity, calm learning scenes |
| Deep Sage | `#4F7658` | trust/completion emphasis |
| Focus Blue | `#3F68FF` | focus point, Flash, active guidance |
| Friction Coral | `#D96A4E` | overwhelm, rereading, problem states |
| Hook Yellow | `#F7C948` | rare attention magnet |
| Brain Violet | `#8A63D2` | abstract attention/brain concepts, rare |

Usage ratio:

- 65% canvas/paper
- 20% ink/soft line
- 10% sage identity
- 5% loud accents

Never let all accents compete in the same frame. Yellow is the rarest color.

## Scene Formula

For each visual beat, create:

1. One clear illustrated situation.
2. One emotion or cognitive state.
3. One large text idea or story word, separate from subtitles.
4. Three to eight micro-animations.
5. One focus accent color.

Default visual beat length:

- First 30 seconds: usually 2-6 seconds per visual composition.
- Hook micro-beat: 1.5-3 seconds.
- Normal illustrated scene: 3-6 seconds.
- Typography punchline: 2-4 seconds.
- Diagram/explanation beat: 4-8 seconds, only if the visual changes internally.
- Emotional hold: 5-8 seconds maximum, rare and intentional.

Do not let one unchanged composition sit for 10-20 seconds in the opening. If narration needs more time, add internal visual beat changes such as camera push, page transform, word reveal, dot movement, loop draw, character expression shift, or diagram build.

Alternate scene types:

- Character moment: person reading, drifting, freezing, finishing.
- Metaphor scene: lines become maze/noise, attention dot wanders, page becomes room.
- Diagram scene: brain/path/arrows, simple labels.
- Product-native scene: Flash/Follow/Flow appears as a practical tool.
- Typography punchline: big words with one accented word.

## Narration Timing

Write narration to the scene duration. Do not fill scenes with narration just because there is time.

Default pacing for this channel:

- Calm documentary: 2.1-2.3 words/second, about 125-140 WPM.
- Standard explainer: 2.3-2.5 words/second, about 140-150 WPM.
- Fast explanation ceiling: 2.5-2.8 words/second, about 150-170 WPM. Use sparingly.

Use 2.3 words/second as the default planning math:

```text
target narration words = scene seconds * 2.3
```

Adjust by scene type:

- Emotional or punchline beats: subtract 10-20% so the visual can land.
- Simple explanation beats: add up to 10% if the visual is easy to parse.
- If a scene needs more than about 20 words in the first 30 seconds, split it into multiple visual beats.

Quick word budget:

| Scene Length | Calm 2.1 w/s | Default 2.3 w/s | Fast 2.5 w/s |
|---:|---:|---:|---:|
| 3 sec | 6 words | 7 words | 8 words |
| 4 sec | 8 words | 9 words | 10 words |
| 5 sec | 10 words | 11-12 words | 12-13 words |
| 6 sec | 13 words | 14 words | 15 words |
| 7 sec | 15 words | 16 words | 17-18 words |
| 8 sec | 17 words | 18-19 words | 20 words |
| 10 sec | 21 words | 23 words | 25 words |

One scene should have one narration idea and one visual job. If the narration contains two ideas, split the scene.

## Subtitle And Text Rules

Subtitles and useful on-screen words are different systems.

Use subtitles only for narration support:

- Bottom-center placement in the lower safe area, around 7-10% from the bottom.
- Dark translucent ink band: `rgba(23, 22, 21, 0.78-0.86)`.
- Paper text: `#FFFDF6`.
- Readable sans-serif, bold but not decorative.
- For 1920x1080, use roughly 32-40px text, 1.15-1.2 line-height.
- 1 line preferred, 2 lines maximum.
- Keep each line around 32-42 characters.
- Break at natural speech phrases.
- Keep subtitle style stable across the whole video.
- Do not use brand/accent colors in normal subtitles.
- Avoid bouncing, flashing, scrolling, or word-by-word karaoke subtitles.

Use kinetic/story words separately:

- Words like `bored`, `lazy`, `stupid`, `gone`, `wall`, or `loop` are visual objects inside the scene.
- They may be large, crossed out, circled, animated, or colored.
- They should support the scene metaphor, not duplicate every narration word.
- Never let story words compete with the subtitle band.

Long-form YouTube default: include clean closed captions at upload time if possible; burned-in subtitles should be supportive and quiet, not the main visual event.

## Micro-Animation Rules

Prefer many small layer motions over full character animation:

- Slow camera push or pan.
- Character blink, eye shift, head tilt, tiny body slump.
- Page lines drift, blur, highlight, or loop.
- Arrows grow along a path.
- Icons pop in with slight overshoot.
- Accent dot pulses or travels.
- Big word slams/scales in for emphasis.
- Background line art drifts subtly.

Keep motion readable and calm. Avoid chaotic bouncing, fast flashing, or constant movement.

## Asset Rules

Build scenes from layered SVG or React/SVG primitives:

```text
scene/
├── background-line-art
├── character-body
├── character-head
├── eyes
├── hands
├── page-or-device
├── text-lines
├── highlight
├── attention-dot
├── arrows
└── caption-words
```

Use Remotion to animate layers. Do not rely on one flattened bitmap unless the shot is only a static background.

## <APP>-Specific Metaphors

Use these recurring motifs:

- Wall of text = overwhelm.
- Wandering eyes = attention drift.
- Circular arrow over same line = rereading loop.
- Small yellow dot = attention.
- Blue highlight/guide = <APP> focus support.
- Sage path/handrail = calm guidance.
- Coral cloud/noise = friction.
- Final green payoff = finish/completion.

Position <APP> as a practical handrail, not the hero.

Read `references/style-notes.md` when you need the detailed lessons from the dog psychology reference video and the first <APP> prototype.
