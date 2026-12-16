# How to Create an OKF

This guide explains how to create an OKF bundle from scratch. It is written so that a reader can follow it without any outside context.

## What OKF is

OKF stands for Open Knowledge Format. It is a simple way to organize knowledge as a folder of Markdown files.

The idea is:

- each file describes one concept
- the file has a small metadata block at the top called frontmatter
- the rest of the file is normal Markdown content
- files can link to each other to show relationships

You do not need a special system or app to use it. A folder full of Markdown files is enough.

A basic OKF bundle is just a directory tree like this:

```text
my_bundle/
├── index.md
├── tables/
│   ├── index.md
│   ├── orders.md
│   └── customers.md
└── playbooks/
    └── incident_response.md
```

In OKF, the important unit is a concept. A concept is one Markdown document that describes something such as:

- a table
- a metric
- a dashboard
- a dataset
- a process or playbook
- a system component

## The two main pieces of an OKF file

Every OKF document has two parts:

1. Frontmatter: metadata at the top of the file
2. Body: the human-readable content below the metadata

The frontmatter must be written in YAML and placed between two lines that contain only `---`.

```yaml
---
type: BigQuery Table
title: Orders
description: One row per completed customer order.
resource: sales.orders
creation_timestamp: 2026-08-01T10:30:00Z
last_update_timestamp: 2026-09-17T09:00:00Z
last_data_refreshed_timestamp: 2026-09-17T08:45:00Z
created_by: Codex; GPT-5
last_modified_by: "Codex; GPT-5 (GitHub username = @example-user)"
tags: [sales, orders]
---
```

That block tells consumers what this thing is and gives basic information about it.

## Required metadata fields

In this implementation, every OKF concept must include the following required frontmatter fields:

```yaml
type: <some value>
title: <human-readable title>
description: <short summary>
resource: <canonical identifier or empty>
creation_timestamp: <ISO 8601 datetime>
last_update_timestamp: <ISO 8601 datetime>
last_data_refreshed_timestamp: <ISO 8601 datetime>
created_by: <verified agent/product and model identity, or creator's GitHub email>
last_modified_by: <verified agent/product and model identity, plus GitHub username>
```

These fields are required because they support traceability, readability, and trust.

- `type`: tells a reader or agent what kind of concept this is. Examples:
  - `BigQuery Table`
  - `Metric`
  - `API Endpoint`
  - `Playbook`
  - `Reference`
- `title`: the human-readable name of the concept.
- `description`: a concise summary of what the concept is and why it matters.
- `resource`: the canonical identifier for the underlying real-world asset. This should be a unique, stable identifier when one exists. For example, a SQL table should usually use a value such as `database.table_name` or the relevant source-specific identifier. If there is no unique identifier, this field may be left empty, but it should be intentionally blank rather than omitted.
- `creation_timestamp`: the date and time the file was first created.
- `last_update_timestamp`: the date and time the file was last edited or changed, regardless of what changed.
- `last_data_refreshed_timestamp`: the date and time the underlying numbers or data were last double-checked and refreshed. This is especially important for SQL tables and summary tables that aggregate or calculate metrics.
- `created_by`: the verified identity available to the agent that created the document. When an LLM or coding agent created it, include the agent or product name and the model name when both are available, for example `Codex; GPT-5`. Otherwise, use the creator's GitHub email address when available.
- `last_modified_by`: identifies who or what last wrote or edited the document. The agent must use only identity information it can verify from its runtime context; it must not guess, infer, or substitute a model name that it cannot verify. When an LLM or coding agent made the edit, include the agent or product name and the model name when both are available. Before editing an OKF, check GitHub CLI authentication with `gh auth status`; when authenticated, retrieve the login with `gh api user --jq .login`. If the CLI cannot verify an authenticated login, use the connected GitHub MCP to retrieve the authenticated user's login. If neither the CLI nor GitHub MCP can verify the login, stop before editing the OKF and ask the user what GitHub username should be recorded. Never write a placeholder or unavailable value for the GitHub username. Append the verified login in the explicit form ` (GitHub username = @<login>)`; for example: `Codex; GPT-5 (GitHub username = @example-user)`. Do not infer a username from Git configuration, repository URLs, or other context. Do not retrieve or store the account email for this field. For a person editing without an LLM, follow the same CLI-then-GitHub-MCP lookup order and ask the user if neither can verify the login.

If a document has valid YAML frontmatter, a non-empty `type`, the required title and description, and all three timestamp fields, it is considered valid OKF under this implementation.

## Update frontmatter when editing an existing OKF

Whenever you edit an existing OKF file, update `last_update_timestamp` to the
current date and time and update `last_modified_by` with the verified identity
of the person or agent making that edit and their verified GitHub username.
This applies to edits anywhere in the file, including the body, frontmatter,
links, and corrections; do not leave
these fields at their previous values just because the concept's meaning did
not change. Use an ISO 8601 timestamp with an explicit timezone. For an agent,
include its product name and model name when both are available. First check
GitHub CLI authentication with `gh auth status`; if authenticated, get the
account login with `gh api user --jq .login`. If the CLI cannot verify the
login, use GitHub MCP to retrieve the authenticated user's login. If neither
source can verify it, stop before editing and ask the user what username to
record. Never use an unavailable-value placeholder. Append a verified login as
`(GitHub username = @<login>)`. Do not use Git configuration or repository URLs
as proof of the logged-in account, and do not retrieve or store its email for
this field.

Update `last_data_refreshed_timestamp` only when the underlying data or factual
claims have actually been checked and refreshed. A text or metadata edit alone
does not mean the data was refreshed. Preserve `creation_timestamp` and
`created_by` when editing an existing concept.

`resource` is mandatory as a field, but it may be empty when there is no unique identifier for the underlying concept.

## Recommended frontmatter fields

These are helpful additions but not required:

- `tags`: labels for grouping ideas

Example:

```yaml
---
type: Metric
title: Revenue per Customer
description: Total revenue divided by active customers in the last 90 days.
resource: https://example.com/reports/ltv
creation_timestamp: 2026-09-01T08:15:00Z
last_update_timestamp: 2026-09-17T09:00:00Z
last_data_refreshed_timestamp: 2026-09-17T08:45:00Z
created_by: Codex; GPT-5
last_modified_by: "Codex; GPT-5 (GitHub username = @example-user)"
tags: [finance, growth, kpi]
---
```

## The mandatory body of the file

The body is the normal Markdown content after the frontmatter block.

Every OKF body must contain these four sections, using the exact headings below:

- `# Definition`
- `# Disambiguation`
- `# Related OKFs`
- `# How to reproduce these claims`

Other sections are allowed and encouraged when they provide useful additional explanation. An LLM may add sections such as `# Schema`, `# Examples`, `# Notes`, or `# Citations` whenever they help explain the concept. These additional sections do not replace the four mandatory sections, which must always be present. Use headings, lists, tables, and code blocks to make the document easy to read.

### Definition

Explain clearly what the OKF documents, including its scope and the meaning of the claims it makes.

### Disambiguation

Use this section for other OKFs that are similar and likely to be confused with this one. Link to those OKFs and explain how this one differs, including when a reader should use the similar OKF instead. If there is nothing to disambiguate, keep the section and write:

```markdown
There is nothing to disambiguate.
```

### Related OKFs

Link to all OKFs related to this one that are not already mentioned in `# Disambiguation`. Include a short explanation of each relationship. If no known related OKFs have been added, keep the section and write:

```markdown
No related OKFs have been added so far.
```

### How to reproduce these claims

Explain how a reader can corroborate the information in the OKF. Point to specific repository files or folders when they support a claim; evidence may also come from a database table or query, a report, or another authoritative source. If evidence is not readily available, or the author failed to add it, keep the section and state that plainly. When an LLM supplied the information, explain that the information was provided to the LLM by a programmer if that is the only available provenance.

For example:

```markdown
# Schema

| Column | Type | Description |
|--------|------|-------------|
| order_id | STRING | Unique order identifier |
| customer_id | STRING | Customer that placed the order |
| total_usd | NUMERIC | Total order value |

# Notes

This table is used to calculate revenue reporting.
```

The body may contain additional material, but these four sections are mandatory even when one of them has no content to report.

## How to organize a bundle

An OKF bundle is just a folder structure. The structure should reflect how your knowledge is grouped.

A common layout looks like this:

```text
knowledge/
├── index.md
├── tables/
│   ├── index.md
│   ├── orders.md
│   └── customers.md
├── metrics/
│   ├── index.md
│   └── revenue_per_customer.md
├── playbooks/
│   ├── index.md
│   └── incident_response.md
└── log.md
```

You can organize it however makes sense for you. The important thing is that it is easy to navigate.

## Reserved filenames

Some file names have special meaning in OKF:

- `index.md`: a directory listing for the contents of that folder
- `log.md`: an optional update log

These names are reserved and should not be used for normal concept documents.

## Create an index file

An `index.md` file is mandatory for every directory that contains OKF concepts. It acts like a table of contents for that directory and should be kept up to date.

Whenever you create a new OKF document, update the correct `index.md` file to include the new concept and its description.

Whenever you change an existing OKF document, review the related `index.md` entry and update its description when the change meaningfully affects what the reader should understand about that concept.

Example:

```markdown
# Sales Tables

* [Orders](orders.md) - One row per completed customer order
* [Customers](customers.md) - Customer master data
```

This helps a person browse the folder without opening every file, and it keeps the directory summary aligned with the live OKF bundle.

## Create a log file if you want a change history

A `log.md` file is optional. It records updates to the bundle or section.

Example:

```markdown
# Update Log

## 2026-09-17
* **Create**: Added the initial OKF structure for the sales domain.
* **Update**: Added the orders and customers concept files.
```

This is not a replacement for Git history. It is a simple human-friendly summary of high-level changes.

## Linking concepts together

OKF supports markdown links between concepts. These links show relationships.

Use bundle-relative absolute links when possible:

```markdown
See the [customers table](/tables/customers.md) for the customer master data.
```

This is useful because the link stays stable even if the file moves within the bundle.

A concept can reference another concept without it being a formal relationship type. The surrounding text explains the relationship.

Example:

```markdown
Join the [orders](/tables/orders.md) table to the [customers](/tables/customers.md) table using `customer_id`.
```

### Required behavior for related concepts

If an OKF document refers to another concept that is already documented in the OKF, then a valid markdown link must be present.

When a link points to another OKF concept, the document must also include a short description of what information that related OKF contains. This helps a reader understand why the linked concept matters before they open it.

Example:

```markdown
## Related Concepts

- [Customers](/tables/customers.md) — customer master data used to join account-level information to order records.
- [Revenue Metrics](/metrics/revenue_per_customer.md) — summary metric showing revenue per active customer over the last 90 days.
```

This is not optional. If the file references a related documented concept, then the reader should be able to follow the link and immediately understand the purpose of the linked concept.

## Related sources and citations

If a concept makes a claim that comes from an external source, add a `# Citations` section at the end of the document.

If the concept is about related OKF concepts, add a `# Related Sources` section or a `## Related Concepts` section to describe the linked documents.

Example:

```markdown
# Related Sources

- [Customers](/tables/customers.md) — customer master data used to join account-level information to order records.
- [Orders](/tables/orders.md) — transactional order data used for revenue and fulfillment analysis.

# Citations

[1] [Data warehouse documentation](https://example.com/docs)
[2] [Internal data quality policy](https://example.com/policy)
```

The purpose of this section is to make the relationship between concepts easy to understand and easy to validate.

This matters because it shows where the information came from and makes the knowledge easier to trust and validate.

## The simplest valid OKF document

If you want the absolute minimum, a valid OKF concept can be as small as this:

```yaml
---
type: Playbook
title: Incident Response
description: Steps to handle an incident alert for the production pipeline.
resource: ""
creation_timestamp: 2026-09-10T08:00:00Z
last_update_timestamp: 2026-09-10T08:00:00Z
last_data_refreshed_timestamp: 2026-09-10T08:00:00Z
created_by: Codex; GPT-5
last_modified_by: "Codex; GPT-5 (GitHub username = @example-user)"
---

# Definition

Incident response is the process for handling a production pipeline alert.

# Disambiguation

There is nothing to disambiguate.

# Related OKFs

No related OKFs have been added so far.

# How to reproduce these claims

The steps below were provided to an LLM by a programmer; no additional corroborating source has been added.

1. Confirm the alert.
2. Check the source system.
3. Escalate if needed.
```

This is valid because it has a YAML frontmatter block, a non-empty `type` field, and the required `title`, `description`, and `resource` metadata.

## Step-by-step: how to create an OKF bundle

Follow these steps:

### Step 1: Pick the scope

Choose a small, useful area to document first.

Good starting points:

- a set of key tables
- a few important metrics
- a department’s processes
- a system or domain model

Do not try to document everything at once. Start small and grow over time.

### Step 2: Create the folder structure

Create a root folder for the bundle and add the categories you need.

Example:

```bash
mkdir -p knowledge/tables knowledge/metrics knowledge/playbooks
```

### Step 3: Create the top-level index

Add `knowledge/index.md` to explain what the bundle contains and make it mandatory for the root directory.

Example:

```markdown
# Knowledge Base

This bundle contains documentation for the sales and operations domains.
```

Then, whenever a concept is added or updated, make the matching directory `index.md` reflect that change when the description is relevant.

### Step 4: Create a concept file

Create a Markdown file for each concept.

Example file: `knowledge/tables/orders.md`

```yaml
---
type: BigQuery Table
title: Orders
description: One row per completed customer order.
resource: sales.orders
creation_timestamp: 2026-09-01T08:00:00Z
last_update_timestamp: 2026-09-17T09:00:00Z
last_data_refreshed_timestamp: 2026-09-17T08:45:00Z
created_by: Codex; GPT-5
last_modified_by: "Codex; GPT-5 (GitHub username = @example-user)"
tags: [sales, orders]
---

# Definition

Orders are completed customer purchases, represented by one row per order.

# Disambiguation

There is nothing to disambiguate.

# Related OKFs

No related OKFs have been added so far.

# How to reproduce these claims

Inspect the source table definition and the query that produces the completed-order dataset.

# Schema

| Column | Type | Description |
|--------|------|-------------|
| order_id | STRING | Unique order identifier |
| customer_id | STRING | Customer associated with the order |
| total_usd | NUMERIC | Total order value |
| placed_at | TIMESTAMP | Timestamp of order placement |

# Notes

This table is used in revenue reports and customer analytics.
```

### Step 5: Add more concept files where needed

Create one file per concept. Each file should be focused and easy to understand.

Examples:

- customer master table
- revenue metric
- on-call playbook
- API endpoint documentation

### Step 6: Add links between relevant documents

Cross-link concepts so that readers can navigate between them.

Example:

```markdown
The [customers table](/tables/customers.md) joins to this table by `customer_id`.
```

This helps create a connected knowledge network rather than isolated documents.

### Step 7: Add directory indexes

Create `index.md` files in each major section.

Example: `knowledge/tables/index.md`

```markdown
# Tables

* [Orders](orders.md) - One row per completed customer order
* [Customers](customers.md) - Customer master data
```

### Step 8: Add optional log entries

If you want a simple change trail, add `log.md`.

This helps readers understand what changed recently without needing commit history.

### Step 9: Keep the bundling model simple

The beauty of OKF is that it is intentionally permissive. It does not demand perfect uniformity. The spec only requires a couple of basic rules.

Most teams begin with a few concept files and grow the bundle gradually.

## Minimal example bundle

Here is a very small end-to-end example:

```text
knowledge/
├── index.md
├── tables/
│   ├── index.md
│   ├── orders.md
│   └── customers.md
└── log.md
```

`orders.md`

```yaml
---
type: BigQuery Table
title: Orders
description: One row per completed customer order.
resource: sales.orders
creation_timestamp: 2026-09-01T08:00:00Z
last_update_timestamp: 2026-09-17T09:00:00Z
last_data_refreshed_timestamp: 2026-09-17T08:45:00Z
created_by: Codex; GPT-5
last_modified_by: "Codex; GPT-5 (GitHub username = @example-user)"
tags: [sales, orders]
---

# Definition

Orders are completed customer purchases, represented by one row per order.

# Disambiguation

There is nothing to disambiguate.

# Related OKFs

No related OKFs have been added so far.

# How to reproduce these claims

Inspect the source table definition for `sales.orders`.

# Schema

| Column | Type | Description |
|--------|------|-------------|
| order_id | STRING | Unique order identifier |
| customer_id | STRING | Customer linked to the order |
| total_usd | NUMERIC | Amount of the order |

See the [customers table](/tables/customers.md).
```

`customers.md`

```yaml
---
type: BigQuery Table
title: Customers
description: Customer master data.
resource: sales.customers
creation_timestamp: 2026-09-01T08:00:00Z
last_update_timestamp: 2026-09-17T09:00:00Z
last_data_refreshed_timestamp: 2026-09-17T08:45:00Z
created_by: Codex; GPT-5
last_modified_by: "Codex; GPT-5 (GitHub username = @example-user)"
tags: [sales, customers]
---

# Definition

Customers are the people or organizations represented in the customer master data.

# Disambiguation

There is nothing to disambiguate.

# Related OKFs

No related OKFs have been added so far.

# How to reproduce these claims

Inspect the source table definition for `sales.customers`.

# Schema

| Column | Type | Description |
|--------|------|-------------|
| customer_id | STRING | Unique customer identifier |
| email | STRING | Customer email address |
```

This is enough to create a usable OKF bundle.

## A validation checklist

Before you consider a bundle ready, check the following:

- every concept file is a Markdown file
- each concept file begins with YAML frontmatter
- the frontmatter contains a non-empty `type`
- the frontmatter contains `title`, `description`, and `resource`
- `resource` is present as a field, even if it is intentionally empty when no canonical identifier exists
- the frontmatter includes `creation_timestamp`, `last_update_timestamp`, and `last_data_refreshed_timestamp`
- the frontmatter includes `created_by` and `last_modified_by`
- the timestamps are ISO 8601 datetimes
- the body contains `# Definition`, `# Disambiguation`, `# Related OKFs`, and `# How to reproduce these claims`
- empty `# Disambiguation` sections say `There is nothing to disambiguate.`
- empty `# Related OKFs` sections say `No related OKFs have been added so far.`
- the `# How to reproduce these claims` section explains the available evidence or its absence
- when a concept references another documented OKF concept, a valid Markdown link is present
- when a concept links to another documented OKF concept, a short description of that related concept is included
- a `# Related Sources` or `## Related Concepts` section is present when relevant
- the concept is easy to read
- links between files work as intended
- every directory containing OKF concepts has an up-to-date `index.md`
- new OKF concepts are added to the relevant `index.md` when they are created
- existing `index.md` descriptions are updated when a meaningful change affects the description
- optional `log.md` keeps a simple history
- citations are included when external sources are used

## A simple validation script

This shell script checks that every non-reserved Markdown file has the required metadata fields and mandatory body sections:

```bash
#!/bin/bash
set -euo pipefail

find knowledge/ -name "*.md" ! -name "index.md" ! -name "log.md" | while read -r f; do
  for field in type title description resource creation_timestamp last_update_timestamp last_data_refreshed_timestamp created_by last_modified_by; do
    if ! head -50 "$f" | grep -q "^${field}:"; then
      echo "FAIL: $f is missing the ${field} field in frontmatter"
      exit 1
    fi
  done
  for section in Definition Disambiguation "Related OKFs" "How to reproduce these claims"; do
    if ! grep -q "^# ${section}$" "$f"; then
      echo "FAIL: $f is missing the # ${section} body section"
      exit 1
    fi
  done
done

echo "All concept files contain the required OKF metadata fields and body sections."
```

This is intentionally simple. OKF is designed to be easy to adopt and easy to validate.

## Final advice

Do not overengineer the first version.

A small, useful OKF bundle is better than a large, incomplete one.

Start with:

- a few key concepts
- simple frontmatter
- clear headings
- a few links
- an index file

Then grow from there.

The core idea is simple: create a folder, write Markdown files, add YAML frontmatter, and describe the real-world concepts that matter to your team.

That is OKF.
