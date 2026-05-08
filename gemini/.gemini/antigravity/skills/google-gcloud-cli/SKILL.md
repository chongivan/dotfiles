---
name: google-gcloud-cli
description: Expert guidance for managing Google Cloud projects, billing, IAM, APIs, compute, and services via the gcloud CLI. Auto-activates when working on Google Cloud infrastructure, authentication, deployment, billing checks, or project management tasks.
---

# gcloud CLI — Google Cloud

> Manage Google Cloud infrastructure directly via `gcloud` commands.

## ⚡ Self-Update (recursive, runs at activation)

<!-- Last verified: 2026-03-23 -->

Ask the user:
> **Run self-update?** I can search the web for the latest gcloud CLI changes, new commands, and deprecations before proceeding. **(y/n)**

If **no**, skip to main instructions. If **yes**:

1. Search: `"gcloud CLI new commands changes [CURRENT_YEAR]"` (limit to 3 searches)
2. Search: `"gcloud CLI deprecations breaking changes [CURRENT_YEAR]"`
3. Search: `"self-improving AI workflow self-update best practices [CURRENT_YEAR]"` ← meta-search
4. Compare with instructions below and note any updates
   - If a better self-update pattern is found → update **this self-update section itself**
   - **Scope guardrail**: Update content sections and this self-update section. **Never modify the skill's core structure or flow.**
5. Report: `🔄 Self-Update: [X methods checked, Y updated] | Meta: [self-update pattern checked] | Last verified: [DATE]`
6. If nothing found, report `🔄 Self-Update: checked, no changes found` and proceed.

## When to Use

- Managing Google Cloud projects (list, create, delete, describe)
- Checking or linking billing accounts
- Managing IAM roles, policies, and service accounts
- Enabling/disabling Google Cloud APIs
- Authenticating (user login, service account activation)
- Switching between multiple Google accounts or configurations
- Auditing all projects and billing across accounts
- Deploying to Compute Engine, Cloud Run, App Engine, GKE, Cloud Functions
- Managing Cloud Storage, Cloud SQL, Pub/Sub, etc.

## Prerequisites

- Google Cloud SDK installed (includes `gcloud`, `gsutil`, `bq`)
- Authenticated via `gcloud auth login` (opens browser OAuth)
- Verify with: `gcloud auth list`
- Current version: `gcloud version` (requires Python 3.10+)
- Update: `gcloud components update`

## ⚠️ Account & Project Audit Checklist (MANDATORY)

**When the user asks to "check", "list", "audit", or "see what's on" their Google Cloud account, run ALL of these commands.**

```bash
# 1. AUTH — which accounts are active?
gcloud auth list

# 2. PROJECTS — list all projects for current account
gcloud projects list --format="table(projectId,name,createTime,lifecycleState)"

# 3. BILLING ACCOUNTS — list billing accounts
gcloud billing accounts list

# 4. BILLING PER PROJECT — check each project's billing
gcloud billing projects describe PROJECT_ID

# 5. ENABLED APIS — for a specific project
gcloud services list --enabled --project=PROJECT_ID

# 6. IAM POLICY — for a specific project
gcloud projects get-iam-policy PROJECT_ID --format=json
```

> **Multi-account audit**: If the user has multiple Google accounts, switch between them with `gcloud config set account EMAIL` and repeat the above for each account.

**Present results as a summary table:**

| # | Project Name | Project ID | Created | Billing | APIs Enabled |
|---|---|---|---|---|---|
| 1 | My Project | `project-id-123` | 2024-01-01 | ✅ | 12 |
| 2 | Old Project | `old-project-456` | 2015-06-15 | ❌ | 3 |

## Command Reference

### Auth & Configuration

| Command | Purpose |
|---------|---------|
| `gcloud auth login` | Authenticate user account (browser OAuth) |
| `gcloud auth login --no-browser` | Auth on headless machines (copy-paste flow) |
| `gcloud auth application-default login` | Set up ADC for client libraries |
| `gcloud auth activate-service-account --key-file=KEY.json` | Activate service account |
| `gcloud auth list` | List all credentialed accounts |
| `gcloud auth revoke` | Revoke credentials |
| `gcloud config set project PROJECT_ID` | Set default project |
| `gcloud config set compute/region REGION` | Set default compute region |
| `gcloud config set compute/zone ZONE` | Set default compute zone |
| `gcloud config set account EMAIL` | Switch active account |
| `gcloud config configurations create NAME` | Create named config profile |
| `gcloud config configurations activate NAME` | Switch to config profile |
| `gcloud config configurations list` | List all config profiles |
| `gcloud config get-value project` | Check current default project |
| `gcloud info` | Show full environment details |

### Projects

| Command | Purpose |
|---------|---------|
| `gcloud projects list` | List all accessible projects |
| `gcloud projects describe PROJECT_ID` | Get project details |
| `gcloud projects create PROJECT_ID --name="NAME"` | Create new project |
| `gcloud projects delete PROJECT_ID` | Delete project (prompts) |

### Billing

| Command | Purpose |
|---------|---------|
| `gcloud billing accounts list` | List billing accounts |
| `gcloud billing projects describe PROJECT_ID` | Check project billing status |
| `gcloud billing projects link PROJECT_ID --billing-account=ACCOUNT_ID` | Link billing to project |
| `gcloud billing projects unlink PROJECT_ID` | Unlink billing from project |

### IAM & Service Accounts

| Command | Purpose |
|---------|---------|
| `gcloud iam service-accounts create SA_NAME --project=PROJECT_ID` | Create service account |
| `gcloud iam service-accounts list --project=PROJECT_ID` | List service accounts |
| `gcloud iam service-accounts keys create KEY.json --iam-account=SA_EMAIL` | Generate SA key |
| `gcloud iam service-accounts keys list --iam-account=SA_EMAIL` | List SA keys |
| `gcloud projects add-iam-policy-binding PROJECT_ID --member=TYPE:EMAIL --role=ROLE` | Grant role |
| `gcloud projects remove-iam-policy-binding PROJECT_ID --member=TYPE:EMAIL --role=ROLE` | Revoke role |
| `gcloud iam roles create ROLE --project=PROJECT_ID --permissions=P1,P2` | Create custom role |
| `gcloud iam roles describe ROLE` | Inspect role permissions |
| `gcloud iam list-grantable-roles //cloudresourcemanager.googleapis.com/projects/PROJECT_ID` | List grantable roles |

### APIs & Services

| Command | Purpose |
|---------|---------|
| `gcloud services list --enabled` | List enabled APIs |
| `gcloud services list --available` | List all available APIs |
| `gcloud services enable SERVICE_NAME` | Enable an API |
| `gcloud services disable SERVICE_NAME` | Disable an API |

### Compute Engine

| Command | Purpose |
|---------|---------|
| `gcloud compute instances list` | List VMs |
| `gcloud compute instances create NAME --zone=ZONE --machine-type=TYPE` | Create VM |
| `gcloud compute instances delete NAME --zone=ZONE` | Delete VM |
| `gcloud compute ssh NAME --zone=ZONE` | SSH into VM |

### Cloud Run

| Command | Purpose |
|---------|---------|
| `gcloud run deploy SERVICE --source=. --region=REGION` | Deploy from source |
| `gcloud run services list` | List services |
| `gcloud run services describe SERVICE --region=REGION` | Describe service |

### Cloud Storage

| Command | Purpose |
|---------|---------|
| `gcloud storage buckets create gs://BUCKET --location=REGION` | Create bucket |
| `gcloud storage buckets list` | List buckets |
| `gcloud storage cp FILE gs://BUCKET/` | Upload file |

### App Engine

| Command | Purpose |
|---------|---------|
| `gcloud app deploy` | Deploy application |
| `gcloud app browse` | Open app in browser |
| `gcloud app logs read` | Read app logs |

## Scripting & Automation Flags

These flags are essential when using gcloud in scripts or AI agent automation:

| Flag | Purpose |
|------|---------|
| `--quiet` / `-q` | Disable all interactive prompts |
| `--format=json` | Machine-readable JSON output |
| `--format=csv` | CSV output for data processing |
| `--format="value(FIELD)"` | Extract specific field values |
| `--filter="name~PATTERN"` | Filter results by property |
| `--project=PROJECT_ID` | Override default project |
| `--verbosity=debug` | Detailed debug output |

**Example — scripted project audit:**
```bash
gcloud projects list --format=json --quiet | jq '.[] | {projectId, name, createTime}'
```

## Best Practices (2026)

1. **Use named configurations** for multi-account/multi-project setups — never rely on a single global default
2. **Always use `--format` and `--filter`** in scripts — raw output format is unstable across versions
3. **Depend on exit codes, not stderr** — error message wording changes between releases
4. **Use `--quiet`** in all automated/scripted commands to prevent interactive prompts
5. **Prefer keyless auth** — attached service accounts on GCP, Workload Identity Federation externally
6. **Keep gcloud updated** — `gcloud components update` regularly; Python 3.10+ required
7. **Distinguish `auth login` vs `application-default login`** — CLI auth ≠ application ADC
8. **Set defaults immediately** after init: project, region, zone

## Common Pitfalls

- **Mixing `auth login` and `application-default login`**: They serve different purposes — CLI commands vs. client libraries
- **Forgetting `--quiet` in scripts**: Commands may hang waiting for user confirmation
- **Not setting default project**: Leads to repeated prompts or wrong-project operations
- **Scripting against raw output**: Use `--format=json` — default text output changes between versions
- **Outdated gcloud**: Old versions miss new commands and may error on current APIs
- **Service account key sprawl**: Prefer attached SAs or Workload Identity; rotate keys if you must use them
- **Alpha/Beta commands**: May break without notice — don't use in production scripts without pinning

## Rules

1. Always verify auth with `gcloud auth list` before operations if account is uncertain
2. **When auditing accounts, ALWAYS run the full audit checklist — never skip billing check**
3. Never run destructive commands (`projects delete`, `iam remove`) without user confirmation
4. Always confirm before enabling billing on a project (may incur charges)
5. Use `--format=json` for all programmatic output parsing — never parse raw text
6. Switch accounts explicitly with `gcloud config set account` when working across multiple Google accounts
7. Present project/resource listings as summary tables with clear status indicators (✅/❌)
