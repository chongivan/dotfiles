---
name: distribution-tiktok-captions
description: Generate a copy-paste-ready TikTok caption with hashtags, cover guidance, music guidance, and current upload-toggle recommendations from a video file, concept, or TikTok posting-screen screenshot. Use when the user wants TikTok captions or hashtags, TikTok SEO wording, cover selection, or help configuring comments, reuse, disclosure, AI labels, copyright checks, visual search, upload quality, device saves, language, or audience controls.
---

# Distribution TikTok Captions

## Output Goal

Create practical TikTok upload copy and posting recommendations for a specific video. Favor concise, searchable, challenge-driven copy over generic promotion. Make the first output directly pasteable into TikTok.

## Workflow

1. Inspect the video or source.
   - If a local video is provided, analyze it with the video-inspection workflow: duration, first-frame/cover behavior, visible text, major beats, audio source, CTA, and target audience.
   - If source code or a brief exists, read it to recover the exact script and intent.
   - If posting-screen screenshots are provided, inventory every visible field and toggle. Answer the current screen first.
   - If the video cannot be inspected, clearly say so and work from the user's description.

2. Search current web guidance.
   - Use web search for every TikTok platform-behavior or best-practice claim.
   - Include the current year in search queries.
   - Prefer official TikTok, TikTok Business, Meta/Instagram, and platform help sources. Use reputable social media industry sources only when official docs are thin.
   - Verify time-sensitive settings such as covers, cross-posting, music/copyright checks, AI labeling, watermark behavior, reuse/remix controls, visual search, upload quality, language, and audience controls.
   - If an app toggle is visible but not documented publicly, say that the recommendation is based on the current UI wording and the video's use case. Do not invent a platform-performance claim.

3. Generate the upload package.
   - Ready-to-paste caption: one combined block containing the caption and hashtags exactly as they should appear in TikTok's single description field.
   - Variants: 3-5 alternatives with different angles.
   - Upload settings: list each visible/relevant toggle as ON, OFF, or CONDITIONAL with a one-line reason.
   - Cover/thumbnail note: what the selected cover should say and whether frame 0 should be a cover.
   - Music note: distinguish TikTok-native audio from uploaded/third-party audio.
   - Cross-posting note: when to post separately to Instagram/Reels versus sharing from TikTok.

## Caption Heuristics

- Lead with the strongest concrete hook from the video: number, challenge, result, contradiction, or identity.
- Make the viewer's next action obvious. Prefer comment prompts like "Drop the speed where you lost it" over vague engagement bait.
- Keep the main caption short enough to scan before the video loop matters.
- Put one or two searchable topic phrases naturally in the sentence; do not rely on hashtags alone.
- Preserve searchable keywords in plain text; do not replace important words with emojis.
- Avoid generic claims such as "this will change your life" unless the video genuinely earns them.
- For challenge videos, use a direct test frame:
  - "900 WPM broke my brain. Could you keep up? Drop the speed where you lost it"
  - "Be honest: did you read this, or did your brain start guessing?"
  - "Where did this turn into a blur?"

## Emoji Rules

- Use emojis sparingly: usually 0-2.
- Use an emoji only when it clarifies tone or action.
- Good TikTok caption uses:
  - Down pointer for comments: "Drop your score 👇"
  - Brain for cognitive/ADHD/reading content: "🧠"
  - Eyes for observation/readability hooks: "👀"
- Avoid emoji walls, random fire icons, and replacing searchable words with emoji.
- If the caption already feels strong without emoji, skip emoji.

## Hashtag Rules

- Put hashtags in the same TikTok description field as the caption. Never present them as a separate field.
- Use a blank line between the prose and hashtags for readability unless the user needs an ultra-short one-line caption.
- Default to 3-5 tightly relevant hashtags, but treat that count as a heuristic rather than a TikTok rule.
- Mix:
  - One broad category tag, such as `#booktok`, `#learnontiktok`, or `#productivity`
  - Two specific content tags, such as `#speedreading`, `#readingchallenge`, `#readingtips`
  - One audience tag, such as `#adhdreading`, `#neurodivergent`, or a niche identity tag when relevant
- Do not rely on `#fyp`, `#viral`, or unrelated trend tags as the core strategy.
- Prefer literal search phrases over vague compound tags. For example, prefer `#HiddenObject` and `#FindTheCat` over `#ChallengeTikTok`.
- Use TikTok Creator Search Insights or current Creative Center data when account/topic-specific search data is available.

## TikTok Settings Guidance

Confirm these with current web research before answering, because TikTok changes settings.

- Who can view:
  - Recommend `Everyone` for public discovery-oriented posts.
  - Use a restricted audience only when the user asks for privacy or the content requires it.
- Allow comments:
  - Recommend ON for puzzles, challenges, questions, and other comment-driven formats.
  - Recommend OFF only for sensitive or high-moderation-risk content.
- Allow reuse of content:
  - Recommend ON for challenge, reaction-friendly, educational, memeable, or duet/stitch-friendly content.
  - Recommend OFF for sensitive, client-confidential, personal, or brand-controlled content.
  - Distinguish reuse controls from AI-remix/training controls if the UI separates them.
- Auto-check sound copyright:
  - Recommend ON when the uploaded file includes original, third-party, or uncertain music/audio.
  - If the uploaded master is silent and all music is added from TikTok's own sound picker, mark this OPTIONAL; TikTok controls the selected platform audio.
  - For business/product accounts, prefer TikTok-cleared sounds or the Commercial Music Library.
- Content disclosure and ads:
  - Recommend OFF for ordinary original entertainment with no brand, product, service, sponsorship, affiliate relationship, or self-promotional commercial content.
  - Recommend ON when the post promotes the user's business or any third-party brand/product/service. Select the accurate disclosure type.
- AI-generated content:
  - Recommend ON when the visuals, audio, or video were completely generated or significantly edited with AI, including obvious cartoons. TikTok encourages disclosure for AIGC and requires it for realistic AIGC.
  - Recommend OFF for content that was not generated or significantly edited with AI. Never label ordinary non-AI content as AI-generated.
  - State that TikTok says enabling the accurate AI label does not affect distribution by itself when the content follows its rules.
- Allow visual search:
  - Recommend ON for public art, objects, products, scenery, puzzles, and discovery-oriented visual content unless the user has privacy, exclusivity, or matching concerns.
  - Recommend OFF for sensitive imagery, unreleased client work, faces/locations needing privacy, or content the user does not want used for visual matching.
  - If current official documentation is unavailable, identify this as a use-case judgment based on the UI wording, not a proven reach boost.
- Allow high-quality uploads:
  - Recommend ON for finished masters. Confirm the source is ideally 1080x1920 H.264 at 30 or 60 fps.
  - Recommend uploading on stable Wi-Fi and avoiding another export through TikTok before posting.
- Save to device:
  - Recommend OFF when the user already has a clean original master.
  - Recommend ON only when TikTok contains the only edited version and the user needs a backup.
- Save posts with watermark:
  - Recommend OFF when the creator has a clean master or will post elsewhere.
  - Recommend ON only when they explicitly want saved copies branded with the TikTok watermark.
  - Treat this separately from `Save to device`; if saving is OFF, watermark preference may have no immediate effect but should still default OFF for cross-platform workflows.
- Select video language:
  - Set it to the language of spoken words, on-screen text, and caption. For English text with no speech, use the appropriate English locale.
  - Do not promise that language selection alone improves distribution; it primarily supports accurate captioning and classification.
- Audience controls / 18+:
  - Recommend OFF for general-audience puzzles, animation, education, and harmless entertainment.
  - Recommend ON only when the content genuinely should be limited to viewers aged 18 and older.
- Location:
  - Leave blank for globally relevant content.
  - Add a location only when the place is real and meaningfully relevant to discovery or the story.
- Instagram sharing:
  - Prefer posting separately from the clean master MP4 to Instagram Reels.
  - Avoid cross-posting watermarked TikTok exports to Instagram unless convenience matters more than reach/originality.

## Cover and Frame 0

- Do not require frame 0 to be the thumbnail.
- For TikTok, the first visible moment should hook in autoplay; a static cover-only opening can hurt retention.
- A one-frame cover fallback is acceptable, but manually choose a strong cover in TikTok when possible.
- Recommend cover text that is short and legible, such as:
  - `900 WPM TEST`
  - `CAN YOU READ THIS?`
  - `WHERE DID YOU LOSE IT?`

## Response Format

Keep the response practical:

```text
Ready-to-paste TikTok caption:
<caption sentence with natural keywords>

<#Hashtag1 #Hashtag2 #Hashtag3>

Variants:
...

Settings:
- Allow comments: ON — ...
- Allow reuse of content: ON/OFF — ...
- Content disclosure and ads: ON/OFF — ...
- AI-generated content: ON/OFF — ...
- Auto-check sound copyright: ON/OFF/OPTIONAL — ...
- Allow visual search: ON/OFF — ...
- Allow high-quality uploads: ON — ...
- Save to device: ON/OFF — ...
- Save posts with watermark: ON/OFF — ...
- Video language: ...
- Audience controls (18+): ON/OFF — ...

Why:
...

Sources:
...
```

Include source links for researched platform claims. Separate sourced facts from your caption strategy judgment when it matters.
