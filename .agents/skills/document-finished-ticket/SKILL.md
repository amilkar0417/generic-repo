---
name: document-finished-ticket
description: "Create documentation for any repository change after implementation. Use only when the user explicitly invokes this skill to document completed work."
---

Use this skill only after the user explicitly invokes it to start documentation
for a completed repository change. It applies to any change type, including a
feature, bug, fix, maintenance task, or another repository change. Do not infer
that the user wants documentation from branch creation, code completion, merge,
or other development activity.

The goal of this skill is to create documentation files for implemented work
that did not go through the standard process of defining requirements, tests,
and design documentation.

Use these shared templates when creating the corresponding documents:

- Business discussion: `../../templates/change-documentation/00-Business_Discussions.md`
- Requirements: `../../templates/change-documentation/01-Requirements.md`
- Test execution record: `../../templates/change-documentation/06-Test_Execution_Record.md` (when an acceptance test run was performed)
- Post-implementation details: `../../templates/change-documentation/07-Post_Implementation_Details.md`

For every document created from a shared template that contains the
`{{documentation_timing}}` placeholder, replace it directly below the title
with this note:

`Post-implementation retrospective. Written after implementation; records what was delivered and how it compares with the intended change.`

Remove the template's guidance comments from the completed document. The test execution record template has no timing placeholder.

# Steps

Use the user's destination or reuse existing change documentation. Follow
local conventions for folders, filenames, templates and identifiers. Otherwise
use `docs/changes/<safe-change-id>/` with a unique ticket ID or short slug
and the default filenames below. Resolve bundled paths from this skill's
directory. If templates are missing, write equivalent sections directly.

Identify the target project and change from the request, records and history.
Verify the checkout matches before relying on it. Inspect the actual review
diff, revisions, patch or supplied files. Use the relevant hosting service
only if needed and available. Report gaps and ask for missing evidence when
it affects the conclusion.

Offer to clarify unresolved questions with the user. Document intended outcomes,
implementation, affected behavior and verified test results in the applicable
documents above. Label inferred intent and missing evidence. Preserve prior records.
