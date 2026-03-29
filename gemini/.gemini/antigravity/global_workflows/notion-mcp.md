---
description: Initialize and interact with Notion workspace via @notionhq/notion-mcp-server MCP — use when the user asks about Notion, wants to add/query/manage items, or references their workspace
---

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
Everything lives in a **single database** — no nested child pages:
```
📄 OpenClaw (root page, top-level)         → parent: workspace
└── 🗄️ OpenClaw DB (database + data source) → all items as entries
```

### Critical IDs
| Resource | ID | Use With |
|----------|----|----------|
| OpenClaw (root page) | `<AI_BRAIN_PAGE_ID>` | `retrieve-a-page` |
| OpenClaw DB (database) | `<OPENCLAW_DB_ID>` | `post-page` (creating entries) |
| OpenClaw DB (data source) | `<OPENCLAW_DATA_SOURCE_ID>` | `query-data-source` (querying entries) |

> ⚠️ **database vs data_source**: API version 2025-09-03+ separates these. Use the **database ID** for creating entries. Use the **data_source ID** for querying. Mixing them up = 404 errors.

### Database Schema
| Property | Type | Options |
|----------|------|---------|
| Name | title | — |
| Category | select | Ideas, Research, Tasks, Marketing, Personal |
| Type | select | Bookmark, Note, Todo, Reference |
| Status | select | New, In Progress, Done, Archived |
| Date Added | date | — |
| URL | url | — |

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
7. **NEVER create child pages** under OpenClaw
8. **NEVER create new databases**
9. **NEVER use `list_resources` or `read_resource`** — Notion MCP exposes tools, not resources. Those calls return empty.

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
