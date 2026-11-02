---
name: tiktok-transcript
description: >
  Extract a TikTok video transcript from a URL. Use this when the user invokes
  /tiktok-transcript, provides a TikTok link and asks for the transcript, or wants
  reusable TikTok caption/transcript extraction in Codex. Prefer native TikTok
  subtitles via yt-dlp, then fall back to downloading audio and using speech-to-text.
---

# tiktok-transcript

Extract the transcript for a public TikTok video URL.

## Workflow

### 1. Get the TikTok URL

If the user did not provide a URL, ask for it.

Accept normal TikTok video URLs such as:

```text
https://www.tiktok.com/@username/video/1234567890
```

### 2. Probe for native subtitles

Use `yt-dlp` to check whether TikTok exposes subtitle tracks:

```bash
yt-dlp --list-subs --skip-download "TIKTOK_URL"
```

If network access is blocked by the sandbox, rerun the same command with escalation.

For TikTok failures, retry with one or more of:

```bash
yt-dlp --list-subs --skip-download --cookies-from-browser chrome "TIKTOK_URL"
yt-dlp --list-subs --skip-download --impersonate chrome "TIKTOK_URL"
yt-dlp --list-subs --skip-download --cookies-from-browser chrome --impersonate chrome "TIKTOK_URL"
```

Prefer English tracks in this order when available:

```text
eng-US
en
en.*
```

If multiple useful languages are present, mention them and use English unless the user asked for another language.

### 3. Download native subtitles when available

If `yt-dlp` lists subtitles, download the best matching VTT file:

```bash
yt-dlp --write-subs --write-auto-subs --sub-langs "eng-US,en.*" --sub-format vtt --skip-download -o "tiktok_%(id)s.%(ext)s" "TIKTOK_URL"
```

If the exact language code is known, prefer the exact code:

```bash
yt-dlp --write-subs --sub-langs eng-US --sub-format vtt --skip-download -o "tiktok_%(id)s.%(ext)s" "TIKTOK_URL"
```

Read the downloaded `.vtt`, remove:

- `WEBVTT`
- timestamp lines
- blank lines caused only by VTT formatting

Return the remaining caption text in reading order. Preserve sentence wording; only clean obvious subtitle formatting noise.

### 4. Fall back to speech-to-text if no subtitles exist

If no subtitles are available, download audio:

```bash
yt-dlp -x --audio-format mp3 -o "tiktok_%(id)s.%(ext)s" "TIKTOK_URL"
```

Then transcribe the audio using the best available local or API speech-to-text path. Suitable options:

- OpenAI speech-to-text, if API credentials are available
- local Whisper, if installed
- another project-provided transcription tool, if the repo already has one

If the audio file is too large for the chosen API, split or compress it with `ffmpeg` before transcription.

### 5. Return the transcript

Use this output shape:

```text
Transcript for: TIKTOK_URL
Video ID: VIDEO_ID
Source: native TikTok subtitles | speech-to-text fallback
Language: LANGUAGE_CODE_OR_UNKNOWN
---
FULL_TRANSCRIPT_TEXT
```

If the transcript is very long, save it as a local artifact and give the user the file path plus a short preview.

## Error Handling

| Situation | What to do |
|---|---|
| `Unable to download webpage` with DNS/network errors | Retry with escalated network access. |
| 403, bot detection, login wall, or challenge errors | Retry with `--cookies-from-browser chrome`; if needed add `--impersonate chrome`. |
| No subtitles listed | Download audio and use speech-to-text fallback. |
| Private/deleted/region-locked video | Tell the user the video cannot be accessed from this environment. |
| Slideshow/photo post | Explain that there may be no speech track; extract metadata or on-screen text only if separately requested. |

## Rules

1. Do not use `youtube-transcript-api` for TikTok URLs.
2. Always try native TikTok subtitles first; they are faster and keep the platform-provided timing/text.
3. Use `yt-dlp` for TikTok media/subtitle access.
4. Ask before using a non-local paid API if credentials or cost are unclear.
5. Do not invent transcript text. If neither subtitles nor audio transcription works, say what failed.
