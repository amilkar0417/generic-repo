<!--
Use this template to record the acceptance test execution for an implemented
repository change. Replace every placeholder with verified details and remove
guidance that does not apply. Do not claim that a test passed unless its result
was observed. Record checks that were skipped, deselected, blocked, or failed.
-->

# [Change Name] Test Execution Record

## 1. Execution summary

| Field | Details |
| --- | --- |
| Change | [Ticket, branch or description] |
| Version under test | [Revision, build or snapshot] |
| Execution date | [YYYY-MM-DD, timezone] |
| Test environment | [Isolated environment, configuration, services, and test data] |
| Overall result | [Pass / Fail / Blocked / Partial, with a concise explanation] |

## 2. Test implementation and traceability

Map planned scenarios to actual tests or manual procedures. Use the plan identifiers or section references. Sample IDs are illustrative.

| Scenario ID | Scenario | Test or procedure | Requirements reference |
| --- | --- | --- | --- |
| [TST-001] | [Behavior covered] | [`path/to/spec` — test title] | [Requirements file and section] |

## 3. Environment and setup

Record enough information to understand and reproduce the run without exposing
credentials or private data.

- Isolation method and environment identifier: [container, worktree, CI job, or other]
- Application and dependency versions or commit: [versions / SHA]
- Services and test data used: [services, fixtures, seed data; identify whether data was reset]
- Relevant non-secret configuration: [settings that affect test behavior]
- Setup steps: [commands or concise procedure]

## 4. Commands and execution results

List each command exactly as run, including the working directory or environment
when that affects its meaning. Summarize the run-level totals and record an
outcome for every relevant scenario reference. Include failures, skips, and deselected
tests; do not omit them from the report.

### Command 1: [purpose]

```text
[Exact command]
```

- Working directory/environment: [where it ran]
- Run result: [exit code and pass/fail/blocked status]
- Summary: [passed, failed, skipped, deselected, and total counts, when available]

| TST ID | Outcome | Test(s) and result details |
| --- | --- | --- |
| [TST-001] | [Passed / Failed / Skipped / Deselected / Blocked / Not run] | [Evidence or reason] |

[Repeat for each command or test suite. Explicitly list any planned checks that
were not run and why.]

## 5. Reviewer comments

Record review feedback about the test coverage or execution evidence and how it
was addressed. If there were no reviewer comments, state that explicitly.

- [Reviewer, comment, disposition, and related TST ID]

## 6. Artifacts and evidence

Identify useful evidence by its repository-relative or CI artifact location.
Keep generated reports, screenshots, videos, and traces in their usual ignored
or CI artifact locations. Copy or retain an artifact in the requirements
package only when it is specifically needed as evidence, and identify why.

| Artifact | Location | Related TST ID(s) | Notes |
| --- | --- | --- | --- |
| [Report / trace / screenshot / log] | [Ignored local path or CI artifact link] | [TST-001] | [What it demonstrates] |

## 7. Limitations and follow-up

Record limitations that affect confidence in the results, such as unavailable
dependencies, environment differences, flaky behavior, incomplete coverage, or
checks not run. Link follow-up work where available. If there are no known
limitations, state that explicitly.

- [Limitation or follow-up, impact, and owner/reference]
