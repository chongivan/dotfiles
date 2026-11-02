---
name: youtube-thumbnail
description: >
  generate and art-direct high-performing YouTube thumbnails for long-form landscape videos, Shorts thumbnails, TikTok/Reels repost thumbnails, and frame-0 poster frames, using current web research, title-thumbnail packaging analysis, visual concept generation, crop-safe composition, and honest thumbnail critique
---

# youtube-thumbnail

Use this skill when the user wants to create, improve, critique, or implement a YouTube thumbnail, YouTube Shorts cover frame, TikTok/Reels repost thumbnail, or a frame-0 poster image for a video.

## Core Principle

A thumbnail is not a pretty screenshot. It is a tiny mobile billboard. Optimize for instant recognition at small size, not for showing the full UI.

Do not default to portrait. For a normal YouTube video, first video, channel video, episode, explainer, essay, or any request that does not explicitly say Shorts/Reels/TikTok/vertical, assume a 16:9 landscape long-form thumbnail. Ask or state the assumption only when the target surface is genuinely ambiguous.

For Shorts, prefer a designed frame inside the video because YouTube Shorts often use a selected frame rather than a normal uploaded custom thumbnail. Keep the main message center-safe for 9:16, 4:5, and square crops.

## Step 0 - Pick The Target Surface

Before research, generation, or implementation, classify the target:

- **Long-form YouTube video:** 16:9 landscape thumbnail. Use this by default for normal videos and episode thumbnails.
- **YouTube Shorts:** 9:16 frame-selected poster. Center-safe for 4:5 and square crops.
- **TikTok/Reels repost:** 9:16 cover frame unless the user says otherwise.

For long-form YouTube thumbnails, use 16:9 throughout prompts, generated images, composites, and still renders. Do not create a vertical thumbnail for long-form unless the user explicitly asks for a vertical variant.

## Step 1 - Search Current Platform Rules And The Competitive Surface

If the user asks for best practices, or if the platform behavior matters, search the web first. Use the current year in every query.

For long-form title + thumbnail packaging or maximum CTR requests, run current research before recommending or generating. Use at least these angles:

- `YouTube thumbnail title tips [year] official`
- `YouTube A/B test titles thumbnails watch time [year] official`
- `YouTube custom thumbnail 16:9 resolution [year] official`
- `YouTube impressions click-through rate thumbnail title [year] official`
- `[video topic] YouTube title thumbnail examples [year]`
- `[video topic] YouTube thumbnail image [year]`

Prefer official YouTube Help/Creator sources for platform constraints. Use creator/design sources only for composition heuristics.

For Shorts-specific requests, also search:

- `YouTube Shorts thumbnail best practices [year]`
- `YouTube Shorts thumbnail select frame custom thumbnail [year]`
- `YouTube Shorts safe zone 4:5 crop [year]`

Facts to verify from official sources:

- Whether the target is a normal custom thumbnail or a selected Shorts frame
- Whether custom thumbnails can be uploaded for the target Shorts flow
- Where selected frames appear: channel page, search, hashtag/audio pages, subscriptions/home if applicable
- Current long-form thumbnail size, aspect ratio, and upload constraints
- Whether vertical thumbnails may be cropped to 4:5 or square in some surfaces

For maximum CTR/title-package work, also research the competitive surface:

- Search actual YouTube/web results for similar videos and record common title patterns.
- Search image results or fetch comparable thumbnails when possible.
- If local tools such as `yt-dlp` are available and network access is allowed, use YouTube search metadata to compare real title/thumbnail combinations.
- When comparing several thumbnails, make or inspect a contact sheet so the recommendation is based on feed-size readability, not memory.
- Identify saturated visual tropes in the niche and choose one clear differentiator that still signals the topic.
- Treat CTR as a diagnostic, not the only goal. YouTube's own A/B tests choose winners by watch time, so avoid hooks that attract clicks the video cannot satisfy.

## Step 2 - Define The Thumbnail Job

Before generating or editing, write a one-line thumbnail job and a one-line packaging thesis:

```text
This thumbnail must make a tiny mobile viewer think: "[specific curiosity/action]."
Title says: "[searchable topic/promise]." Thumbnail adds: "[visual contradiction, question, or emotional hook]."
```

Examples:

- `This thumbnail must make a tiny mobile viewer think: "Can I actually read 900 WPM?"`
- `This thumbnail must make a tiny mobile viewer think: "What happens when this app forces my brain to focus?"`
- `Title says: "The AI Bubble Explained With Cats." Thumbnail adds: "Who pays for all this?"`

Do not make the title and thumbnail repeat the exact same hook unless the repetition is intentionally simple and still strong at feed size. Usually, the title should carry the searchable subject and the thumbnail should carry the curiosity gap.

## Step 2.5 - Check Script Fit And Honesty

If a script, transcript, outline, or video file is available, inspect it before choosing thumbnail text. Identify:

- The opening promise
- The most clickable true tension
- The final takeaway or resolution
- Any claims the video does not actually answer

Reject thumbnail text that implies a stronger claim than the video delivers. A question like `POP SOON?` only fits if the video genuinely addresses whether the bubble will pop soon. Prefer hooks that match the script's real tension, such as `WHO PAYS?`, `WHERE'S PROOF?`, or `AI BUBBLE?` when those are the actual beats.

## Step 3 - Compose Like A Thumbnail

Use these layout rules unless the user gives a stronger art direction:

- One idea only. Remove explanatory text.
- Use 2-5 words when possible.
- Make the main hook huge, high contrast, and readable at phone-grid size.
- Put critical text in the center 70% width and middle 60% height.
- Avoid relying on the bottom-right or bottom edge; platform UI may cover it.
- Use a human/character/object anchor when available.
- Do not show a full app screenshot unless the UI itself is famous or instantly understandable.
- Use a cropped, dramatic close-up of the product/UI as proof.
- Prefer asymmetric overlap and depth over centered poster stacks.
- Design for tiny first-read first, aesthetic second.

### Long-Form Landscape Pattern

For a normal 16:9 YouTube thumbnail:

```text
Left or right third: huge character/face/object anchor
Opposite side: 2-4 word hook text, very large
Background: one simple proof metaphor or high-contrast situation
Bottom-right: non-essential only, because duration/UI can cover it
Whole image: readable at phone home-feed size
```

Use the competitive research to avoid blending into the niche. If everyone uses red crash charts and logos, use the channel's strongest differentiator, such as a character, joke object, or concrete metaphor, while keeping the topic instantly legible.

### Shorts Poster Frame Pattern

For a vertical Shorts poster frame:

```text
Top/upper third: character or object anchor, large enough to feel alive
Middle: enormous hook text
Lower third: cropped proof visual, tilted or close-up if useful
Everything important: center-safe crop
```

## Step 4 - Generate A Concept Image First

When the user asks to create a thumbnail and image generation is available, generate a concept image before coding.

Prompt structure:

```text
Create a [16:9 long-form YouTube thumbnail / 9:16 YouTube Shorts poster frame] for [video/product].
Goal: [one-line thumbnail job].
Visual style: [brand colors, mood, constraints].
Text: "[exact text]".
Composition: [character/object placement], [main hook], [proof visual].
Safe zone: [landscape feed-safe / center-safe for Shorts], readable at tiny mobile size.
Must avoid: [extra text, fake buttons, full boring screenshots, wrong brand, clutter].
Critical detail: [exact alignment/brand/product detail].
```

For RSVP/speed-reading thumbnails:

- If showing an RSVP word, the highlighted letter must be centered on the guide line.
- If exact alignment matters, prefer compositing or code-rendering the word layer over trusting image generation.
- Good RSVP words: `focus`, `read`, `locked`, `flow`, `quiet`.
- Avoid meaningless placeholder words like `main` unless the source video uses them.

## Step 5 - Brutally Critique The Image

After generating or viewing a thumbnail, critique it honestly before implementing.

Checklist:

- Can the hook be read in under one second?
- Does it survive a tiny mobile grid view?
- Is there one clear focal point?
- Is the subject too small?
- For long-form: does it survive small 16:9 Home/Suggested feed size?
- For long-form: is it actually 16:9 landscape?
- For long-form: is the bottom-right free of essential text or subject detail?
- For Shorts/TikTok: does it survive square and 4:5 crops?
- Is the product proof visible without becoming a boring screenshot?
- Is there dead space that does not add drama?
- Does the title and thumbnail create one clear story without duplicating each other lazily?
- Is the hook true to the script, transcript, or video?
- Does it stand out from the current competitive thumbnails for this topic?
- Does any text look fake, misspelled, warped, or poorly spaced?
- Are brand assets accurate enough, or obviously AI-faked?
- For UI/product thumbnails: does the image lie about the actual product?
- For RSVP: is the highlighted letter actually centered on the guide line?

Use direct language. If it is bad, say it is bad and name why.

## Step 6 - Choose Implementation Path

Pick one:

### A. Use Generated Image Directly

Use when the generated thumbnail is the art and the user accepts imperfections. Put the image as frame 0 or upload/select it where the platform allows.

Caution: generated images may have fake typography, inaccurate brand assets, and small alignment errors.

### B. Use Image As Art Direction, Rebuild In Code

Use when exact text, UI alignment, animation continuity, or brand accuracy matters. Recreate the composition with code and assets. This is best for product thumbnails where UI details must be correct.

Caution: CSS/Remotion can reproduce layout and vibe, but not perfectly match generated 3D lighting, bevels, or painterly texture.

### C. Composite

Use when the user wants the exact generated image but one local correction is required. Keep the generated image as the background and replace only the flawed region with a clean rendered layer.

For RSVP alignment, composite the word/guide area with a deterministic text layer.

## Step 7 - If Implementing In Remotion

For standalone long-form thumbnail stills:

- Use a 16:9 composition and output size such as 3840x2160 or 1920x1080.
- Do not route through a 9:16 Shorts composition unless making a separate Shorts poster.
- Render a still preview and inspect it at small size before calling it final.

For frame-0 poster frames:

- Keep frame 0 visually distinct if it is meant to be selected as the thumbnail.
- Make frame 1 onward the actual video, unless the user wants the poster to last longer.
- Do not render the full video unless the user explicitly asks.
- Render only a still preview for review:

```bash
npx remotion still src/index.ts <CompositionName> <output.png> --frame=0
```

If using a generated image as frame 0:

- Copy the image into `public/`.
- Import it with `staticFile()`.
- Use `<Img src={...} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />`.
- Verify the still at the final video dimensions.

If rebuilding RSVP text:

- Use real font rendering, not split spans that create unnatural spacing.
- Center the ORP/highlight by measuring text and shifting the full word so the highlight center aligns with the guide line.
- Verify visually with a frame-0 still.

## Output Style

When reporting back:

- Show the thumbnail image when possible.
- State the target surface and aspect ratio used.
- State whether only the still was rendered or the full video was rendered.
- Mention any caveats: crop risk, text issues, brand mismatch, alignment errors.
- Keep the answer practical and honest.
