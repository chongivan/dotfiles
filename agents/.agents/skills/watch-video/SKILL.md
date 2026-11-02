---
name: watch-video
description: >
  Analyze videos from URLs or local files using a /watch-style workflow:
  download when needed, extract representative frames, obtain transcript/audio
  text, then summarize or answer questions about visual and spoken content.
  Use when the user says /watch, asks Codex to watch a video, analyze a
  screen recording, summarize a YouTube/TikTok/Loom/video file, or inspect
  what happens visually over time.
---

# watch-video

Use this skill when the user asks to watch, analyze, summarize, or answer
questions about a video. This is the Codex-side version of the Brad Automates
`/watch` idea: turn video into transcript plus timestamped frames that Codex can
inspect.

## Quick Invocation

When the user writes:

```text
/watch <video-url-or-path> [question]
```

Interpret it as:

```text
Analyze this video by extracting a transcript and representative frames, then
answer the optional question with timestamped evidence.
```

If the prompt does not start with `/watch` but clearly asks to watch/analyze a
video, use the same workflow.

## Workflow

1. Identify the source:
   - Local video file: use the provided path directly.
   - Web video URL: use `yt-dlp` when available to download metadata, captions,
     and a local copy.
   - YouTube URL with transcript-only request: use the `youtube-transcript`
     skill first when it is available.

2. Collect audio/text evidence:
   - Prefer manual captions/subtitles when available.
   - Then prefer auto captions.
   - If captions are unavailable and transcription is required, use an installed
     Whisper-compatible tool when available.
   - If no transcript can be obtained, continue with visual analysis and say
     audio/transcript was unavailable.

3. Collect visual evidence:
   - Use `ffmpeg`/`ffprobe` when available.
   - For short videos or screen recordings: sample enough frames to preserve UI
     and motion changes.
   - For longer videos: sample representative frames, key scenes, or a narrower
     requested time range.
   - Prefer timestamped filenames such as `frame-00-01-23.jpg`.
   - Use crisp PNGs for UI text or bug reports; JPG is fine for general video.

4. Inspect the evidence:
   - Read transcript segments and inspect representative frames.
   - Align visual observations with timestamps when possible.
   - For UI/screen recordings, focus on state changes, visible text, clicks,
     errors, layout shifts, and the moment the issue appears.

5. Answer the user:
   - Start with the direct answer or concise summary.
   - Include timestamps for important claims.
   - Distinguish spoken content from visual observations.
   - Mention limitations such as sparse sampling, missing captions, inaudible
     audio, or low-resolution frames.

## Defaults

- General summary: sample about 1 frame every 5-10 seconds, capped around 80
  frames unless the user requests more detail.
- UI bug report: sample densely around the failure moment, or every 1-2 seconds
  if the moment is unknown.
- Specific timestamp question: extract several frames around the requested time,
  not the entire video.
- Long talk/tutorial: rely primarily on transcript plus occasional frames for
  slides, demos, and visual context.

## Tooling Notes

- `yt-dlp` is for downloading web videos/captions.
- `ffmpeg` and `ffprobe` are for metadata and frame extraction.
- Whisper or captions provide speech text.
- Do not claim native video understanding. Explain that the skill analyzes video
  through frames plus transcript/audio text.
- Avoid downloading private or copyrighted video unless the user has access and
  the request is for personal analysis.

## Future Option: Claude Code Video Vision

Option 1 from the prior research was `jordanrendric/claude-video-vision`.
Remember it as the heavier-duty alternative if this `/watch`-style skill becomes
limiting.

Why option 1 may be better later:

- It is a full Claude Code plugin with MCP tools, not only a skill workflow.
- It exposes commands such as `/watch-video` and `/setup-video-vision`.
- It supports multiple audio backends: Gemini API, local Whisper, and OpenAI
  Whisper.
- It provides structured tools such as video metadata, detail queries, and
  cached sessions.
- It is better suited for repeated, configurable video work.

For now, prefer this skill's simpler `/watch` workflow unless the user asks to
evaluate or install the heavier plugin-style approach.
