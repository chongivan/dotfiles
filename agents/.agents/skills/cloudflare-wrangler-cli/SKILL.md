---
name: cloudflare-wrangler-cli
description: Expert guidance for managing Cloudflare Workers, Pages, D1, KV, R2, and other services via the Wrangler CLI. Auto-activates when working on Cloudflare projects or when deployment, database, storage, or infrastructure tasks are detected.
---

# Wrangler CLI — Cloudflare

> Manage Cloudflare infrastructure directly via `wrangler` commands.

## When to Use

- Deploying Workers or Pages projects
- Managing D1 databases (create, migrate, query)
- Managing KV namespaces, R2 buckets, Queues
- Setting secrets or environment variables
- Tailing logs or debugging live Workers
- Checking auth status or account info
- **Auditing / listing what exists on the account**

## Prerequisites

- Use the credential appropriate to the operation: existing Wrangler OAuth or a scoped API token. Follow credential discovery below before requesting authentication.
- Verify with: `npx wrangler whoami`
- Config file: `wrangler.toml` or `wrangler.jsonc` in project root

## Credentials: check before declaring a blocker

`wrangler whoami` reports one credential, not all available access. Check project `AGENTS.md` for existing tokens before requesting login, creating/rotating tokens, or clearing OAuth.

**Per-site DNS tokens:** some sites have an existing scoped token (DNS Write for that one zone). Which sites, the token file paths and the zone IDs are under Cloudflare in `~/.agents/PRIVATE.md`. Use it with Cloudflare's DNS API; Wrangler OAuth stays separate. Verified 2026-09-25.

Load the secret privately; never print, commit, or embed it in command arguments. Validate with a scoped DNS read before authorized changes. Distinguish missing/invalid credentials from sandbox/network failures.

## ⚠️ Account Audit Checklist (MANDATORY)

**When the user asks to "check", "list", "audit", or "see what's on" their Cloudflare account, run ALL of these commands — no project directory needed.**

First, get account ID and auth token:

```bash
npx wrangler whoami                  # get ACCOUNT_ID from output
CF_TOKEN=$(npx wrangler auth token)  # extract current auth token (works since wrangler v3.99+)
```

Then run every one of these:

```bash
# 1. WORKERS (no native list command — use CF API)
curl -s -H "Authorization: Bearer $CF_TOKEN" \
  "https://api.cloudflare.com/client/v4/accounts/<ACCOUNT_ID>/workers/scripts" \
  | jq '.result[] | {id, created_on, modified_on}'

# 2. PAGES PROJECTS
npx wrangler pages project list

# 3. D1 DATABASES
npx wrangler d1 list

# 4. KV NAMESPACES
npx wrangler kv namespace list

# 5. R2 BUCKETS
npx wrangler r2 bucket list

# 6. QUEUES
npx wrangler queues list

# 7. WORKFLOWS
npx wrangler workflows list
```

> **Why curl for Workers?** Wrangler has NO `workers list` command. `deployments list` only works inside a project directory. The CF API endpoint is the only way to list ALL Workers account-wide.

**Present results as a summary table:**

| Resource | Count | Names |
|----------|-------|-------|
| Workers | N | name1, name2 |
| Pages | N | ... |
| D1 | N | ... |
| KV | N | ... |
| R2 | N | ... |
| Queues | N | ... |

## Command Reference

### Auth & Info

| Command | Purpose |
|---------|---------|
| `npx wrangler whoami` | Show logged-in account + permissions |
| `npx wrangler login` | Authenticate via browser OAuth |
| `npx wrangler logout` | Clear stored credentials |

### Workers

| Command | Purpose |
|---------|---------|
| `npx wrangler deploy` | Deploy Worker to production |
| `npx wrangler deployments list` | List deployment history for current Worker |
| `npx wrangler rollback` | Roll back to previous deployment |
| `npx wrangler tail` | Stream live logs from deployed Worker |
| `npx wrangler dev` | Start local dev server (Miniflare) |
| `npx wrangler dev --remote` | Dev against real Cloudflare services |
| `npx wrangler types` | Generate TypeScript types from bindings config |

### Pages

#### Project Management

| Command | Purpose |
|---------|---------|
| `npx wrangler pages project list` | List Pages projects |
| `npx wrangler pages project create <NAME>` | Create new Pages project |
| `npx wrangler pages project delete <NAME>` | Delete a Pages project |

#### Deploy

| Command | Purpose |
|---------|---------|
| `npx wrangler pages deploy <DIR> --project-name <NAME>` | Deploy build output to Pages |
| `npx wrangler pages dev <DIR>` | Local Pages dev server |

**Deploy flags:**

| Flag | Purpose |
|------|---------|
| `--project-name <NAME>` | Target project (required without `wrangler.toml`) |
| `--branch <NAME>` | Git branch to associate (auto-detected in git repos) |
| `--commit-hash <SHA>` | Attach commit SHA for traceability |
| `--commit-message <MSG>` | Attach commit message to deployment |
| `--commit-dirty=true` | Allow deploy with uncommitted changes |

#### Quick Deploy Recipe (CLI)

For a project in a subdirectory (e.g., monorepo with `homepage/`):

```bash
# 1. Build the site
cd homepage && npm run build

# 2. Deploy (creates project on first run)
npx -y wrangler pages deploy dist --project-name my-site
```

- First run: prompts to create project + set production branch
- Subsequent runs: uploads and deploys in ~5 seconds
- **Does NOT count toward the 500 builds/month quota** — only Git-integrated builds do

#### Pages Secrets

| Command | Purpose |
|---------|---------|
| `npx wrangler pages secret list --project-name <NAME>` | List secrets |
| `npx wrangler pages secret put <KEY> --project-name <NAME>` | Set secret |
| `npx wrangler pages secret delete <KEY> --project-name <NAME>` | Delete secret |

> **Custom domains:** No CLI command exists. Must be configured via Cloudflare Dashboard → Workers & Pages → your project → Custom domains.

### D1 (SQL Database)

| Command | Purpose |
|---------|---------|
| `npx wrangler d1 list` | List all D1 databases |
| `npx wrangler d1 create <NAME>` | Create new database |
| `npx wrangler d1 info <NAME>` | Show database details |
| `npx wrangler d1 execute <NAME> --command "<SQL>"` | Run SQL query |
| `npx wrangler d1 execute <NAME> --file <FILE>` | Run SQL from file |
| `npx wrangler d1 migrations create <DB> <NAME>` | Create migration |
| `npx wrangler d1 migrations apply <DB>` | Apply pending migrations |
| `npx wrangler d1 migrations apply <DB> --remote` | Apply to production |

### KV (Key-Value Store)

| Command | Purpose |
|---------|---------|
| `npx wrangler kv namespace list` | List namespaces |
| `npx wrangler kv namespace create <NAME>` | Create namespace |
| `npx wrangler kv key put <KEY> <VALUE> --namespace-id <ID>` | Write key |
| `npx wrangler kv key get <KEY> --namespace-id <ID>` | Read key |
| `npx wrangler kv key list --namespace-id <ID>` | List keys |

### R2 (Object Storage)

| Command | Purpose |
|---------|---------|
| `npx wrangler r2 bucket list` | List buckets |
| `npx wrangler r2 bucket create <NAME>` | Create bucket |
| `npx wrangler r2 object get <BUCKET>/<KEY>` | Download object |
| `npx wrangler r2 object put <BUCKET>/<KEY> --file <FILE>` | Upload object |

### Secrets

| Command | Purpose |
|---------|---------|
| `npx wrangler secret put <NAME>` | Set secret (prompts for value) |
| `npx wrangler secret list` | List secret names |
| `npx wrangler secret delete <NAME>` | Remove secret |

### Queues

| Command | Purpose |
|---------|---------|
| `npx wrangler queues list` | List queues |
| `npx wrangler queues create <NAME>` | Create queue |
| `npx wrangler queues delete <NAME>` | Delete queue |

## Best Practices (2026)

1. **Keep `compatibility_date` current** — set to today's date for new projects, update regularly
2. **Use bindings, not REST APIs** — bindings are in-process, no network hops or auth overhead
3. **Generate types with `wrangler types`** — catches config-code mismatches at compile time
4. **Never store secrets in code** — use `wrangler secret put` for encrypted env vars
5. **Stream large payloads** — use `TransformStream`/`pipeTo` to stay within 128 MB memory limit
6. **Avoid global mutable state** — isolates are reused across requests, module-level vars leak
7. **Always `await` or `waitUntil` promises** — floating promises cause silent bugs
8. **Use `wrangler tail` post-deploy** — stream live logs to verify behavior
9. **Separate staging/production** — use environment-specific configs in wrangler.jsonc

## Common Pitfalls

- **Forgetting Workers when listing resources**: Always run `deployments list` — Workers are the #1 resource
- **Authentication or permissions fail**: Run the credential discovery checks above. Preserve working OAuth/profile credentials; do not log out to solve a missing permission on a different credential.
- **Wrong account_id**: Verify it matches your dashboard → Workers & Pages → Account Details
- **`wrangler: not found` in CI**: Use `npx wrangler` or ensure it's in `devDependencies`
- **Local .env vs dashboard vars**: CLI reads `.dev.vars`, dashboard deployments use dashboard-configured vars
- **D1 local vs remote**: `--remote` flag needed to target production D1, without it you hit local SQLite

## Rules

1. Always use `npx wrangler` (not global install) to match project's pinned version
2. **When listing account resources, ALWAYS run the full audit checklist — never skip Workers**
3. Never run destructive D1 commands (`DROP`, `DELETE`) on `--remote` without user confirmation
4. Always confirm before `wrangler deploy` to production
5. Check `wrangler whoami` if Wrangler auth is uncertain, and complete credential discovery before declaring access unavailable or requesting new credentials.
6. Present resource listings as a summary table with Resource, Count, and Names columns
