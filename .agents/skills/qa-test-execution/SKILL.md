---
name: qa-test-execution
description: Execute a requirements package's testing plan and keep its test execution record current while tests run. Use when starting or continuing planned QA or acceptance tests; not for writing the plan or implementing application behavior.
---

# QA Test Execution

Use this skill when executing or continuing the planned checks in a change's
requirements package. Start it before the first test command so results are
recorded as they happen.

Use existing scenario IDs or stable section references. Follow local reporting
conventions. The filename and skill-relative template below are defaults.
If unavailable, record the same details alongside the plan.

## Workflow

1. Read the requirements, testing plan, test implementation plan, relevant
   technical design, and linked test files. Identify every planned scenario reference
   and the commands or procedures specified for the run.
2. Confirm the revision or build under test, date, and isolated environment.
   Do not include credentials, tokens, or private test data in the record.
3. In the change's documentation folder,
   create `06-Test_Execution_Record.md` from
   `../../templates/change-documentation/06-Test_Execution_Record.md` before
   running tests. Fill in known run metadata and list all planned scenario references.
   If the record already exists for this run, continue updating it without
   deleting prior results.
4. Run the planned commands in the documented environment. After each command,
   update the record with the exact command, working directory, environment,
   exit status, available pass/fail/skip/deselected totals, and outcomes mapped
   to scenario references. Preserve failed results when a test is retried; distinguish
   each attempt and its outcome.
5. Record failures, skips, deselected tests, blocked checks, and checks not run
   with their reasons. Do not omit a planned scenario reference or claim a result that
   was not observed. If commands or scope must change, document what changed
   and why.
6. Keep generated reports, screenshots, videos, and traces in their usual
   ignored or CI artifact locations. Link relevant evidence in the record;
   copy artifacts into the requirements package only when a specific artifact
   is needed as evidence.
7. Before finishing, reconcile the record against every planned scenario reference.
   Add reviewer comments and known limitations when available. Mark outstanding
   review or execution information clearly rather than inventing it.