# Branch and Requirements Conventions

## Worktree location

Create new worktrees as sibling directories of the main repository checkout,
in the same parent directory.

## Branch and worktree workflow

Create or check out branches through `scripts/worktree.py` so each branch has a
worktree whose directory name exactly matches the branch name. For a new local
branch, create the branch and its worktree together. For a branch from `origin`,
fetch it when needed, then create a local tracking branch and its worktree if no
worktree is already registered for that branch. If the branch already has a
worktree, reuse and report its path instead of creating a duplicate. Do not
check out a task branch in the main repository worktree.

After creating or checking out a task branch, rename the current conversation
to the exact branch name using the active harness's conversation title tool.
Under the Codex harness, use the `rename-conversation` skill and its
`mcp__codex_tui__set_thread_title` tool. That tool is Codex-specific; under
other harnesses use the title tool or interface that best suits that harness.

## Branch requirements after creation

After creating a task branch, rename the conversation as described above, then
ask the user whether they want to start working on the requirements. If they
say yes, use the `document-specs-from-scratch` skill to create the complete
pre-implementation specification package.

## Branch names

Choose a branch name using the date, the next available sequence number for
that date, a category, and a concise lowercase description. Separate the
category from the description with a hyphen, and separate words within the
description with underscores. Do not use forward slashes:

`YYYYMMDD-XXX-<type>-<work_description>`

Examples:

- `20260917-001-feature-add_career_items`
- `20260917-002-fix-backend_outbound_network`
- `20260917-003-chore-update_dependencies`

## Requirements folder names

Every feature branch must have a corresponding folder under `requirements`.
The folder basename must match the complete branch name exactly, nested under
the current four-digit year and two-digit month:

`requirements/YYYY/MM/YYYYMMDD-XXX-Branch_Name/`

Create `requirements/YYYY/` and `requirements/YYYY/MM/` when either directory
does not exist. The month must be zero-padded (`01` through `12`).

Use the next available three-digit number for `XXX` on that date. The folder
basename and branch name must use the same date, sequence number, category,
description, hyphen, and underscore characters.

For example, branch `20260917-001-feature-update_agents_claude_copilot` requires
a matching folder such as:

`requirements/2026/09/20260917-001-feature-update_agents_claude_copilot/`

When a requirements folder already exists for the work, use that existing
folder and do not create a duplicate. When no folder exists, create it under
the current year and month using the exact branch name as its basename. Never
create a branch whose name differs from the matching requirements folder
basename.

## Documentation reminder before merging

When you plan to merge completed work into `dev`, `uat`, or `prod`, consider
whether the related documentation should be included so it is not overlooked.
This is a reminder for the user, not a requirement to create documentation.
Do not stop work or create a retrospective requirements package unless the user
asks for it.
