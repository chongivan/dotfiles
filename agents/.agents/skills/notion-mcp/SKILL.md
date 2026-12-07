---
name: notion-mcp
description: >
  Initialize and interact with Notion workspace via @notionhq/notion-mcp-server MCP — use when the user asks about Notion, wants to add/query/manage items, or references their workspace
---

# notion-mcp

Converted from Antigravity global workflow `notion-mcp.md`. Follow these instructions when the user invokes /notion-mcp or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.


## Step 1 — Startup Ritual

When `/notion` is invoked, run a single call to verify connection and get entry count:

1. Call `mcp_notion_API-query-data-source` with data_source ID `<OPENCLAW_DATA_SOURCE_ID>`
   - Announce: `📡 query-data-source → POST /v1/data_sources/{id}/query`
2. If it succeeds, display the status block:

```
🔌 Initializing @notionhq/notion-mcp-server...
📡 Workspace: Ivan's Notion
🤖 Bot: Antigravity
📄 Connected page: OpenClaw
🗄️ Database: OpenClaw DB ([N] entries)
✅ Ready — what do you need?
```

If the call fails with 401, skip to the **Troubleshooting** section.

---

## Step 2 — Understand the Architecture

### How It Works
- Antigravity has a Notion MCP server configured
- The MCP server uses an **Internal Integration Token** (stored in `~/.gemini/antigravity/.env` as `NOTION_TOKEN`)
- Auth flow: `mcp_config.json` → `start-notion-mcp.sh` → sources `.env` → `npx @notionhq/notion-mcp-server`
- The bot only sees pages/databases explicitly **shared with the integration** in Notion (via `•••` → Connections → Antigravity)

### Workspace Structure
```
📄 AI Brain (root page, workspace-level)
├── 🗄️ OpenClaw DB (database) → general items as entries
└── 📄 Marketing (child page)
    └── 🗄️ YouTube Transcript Library (inline database) → transcript entries
```

### Critical IDs
The real values for each `<NAME>` below are under Notion in `~/.agents/PRIVATE.md`.

| Resource | ID | Use With |
|----------|----|----------|
| AI Brain (root page) | `<AI_BRAIN_PAGE_ID>` | `retrieve-a-page` |
| OpenClaw DB (database) | `<OPENCLAW_DB_ID>` | `post-page` (creating entries) |
| OpenClaw DB (data source) | `<OPENCLAW_DATA_SOURCE_ID>` | `query-data-source` (querying entries) |
| Marketing (page) | `<MARKETING_PAGE_ID>` | `retrieve-a-page`, `get-block-children` |
| YT Transcript Library (database) | `<YT_LIBRARY_DB_ID>` | `post-page` (creating transcript entries) |
| YT Transcript Library (data source) | `<YT_LIBRARY_DATA_SOURCE_ID>` | `query-data-source` (querying transcripts) |

> ⚠️ **database vs data_source**: API version 2025-09-03+ separates these. Use the **database ID** for creating entries. Use the **data_source ID** for querying. Mixing them up = 404 errors.

### OpenClaw DB Schema
| Property | Type | Options |
|----------|------|---------|
| Name | title | — |
| Category | select | Ideas, Research, Tasks, Marketing, Personal |
| Type | select | Bookmark, Note, Todo, Reference |
| Status | select | New, In Progress, Done, Archived |
| Date Added | date | — |
| URL | url | — |

### YouTube Transcript Library Schema
| Property | Type | Options |
|----------|------|---------|
| Name | title | Video title |
| Key Takeaways | rich_text | One readable sentence summarizing the video's core insight |
| Channel | url | YouTube channel link |
| Category | multi_select | SEO, Growth, Ads, Content, Branding, Product, Distribution |
| Status | select | Raw, Summarized, Actionable, Archived |
| Source URL | url | YouTube video link |
| Video ID | rich_text | YouTube video ID |
| Date Added | date | — |
| Duration | rich_text | e.g. "~24 min" |

> ⚠️ **Key Takeaways workflow:** Do NOT write directly to this column. Always **propose the content first** in bullet-point form, wait for the user to say it's passable, THEN input it via `patch-page`. Format:
> - Use `•` for main points, `◦` indented for sub-points
> - Each point should describe a specific tactic/action, not high-level fluff
> - Use `\n` for line breaks in the rich_text value
> - Example:
>   ```
>   • Recruited 85 UGC creators from Facebook groups at $20/video
>   • Used an AI agent to auto-replicate winning videos
>   • Ran a two-stage paywall
>     ◦ 3-page onboarding format
>     ◦ Hard gate at paid feature use
>   ```

Each transcript entry page body contains:
1. **📋 Summary** — AI-generated key takeaways (detailed, with numbered strategies and quotes)
2. **📜 Raw Transcript** — full text in a collapsible toggle

---

## Step 3 — Rules (FOLLOW EXACTLY)

1. **ANNOUNCE EVERY TOOL CALL** — before calling any `mcp_notion_API-*` tool, tell the user which tool and which Notion API endpoint it maps to. Format: `📡 [tool-name] → [METHOD] /v1/[endpoint]`
2. **ALWAYS query the database first** — call `mcp_notion_API-query-data-source` with data_source ID before creating anything
3. **Check for duplicates** — search existing entries by title before creating
4. **If exists** → tell the user, do NOT create a duplicate
5. **If new** → create a **database entry** (NOT a child page) using `mcp_notion_API-post-page` with **database ID**
6. **Set all properties** on new entries:
   - Name: descriptive title
   - Category: one of [Ideas, Research, Tasks, Marketing, Personal]
   - Type: one of [Bookmark, Note, Todo, Reference]
   - Status: "New" (default)
   - Date Added: today's date
   - URL: if applicable
7. **NEVER create child pages** under AI Brain root (use databases or Marketing sub-pages)
8. **Ask before creating new databases** — new databases are allowed but confirm with user first
9. **NEVER use `list_resources` or `read_resource`** — Notion MCP exposes tools, not resources. Those calls return empty.
10. **For transcript entries** — use the YT Transcript Library database ID, NOT OpenClaw DB
11. **Creating databases via MCP** — the `create-a-data-source` tool doesn't work in API v2025-09-03+. Use `curl` with the `POST /v1/databases` endpoint and Notion-Version `2022-06-28` instead.

---

## Step 4 — MCP Tool Quick Reference

| Task | Tool | Notion API Endpoint | Key Parameter |
|------|------|---------------------|---------------|
| Search by title | `post-search` | `POST /v1/search` | `query`, `filter` |
| Query database entries | `query-data-source` | `POST /v1/data_sources/{id}/query` | `data_source_id` |
| Create a new entry | `post-page` | `POST /v1/pages` | `parent.database_id` |
| Read page details | `retrieve-a-page` | `GET /v1/pages/{id}` | `page_id` |
| Read page content | `get-block-children` | `GET /v1/blocks/{id}/children` | `block_id` |
| Update entry properties | `patch-page` | `PATCH /v1/pages/{id}` | `page_id`, `properties` |
| Add content to a page | `patch-block-children` | `PATCH /v1/blocks/{id}/children` | `block_id`, `children` |
| Delete a block | `delete-a-block` | `DELETE /v1/blocks/{id}` | `block_id` |
| Get bot identity | `get-self` | `GET /v1/users/me` | — |
| List users | `get-users` | `GET /v1/users` | — |

### Creating an Entry — Example Pattern
```
1. Query: mcp_notion_API-query-data-source(data_source_id="<OPENCLAW_DATA_SOURCE_ID>")
2. Check results for duplicate titles
3. If no duplicate, create:
   mcp_notion_API-post-page(
     parent={"database_id": "<OPENCLAW_DB_ID>"},
     properties={
       "Name": {"title": [{"text": {"content": "Entry Title"}}]},
       "Category": {"select": {"name": "Ideas"}},
       "Type": {"select": {"name": "Note"}},
       "Status": {"select": {"name": "New"}},
       "Date Added": {"date": {"start": "2026-03-29"}}
     }
   )
```

---

## Step 5 — After the Ritual

Once status is displayed, ask:
> **What do you need?**
> - Add an item (idea, task, bookmark, note)
> - Query/search the database
> - Update an existing entry
> - Show all entries (with optional filters)

Wait for the user's instruction before taking action.

---

## Troubleshooting — 401 or Connection Errors

If the startup ritual fails:

1. **Check env var name** — must be exactly `NOTION_TOKEN=ntn_...` in `~/.gemini/antigravity/.env` (NOT `NOTION_API_TOKEN`)
2. **Check for trailing spaces/quotes** — no `NOTION_TOKEN="ntn_..."`, just `NOTION_TOKEN=ntn_...`
3. **Restart Antigravity** — MCP server reads env vars at startup only
4. **Verify token** — https://www.notion.so/profile/integrations
5. **Check page sharing** — the OpenClaw page must have the Antigravity integration connected (via `•••` → Connections)

### Known Bugs (Historical)
| Date | Bug | Fix |
|------|-----|-----|
| 2026-03-27 | `.env` used `NOTION_API_TOKEN` (wrong name) | Renamed to `NOTION_TOKEN` |
| 2026-03-27 | Used data_source ID for `post-page` (404) | Must use database ID for creating entries |

---

## Reference Files

For full documentation, see:
- `~/agy-playgrounds/notion/docs/ai_context.md` — workspace context (paste into any AI)
- `~/agy-playgrounds/notion/docs/00_mem.md` — project memory with full MCP architecture details
