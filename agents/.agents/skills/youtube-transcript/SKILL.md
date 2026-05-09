---
name: youtube-transcript
description: >
  Extract a YouTube video transcript from a URL — give a link, get the full text back
---

# youtube-transcript

Converted from Antigravity global workflow `youtube-transcript.md`. Follow these instructions when the user invokes /youtube-transcript or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.


// turbo-all

## Instructions

When the user invokes `/youtube-transcript` (or provides a YouTube link and asks for the transcript), extract the full transcript and return it.

### Step 1 — Get the YouTube URL

If the user didn't already provide a URL, ask:
> **Paste the YouTube URL** (any format works: youtube.com/watch?v=, youtu.be/, embed/, shorts/)

### Step 2 — Use the project venv

The `youtube-transcript-api` is pre-installed in a persistent venv at `~/agy-playgrounds/yt_transcipt/.venv/`.

**Do NOT run `pip install` every time.** Just use the venv Python directly:
- Binary: `~/agy-playgrounds/yt_transcipt/.venv/bin/python3`

If the venv doesn't exist or the module is missing, recreate it:
```bash
python3 -m venv ~/agy-playgrounds/yt_transcipt/.venv
~/agy-playgrounds/yt_transcipt/.venv/bin/pip install --quiet youtube-transcript-api
```

### Step 3 — Extract transcript

Run this Python command, replacing `VIDEO_URL` with the user's URL:

```bash
~/agy-playgrounds/yt_transcipt/.venv/bin/python3 -c "
from urllib.parse import urlparse, parse_qs
import sys

url = 'VIDEO_URL'
parsed = urlparse(url)

# Extract video ID from any YouTube URL format
vid = None
if parsed.hostname in ('youtu.be', 'www.youtu.be'):
    vid = parsed.path[1:].split('?')[0]
elif parsed.hostname in ('youtube.com', 'www.youtube.com', 'm.youtube.com'):
    if parsed.path == '/watch':
        vid = parse_qs(parsed.query).get('v', [None])[0]
    elif parsed.path.startswith(('/embed/', '/v/', '/shorts/')):
        vid = parsed.path.split('/')[2]

if not vid:
    print('ERROR: Could not extract video ID from URL', file=sys.stderr)
    sys.exit(1)

from youtube_transcript_api import YouTubeTranscriptApi
try:
    api = YouTubeTranscriptApi()
    transcript = api.fetch(vid)
    full_text = ' '.join(snippet.text for snippet in transcript.snippets)
    print(full_text)
except Exception as e:
    print(f'ERROR: {e}', file=sys.stderr)
    sys.exit(1)
"
```

### Step 4 — Return the transcript

Return the full transcript text to the user. If it's very long (>5000 words), save it to an artifact markdown file instead of dumping it into the chat.

Format the output as:

```
📝 Transcript for: [VIDEO_URL]
Video ID: [ID]
---
[full transcript text]
```

## Error Handling

| Error | Cause | What to tell the user |
|---|---|---|
| `Could not extract video ID` | Malformed URL | Ask for the correct URL |
| `SubtitlesDisabled` | Creator disabled captions | No transcript available for this video |
| `NoTranscriptFound` | No captions exist | Try a different video, or check if captions are available |
| `VideoUnavailable` | Private, deleted, or region-locked | Video can't be accessed |
| `RequestBlocked` / `IpBlocked` | YouTube blocking cloud IPs | Must run locally, not on cloud servers |

## Rules

1. **Accept any YouTube URL format** — watch, youtu.be, embed, shorts
2. **Use `urllib.parse`** for ID extraction — not brittle regex
3. **Always `pip install --quiet`** — don't spam install output
4. **Save long transcripts to artifact** — don't flood the chat with 10k words
5. **Never hardcode video IDs** — always parse from the user's URL
