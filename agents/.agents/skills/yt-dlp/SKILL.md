---
name: yt-dlp
description: 'Expert guidance for downloading videos and extracting metadata from TikTok, YouTube, and 1800 plus sites via yt-dlp CLI. Auto-activates when downloading videos, extracting metadata, analyzing social media content, or troubleshooting yt-dlp errors.'
---

# yt-dlp — Video Download and Metadata Extraction

> Download videos and extract structured metadata from TikTok, YouTube, and 1800+ sites via the `yt-dlp` CLI.

## ⚡ Self-Update (recursive, runs at activation)

<!-- Last verified: 2026-04-30 -->

Ask the user:
> **Run self-update?** I can search the web for the latest yt-dlp flags, TikTok extractor changes, and cookie auth methods before proceeding. **(y/n)**

If **no**, skip to main instructions. If **yes**:

1. Search: `"yt-dlp TikTok best practices flags cookies [CURRENT_YEAR]"` (limit to 3 searches)
2. Search: `"yt-dlp common errors 403 extractor update [CURRENT_YEAR]"`
3. Search: `"self-improving AI workflow self-update best practices [CURRENT_YEAR]"` ← meta-search
4. Compare with instructions below and note any updates
   - If new flags or auth methods are found → update the relevant section
   - If a better self-update pattern is found → update **this self-update section itself**
   - **Scope guardrail**: Update content sections and this self-update section. **Never modify the skill's core structure or flow.**
5. Report: `🔄 Self-Update: [X methods checked, Y updated] | Meta: [self-update pattern checked] | Last verified: [DATE]`
6. If nothing found, report `🔄 Self-Update: checked, no changes found` and proceed.

## When to Use

- User wants to download a video from TikTok, YouTube, or any supported site
- User needs video metadata (views, likes, description, hashtags) without downloading
- User is building a content analysis or research pipeline
- User encounters 403, bot detection, or cookie errors with yt-dlp
- User asks about batch downloading or archiving videos

## Prerequisites

- **yt-dlp** installed via `pipx install yt-dlp` (isolated Python environment)
- **ffmpeg** installed (required for merging video+audio streams)
- Verify with: `yt-dlp --version` and `ffmpeg -version`
- For TikTok: user must be logged into TikTok in their browser (Chrome recommended)

## Command Reference

### Single Video Download

```bash
# Basic download with full metadata
yt-dlp "URL" \
  --write-info-json \
  --cookies-from-browser chrome \
  -o "%(uploader)s - %(title).50s [%(id)s].%(ext)s"

# With subtitles and thumbnail
yt-dlp "URL" \
  --write-info-json \
  --write-subs \
  --write-auto-subs \
  --write-thumbnail \
  --cookies-from-browser chrome \
  -o "%(uploader)s - %(title).50s [%(id)s].%(ext)s"
```

### Metadata Only (No Video Download)

```bash
# Save metadata JSON without downloading video
yt-dlp "URL" --write-info-json --skip-download --cookies-from-browser chrome

# Print metadata to stdout as JSON (for piping)
yt-dlp "URL" --skip-download --print-json --cookies-from-browser chrome
```

### Batch Download

```bash
# From a URL list file (one URL per line, # for comments)
yt-dlp -a urls.txt \
  --write-info-json \
  --cookies-from-browser chrome \
  --download-archive done.txt \
  --sleep-requests 2 \
  -o "%(uploader)s/%(upload_date)s - %(id)s.%(ext)s"
```

### Key Flags

| Flag | Purpose |
|------|---------|
| `--write-info-json` | Save all metadata as `.info.json` (description, hashtags, stats) |
| `--write-subs` | Download creator-added subtitles |
| `--write-auto-subs` | Download auto-generated captions |
| `--write-thumbnail` | Download video thumbnail |
| `--skip-download` | Extract metadata only, no video file |
| `--print-json` | Output metadata JSON to stdout |
| `--cookies-from-browser chrome` | Use Chrome cookies for auth (critical for TikTok) |
| `--cookies cookies.txt` | Use exported cookie file (for headless/server use) |
| `--impersonate chrome` | Mimic real browser to bypass bot detection |
| `-o "TEMPLATE"` | Custom output filename template |
| `-a urls.txt` | Read URLs from a file |
| `--download-archive done.txt` | Track downloads to prevent duplicates |
| `--sleep-requests N` | Wait N seconds between requests (anti-rate-limit) |
| `-S "res:1080,vcodec:h264"` | Sort/select format by resolution and codec |
| `-J` | Dump full JSON info (useful to probe URL type) |
| `--restrict-filenames` | Remove special chars from filenames |
| `--embed-metadata` | Write metadata into the video file itself |
| `-U` | Self-update yt-dlp to latest stable |
| `--update-to nightly` | Update to nightly build (when stable extractor is broken) |

### Output Template Fields

| Field | Example |
|-------|---------|
| `%(title)s` | Video title |
| `%(id)s` | Video ID |
| `%(uploader)s` | Creator username |
| `%(upload_date)s` | Upload date (YYYYMMDD) |
| `%(upload_date>%Y)s` | Upload year only |
| `%(duration)s` | Duration in seconds |
| `%(view_count)s` | View count |
| `%(like_count)s` | Like count |
| `%(ext)s` | File extension |
| `%(playlist)s` | Playlist name |

### Info JSON Fields (TikTok)

The `.info.json` file contains these useful fields for analysis:

| Field | Content |
|-------|---------|
| `title` / `description` | Caption text including hashtags |
| `uploader` / `uploader_id` | Creator handle and numeric ID |
| `upload_date` | Date string (YYYYMMDD) |
| `duration` | Length in seconds |
| `view_count` | Views |
| `like_count` | Likes |
| `comment_count` | Comments |
| `repost_count` | Shares/reposts |
| `save_count` | Bookmarks |
| `track` / `artists` | Audio/music info |
| `thumbnails` | Array of thumbnail URLs |

Extract specific fields with `jq`:

```bash
jq '{title, description, view_count, like_count, comment_count}' video.info.json
```

## Troubleshooting

### 403 Forbidden / Bot Detection

1. **Update yt-dlp**: `yt-dlp -U` (or `--update-to nightly` if stable is broken)
2. **Use cookies**: `--cookies-from-browser chrome` (must be logged in)
3. **Try impersonation**: `--impersonate chrome`
4. **Close Chrome first**: browser may lock the cookie database
5. **Check manually**: open the URL in incognito — if it fails there, the video is unavailable

### macOS Keychain Prompt

When using `--cookies-from-browser chrome`, macOS will show a Keychain prompt asking for permission to access Chrome Safe Storage. **Enter your Mac login password and click "Always Allow"** — this is normal and safe. It lets yt-dlp decrypt Chrome cookies.

### TikTok Slideshow Posts

TikTok slideshows are treated as playlists. Use `-J` first to probe the URL structure before downloading.

### Rate Limiting

For bulk downloads, use `--sleep-requests 2` to add delays between requests. Consider residential proxies for large-scale extraction.

### Stale Cookies

If downloads start failing after working previously, re-export cookies or ensure you are still logged into the site in your browser.

## Config File

Store persistent defaults at `~/.config/yt-dlp/config`:

```text
# Default output template
-o "%(uploader)s/%(upload_date)s - %(title).50s [%(id)s].%(ext)s"

# Always save metadata
--write-info-json

# Use Chrome cookies by default
--cookies-from-browser chrome

# Prevent re-downloading
--download-archive ~/.config/yt-dlp/archive.txt

# Safe filenames
--restrict-filenames
```

## AI Analysis Pipeline Pattern

For content research workflows (e.g., TikTok viral analysis):

1. **Download**: `yt-dlp` with `--write-info-json` to get video + metadata
2. **Upload**: Send video to Gemini Files API (`gemini.upload_file()`)
3. **Analyze**: Run structured prompt to extract hooks, editing pace, script templates
4. **Parse**: Use `jq` or Python `json` to extract engagement metrics from `.info.json`

```bash
# Step 1: Download batch
yt-dlp -a urls.txt --write-info-json --cookies-from-browser chrome \
  --download-archive done.txt --sleep-requests 2 \
  -o "research/%(uploader)s - %(id)s.%(ext)s"

# Step 2: Extract key metrics from all info files
for f in research/*.info.json; do
  jq -r '[.uploader, .view_count, .like_count, .comment_count, .description[:80]] | @tsv' "$f"
done | column -t -s $'\t'
```

## Rules

1. **Always use `--cookies-from-browser chrome`** for TikTok — unauthenticated requests get 403
2. **Always use `--write-info-json`** when the goal includes metadata extraction
3. **Never share or log cookie files** — they contain active session credentials
4. **Run `yt-dlp -U` before large batch jobs** — TikTok breaks extractors frequently
5. **Use `--download-archive`** for batch jobs to prevent duplicate downloads
6. **Use `--sleep-requests`** for bulk downloads to avoid IP bans
7. **Confirm with user before large batch downloads** — they consume bandwidth and disk space
8. **Use `--skip-download` when only metadata is needed** — saves time and bandwidth
