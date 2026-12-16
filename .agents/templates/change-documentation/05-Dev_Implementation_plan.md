<!--
Use this template to write an implementation plan for a repository change.
Replace the placeholders with verified project and change details, remove
guidance comments, and do not leave generic template text in the final
document. This template is shared by pre- and post-implementation workflows.
Replace `{{documentation_timing}}` with the exact timing note supplied by the
invoking skill; do not infer timing from this template. Keep the visible note
directly under the title.
-->

# [Change Name] Development Implementation Plan

> **Documentation timing:** {{documentation_timing}}

## 1. Purpose and implementation boundary

Explain how this plan converts the approved requirements, technical design,
and testing plan into executable work. State the intended outcome, the systems
affected, and what is explicitly excluded.

Reference the source documents and their stable IDs:

- Requirements: `[path]`
- Technical design: `[path]`
- Testing plan: `[path]`
- Test implementation plan: `[path]`

The plan shall describe production implementation work, not restate the entire
design or test implementation plan. Test implementation tasks should be
referenced by their `TIP-*` IDs rather than redefined here.
Every task must lead to a change, verification, documentation update, or
decision needed to deliver the change.

## 2. Implementation principles and constraints

State the rules that guide implementation. Address applicable items such as:

- Preserve existing behavior outside the approved scope.
- Prefer small vertical slices that leave the system buildable and testable.
- Reuse established repository patterns before adding abstractions.
- Add or update tests with each behavior change.
- Keep migrations, configuration, and deployment changes explicit.
- Separate local, test, staging, and production data and credentials.
- Protect security boundaries in the backend or authoritative service.
- Make retries, duplicate requests, partial completion, and recovery safe.
- Never commit credentials, private keys, tokens, personal data, or production
	identifiers.

If a principle is a recommendation rather than a hard constraint, label it as
such. Do not invent constraints that are not supported by the requirements,
technical design, repository, or stakeholder decisions.

## 3. Current baseline and preconditions

Record the verified starting point before implementation:

- Current branch or revision and relevant repository state.
- Existing startup, build, lint, test, migration, and smoke-test commands.
- Existing behavior or test failures that must be distinguished from new work.
- Files, modules, services, schemas, and interfaces affected.
- Required tools, dependencies, credentials, external services, or access.
- Data preservation, compatibility, or rollout constraints.

### Baseline verification

List the checks that must pass or be recorded before changes begin:

| Check | Command or procedure | Expected result | Evidence |
| --- | --- | --- | --- |
| [Baseline check] | `[Verified command/procedure]` | [Result] | [Log/issue/link] |

Do not claim a command or result unless it has been verified. Mark unknown
commands and pre-existing failures as open questions or baseline gaps.

## 4. Decisions required before implementation

List decisions that can change architecture, scope, data safety, security,
cost, or task ordering. Assign an owner and identify the phase blocked by each
decision.

| Decision | Options | Recommended choice | Owner | Needed before | Status |
| --- | --- | --- | --- | --- | --- |
| [Decision] | [Options] | [Choice or guidance] | [Owner] | [Phase/task] | [Open/accepted] |

Do not silently choose material behavior in a task. Resolve it here or record
the open question and its implementation fallback.

## 5. Phase overview

Divide the work into ordered phases with independently verifiable outcomes.
Prefer vertical slices over layers that leave a long period with no usable
behavior.

| Phase | Outcome | Depends on | Main risks | Completion gate |
| --- | --- | --- | --- | --- |
| 0. [Baseline] | [Outcome] | None | [Risk] | [Evidence] |

Each phase should state what becomes true when it is complete and what must be
true before the next phase begins.

## 6. Implementation tasks

Give every task a stable ID, concise title, owner or role, affected area,
dependencies, implementation details, and verification. Tasks should be small
enough to review and resume independently, but not so small that the plan
becomes a list of trivial edits.

### IMP-001: [Task title]

**Outcome:** [Observable result of completing the task]

**Requirement links:** `[REQ-001]`, `[NFR-001]`

**Test links:** `[TST-001]`, `[AC-001]`

**Depends on:** [Task IDs, decision IDs, or None]

**Affected areas:**

- `[verified/path/or/module]`: [Change]
- `[configuration/interface/data area]`: [Change]

**Implementation steps:**

1. [Concrete implementation step]
2. [Concrete implementation step]
3. [Documentation or configuration step]

**Compatibility and safety notes:** [Migration, security, rollout, or data considerations]

**Verification:**

- [Focused test or check]
- [Expected observable result]

**Completion evidence:** [Test output, review, migration result, screenshot, or other artifact]

Repeat this structure for every meaningful implementation task. Include tasks
for code, tests, migrations, configuration, observability, documentation,
deployment, and cleanup when they are required by the design.

## 7. Data and migration sequence

Use this section when the change affects persistent data, events, files, or
external state. Define an ordered, safe sequence:

1. [Add compatible schema or storage structure]
2. [Backfill or transform existing data]
3. [Deploy code that reads both versions if needed]
4. [Switch writes or traffic]
5. [Validate data and remove obsolete structures only when safe]

For each migration, specify:

- Preconditions and backup requirements.
- Forward migration behavior and expected duration.
- Locking, concurrency, and partial-failure behavior.
- Validation and monitoring.
- Downgrade, forward-fix, restore, or rollback limitations.
- Compatibility with old and new application versions.
- Exact environment safeguards against destructive operations.

Never label a data migration reversible when it can lose information. If an
application rollback cannot be paired with a schema rollback, state the
required recovery procedure.

## 8. Configuration, secrets, and environment work

List the environment-specific implementation work without including secrets.
For each value or integration, state where it is defined and how it is
validated.

| Setting or integration | Local/test behavior | Hosted behavior | Secret? | Validation task |
| --- | --- | --- | --- | --- |
| [Name] | [Behavior] | [Behavior] | [Yes/No] | [IMP-ID] |

Include tasks for:

- Environment templates and safe defaults.
- Startup validation for required values.
- Secret storage, rotation, access, and redaction.
- Emulator, sandbox, fake, or test-service configuration.
- Feature flags and rollout controls.
- Documentation of setup without real credentials.

## 9. Test integration and quality gates

Map production implementation work to the testing plan and the test
implementation plan. Specify which `TIP-*` tasks are completed with each
change task and when the resulting suites run.

| Test level | Required coverage | Test implementation task IDs | Development task IDs | Runs when | Blocks |
| --- | --- | --- | --- | --- | --- |
| Unit | [Behavior] | [TIP-IDs] | [IMP-IDs] | [Trigger] | [Merge/release] |

Include relevant integration work for:

- Unit and component tests.
- API or service integration tests.
- Contract and compatibility tests.
- Database migration and data-integrity tests.
- End-to-end user journeys.
- Security, privacy, accessibility, performance, or resilience tests.
- Test fixtures, factories, emulators, containers, and reset/cleanup defined in
  the test implementation plan.

Do not substitute â€œrun the testsâ€ for a verification plan. Name the behavior,
environment, expected result, and failure evidence. Do not invent coverage
numbers or passing results.

## 10. Observability and operational readiness

Identify implementation tasks required for operators to detect, diagnose, and
recover from failures:

- Logs, metrics, traces, correlation IDs, and sensitive-data redaction.
- Health/readiness checks and dependency checks.
- Deployment and migration status signals.
- Alerts, notifications, dashboards, and ownership.
- Runbooks for common failure paths.
- Backup, restore, rollback, and recovery procedures.

Every operational task must have a verification method and an owner. Do not
promise automatic rollback, zero downtime, or a recovery target unless the
platform and implementation support it.

## 11. Rollout and rollback plan

Describe how the implementation reaches users safely:

### Pre-release

- [Build, migration, security, configuration, and backup checks]

### Release sequence

1. [Deploy or enable compatible foundation]
2. [Apply schema or configuration change]
3. [Deploy application behavior]
4. [Enable flag or route traffic]
5. [Run smoke and health checks]

### Stop or rollback triggers

- [Observable failure or threshold]

### Recovery procedure

1. [Identify last known-good release or backup]
2. [Perform rollback, forward fix, or restore]
3. [Verify application, data, and security behavior]
4. [Record outcome and follow-up work]

Explicitly state what cannot be rolled back and how the team recovers instead.

## 12. Documentation and handoff

List documentation that must be created or updated:

- Local setup and development commands.
- Environment variables and secret ownership.
- API, event, schema, or migration documentation.
- Deployment and release instructions.
- Monitoring, alert response, rollback, backup, and restore runbooks.
- User-facing or support-facing behavior changes.
- Known limitations and future extension points.

Each document task should identify its target path or system and its
verification method.

## 13. Change management and dependencies

Document work outside the immediate repository or team:

- External provider configuration or approvals.
- DNS, certificates, accounts, permissions, or infrastructure.
- Dependency upgrades and compatibility constraints.
- Parallel workstreams and merge ordering.
- Feature flags or coordinated client/server releases.

| Dependency | Required action | Owner | Needed by | Blocking? | Fallback |
| --- | --- | --- | --- | --- | --- |
| [Dependency] | [Action] | [Owner] | [Phase/task] | [Yes/No] | [Fallback] |

Do not hide external work in a vague implementation task. Make blockers and
handoffs visible.

## 14. Traceability matrix

Map every requirement, acceptance criterion, and important testing scenario to
implementation tasks. Every mandatory item must be covered or explicitly
recorded as a gap.

| Requirement or acceptance ID | Test/scenario ID | Implementation task IDs | Verification evidence | Status or gap |
| --- | --- | --- | --- | --- |
| [REQ-001/AC-001] | [TST-001] | [IMP-001] | [Evidence] | [Planned/complete/gap] |

## 15. Progress tracking and completion gates

Define phase gates using observable evidence rather than elapsed time or task
count.

| Gate | Conditions | Evidence | Approver or owner |
| --- | --- | --- | --- |
| [Phase gate] | [Conditions] | [Artifact/result] | [Owner] |

Track task states consistently, such as `Not started`, `In progress`,
`Blocked`, `Ready for review`, `Complete`, or `Deferred`. A deferred task must
have a reason, owner, and impact assessment.

## 16. Risks, assumptions, and open questions

### Risks and mitigations

| Risk | Impact | Likelihood | Detection | Mitigation or fallback | Owner |
| --- | --- | --- | --- | --- | --- |
| [Risk] | [Impact] | [Low/Medium/High] | [Signal] | [Action] | [Owner] |

### Assumptions

- [Assumption, evidence, and impact if false]

### Open questions

- [Question, decision owner, due point, and impact if unresolved]

## 17. Definition of done

State the evidence required before implementation is complete. Include only
applicable items, such as:

- All mandatory requirements and acceptance criteria map to completed tasks.
- The implementation matches the approved technical design or deviations are
	documented and approved.
- Unit, integration, contract, end-to-end, and quality tests required by risk
	pass in their intended environments.
- Migrations, backfills, rollback limits, and data-integrity checks are
	verified.
- Security, privacy, accessibility, performance, and resilience checks are
	complete when applicable.
- Configuration, secrets, observability, deployment, and recovery procedures
	are documented and verified.
- Local development and existing unaffected workflows continue to work.
- No credentials, personal data, unapproved scope, or unresolved blocking
	questions remain.
- Reviewers can identify the release evidence and the owner for ongoing
	operations.

## Authoring rules for the LLM

When generating a change-specific implementation plan from this template:

1. Read the requirements, technical design, testing plan, test implementation
   plan, repository
	 instructions, and relevant code before creating tasks.
2. Verify current files, symbols, commands, dependencies, and workflows before
	 naming them in the plan.
3. Use the exact requirement, acceptance-criterion, scenario, test task,
   component, and state
	 identifiers already established by the source documents.
4. Separate implementation tasks from decisions, approvals, and external
	 dependencies; assign each an owner or role.
5. Order work by real technical dependencies and data compatibility, not by
	 arbitrary file order.
6. Prefer small vertical slices with a focused verification step after each
	 meaningful change.
7. Include negative paths, security boundaries, data integrity, retries,
	 concurrency, partial failure, rollout, rollback, and operational work when
	 the change affects them.
8. Do not invent files, commands, tools, test results, coverage values,
	 infrastructure behavior, timelines, or completed work.
9. Do not combine unrelated changes into one task, and do not split work into
	 meaningless one-line tasks.
10. Make migration and secret-handling tasks explicit; never bury them in a
		generic â€œupdate backendâ€ or â€œconfigure deploymentâ€ item.
11. Every task must have an observable outcome and a verification method.
12. Record assumptions, blockers, unresolved decisions, and deferred scope with
		owners and impact instead of silently choosing or omitting them.
13. Update the traceability matrix whenever requirements, tests, or task scope
		changes.
14. Remove unused sections, placeholders, and template instructions from the
	 final change-specific document while preserving important risks,
	 decisions, and evidence requirements.
