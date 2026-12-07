---
name: distribution-youtube-shorts-captions
description: >
  Generate YouTube Shorts titles, captions, descriptions, hashtags, and upload metadata for a video, using current web research and a clear split between scroll-stopping copy and metadata/conversion copy.
---

> `<APP>` and `<APP_URL>` stand for the app these videos promote. The real name and URL are under App in `~/.agents/PRIVATE.md`.

# distribution-youtube-shorts-captions

Use this skill when the user points to a video they want to upload as a YouTube Short and wants the title/caption, description, hashtags, or upload copy.

## Core Principle

Do not reuse the same copy everywhere.

- **Title/caption job:** stop the scroll or earn the click. It should be short, curiosity-led, and instantly understandable.
- **Description job:** give YouTube context, include the soft conversion path, and carry hashtags/links without making the title look spammy.

For <APP>-style reading videos, keep the tone soft, specific, and not hard-sell. The video should feel like a reading experiment, not an ad.

## Step 1 - Inspect The Video

If the user provides a local video path, screenshot folder, transcript, or YouTube upload context, inspect what is available before writing copy.

Extract or infer:

- The first-frame promise
- The first 1-3 seconds hook
- The actual challenge/result in the video
- Any on-screen text the title should match
- Whether the video is for <APP>, a general account, or another brand
- Any product link or CTA the user wants

If the video content is unclear, ask for the missing transcript or summarize the uncertainty before writing copy.

## Step 2 - Search Current Guidance

When the user asks for best practices, virality, retention, hashtags, emojis, Shorts upload behavior, or current platform rules, search the web first. Use the current year in every query.

Search angles:

- `YouTube Shorts title best practices retention [year]`
- `YouTube Shorts description best practices hashtags [year]`
- `YouTube Shorts hashtags title vs description [year]`
- `YouTube Help video title description hashtags Shorts [year]`
- `YouTube Shorts caption description difference [year]`

Prefer official YouTube Help/Creator sources for platform behavior. Use creator-marketing sources only for tactics and treat them as advice, not law.

Verify:

- Whether hashtags can appear in title and/or description
- Whether `#Shorts` is necessary for Shorts discovery
- Current hashtag limits or spam warnings
- Whether emojis are recommended for the target tone
- Any current Shorts-specific title/description behavior

## Step 3 - Write The Title / Caption

Generate 3-7 title options, then recommend one.

Rules:

- 25-55 characters is usually the sweet spot.
- Make one clear promise or challenge.
- Match the actual thumbnail/on-screen hook.
- Prefer a question, impossible-sounding challenge, or specific outcome.
- Do not put hashtags in the title unless there is a strong reason.
- Avoid emojis for serious/productivity/ADHD reading content unless the brand voice asks for them.
- Avoid clickbait that the video does not pay off.

Good <APP> patterns:

```text
Can You Read 900 WPM?
Most People Can't Read This Fast
Your Brain Will Fight This
This Reading Test Gets Weird
Can Your Focus Keep Up?
```

For <APP>, default recommendation:

```text
Can You Read 900 WPM?
```

## Step 4 - Write The Description

The description should not duplicate the title. It should add context, keywords, and a soft conversion path.

Recommended structure:

```text
[One-line challenge or context.]

[One sentence connecting the video to the target audience/problem.]

[Soft CTA or link, if available.]

[3-5 relevant hashtags.]
```

<APP> default:

```text
Try the 900 WPM reading test.

<APP> makes reading experiments for ADHD brains who want to focus without losing their place.

Try <APP>: <APP_URL>

#Shorts #ADHD #SpeedReading #ReadingTips
```

If the user does not want a hard sell, keep the CTA gentle:

```text
Follow for more reading experiments for ADHD brains.
```

## Step 5 - Hashtags

Use 3-5 hashtags in the description, not the title, unless the user explicitly wants hashtag-led titling.

Mix:

- 1 format hashtag: `#Shorts`
- 1 audience hashtag: `#ADHD`
- 1 topic hashtag: `#SpeedReading` or `#ReadingTips`
- 1 optional problem/benefit hashtag: `#Focus` or `#Productivity`

Avoid:

- Huge unrelated viral hashtags
- Long hashtag walls
- Repeating every word in the title as a hashtag
- Medical claims or diagnosis language beyond audience context

## Step 6 - Emojis

Default for <APP>: no emojis in the title and no emojis in the description.

Use emojis only if:

- The platform/account tone is playful
- The emoji makes the title easier to parse
- It does not make the product feel cheap or spammy

For ADHD/focus/reading content, clean text usually feels more credible.

## Step 7 - Output Format

Give the user copy they can paste directly.

Use this format:

```markdown
**Recommended**

Title:
```txt
[title]
```

Description:
```txt
[description]
```

Hashtags:
```txt
[hashtags only]
```

**Why**
- [short reason]
- [short reason]
```

If useful, include 2-4 alternate titles after the recommended version.

Keep the answer practical. Do not bury the paste-ready copy under a long essay.
