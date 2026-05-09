---
name: gws
description: >
  interact with Google Workspace (Drive, Sheets, Docs, Gmail, Calendar) via the gws CLI
---

# gws

Converted from Antigravity global workflow `gws.md`. Follow these instructions when the user invokes /gws or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.

// turbo-all

## Setup

The `gws` CLI (`@googleworkspace/cli`) is already installed and authenticated:

- **Account:** `<main Google account>`
- **Project:** `<PROJECT_ID>` (Google Workspace CLI)
- **Scopes:** Drive, Sheets, Docs, Gmail, Calendar
- **Credentials:** `~/.config/gws/credentials.enc` (encrypted, AES-256-GCM, macOS Keyring)
- **Client config:** `~/.config/gws/client_secret.json`

**Do NOT re-install or re-authenticate.** It's ready to use.

## Command Pattern

```
gws <service> <resource> [sub-resource] <method> [flags]
```

### Key Flags

| Flag | Purpose |
|------|---------|
| `--params '<JSON>'` | URL/query parameters (e.g. `pageSize`, `fileId`) |
| `--json '<JSON>'` | Request body for POST/PATCH/PUT |
| `--upload <PATH>` | Upload a local file |
| `--output <PATH>` | Save binary response to file |
| `--format <FMT>` | Output: `json` (default), `table`, `yaml`, `csv` |
| `--page-all` | Auto-paginate through all results |
| `--dry-run` | Validate without sending |

### Discovering Commands

- `gws <service> --help` — list resources and methods
- `gws schema <service>.<resource>.<method>` — inspect params, types, and defaults

## Quick Reference

### Drive

```bash
# List files
gws drive files list --params '{"pageSize": 10}'

# Search files
gws drive files list --params '{"q": "name contains \"report\"", "pageSize": 10}'

# Get file metadata
gws drive files get --params '{"fileId": "FILE_ID"}'

# Upload a file (helper)
gws drive +upload ./file.pdf
gws drive +upload ./file.pdf --parent FOLDER_ID
gws drive +upload ./data.csv --name 'Sales Data.csv'

# Create a folder
gws drive files create --json '{"name": "My Folder", "mimeType": "application/vnd.google-apps.folder"}'

# Delete a file
gws drive files delete --params '{"fileId": "FILE_ID"}'
```

### Sheets

```bash
# Create a spreadsheet
gws sheets spreadsheets create --json '{"properties": {"title": "Q1 Budget"}}'

# Read values (helper)
gws sheets +read --spreadsheet SPREADSHEET_ID --range 'Sheet1!A1:D10'

# Append rows (helper)
gws sheets +append --spreadsheet SPREADSHEET_ID --values 'Alice,100,true'
gws sheets +append --spreadsheet SPREADSHEET_ID --json-values '[["a","b"],["c","d"]]'
```

### Docs

```bash
# Create a document
gws docs documents create --json '{"title": "My Document"}'

# Get a document
gws docs documents get --params '{"documentId": "DOC_ID"}'

# Append text (helper)
gws docs +write --document-id DOC_ID --text 'Hello, world!'
```

### Gmail

```bash
# Check inbox (helper — unread summary)
gws gmail +triage

# Send email (helper)
gws gmail +send --to user@example.com --subject "Hi" --body "Hello"

# List messages
gws gmail users messages list --params '{"userId": "me", "maxResults": 10}'

# Search messages
gws gmail users messages list --params '{"userId": "me", "q": "from:someone@example.com is:unread"}'
```

### Calendar

```bash
# List upcoming events
gws calendar events list --params '{"calendarId": "primary", "timeMin": "2026-01-01T00:00:00Z", "maxResults": 10, "singleEvents": true, "orderBy": "startTime"}'

# Create an event
gws calendar events insert --params '{"calendarId": "primary"}' --json '{"summary": "Meeting", "start": {"dateTime": "2026-03-10T10:00:00+08:00"}, "end": {"dateTime": "2026-03-10T11:00:00+08:00"}}'
```

## Rules

1. **Always use `gws` CLI** — do NOT use the google-docs MCP (it has been removed)
2. **NEVER use `read_url_content` for Google Workspace URLs** — Google Docs/Sheets/Drive URLs require authentication and JS rendering. Raw HTTP fetches will ALWAYS fail. Use `gws` CLI for everything.
3. **Unknown ID? Use Drive first** — if you receive a file/folder ID and don't know its type, ALWAYS start with `gws drive files get --params '{"fileId": "ID"}'`. The Drive API works for ANY file type (docs, sheets, folders, etc.) and the `mimeType` field tells you what it is. Do NOT guess and pass it to `docs` or `sheets` API blindly.
4. **Use helpers when available** — commands prefixed with `+` (e.g. `+upload`, `+read`, `+append`, `+write`, `+send`, `+triage`) are simpler than raw API calls
5. **Use `gws schema`** to discover exact parameter names when unsure
6. **Set `--format table`** when displaying results to the user for readability
7. **Always use `--params`** for query parameters — do NOT pass them as CLI flags
8. **For Gmail, `userId` is always `"me"`** — the authenticated user
9. **Shell must have mise activated** — prefix commands with: `export PATH="/opt/homebrew/bin:$PATH" && eval "$(mise activate zsh)" &&`

## Troubleshooting

- **401 error** → run `gws auth login -s drive,sheets,docs,gmail,calendar` to re-auth
- **403 error** → the API may not be enabled; gws will show a URL to enable it
- **Unknown service** → run `gws --help` to see the full list of available services
- **Unknown parameters** → run `gws schema <service>.<resource>.<method>` to see exact param names
