<!--
Use this template to define how the scenarios in the testing plan will be
implemented. Replace the placeholders with verified project and change
details, remove guidance comments, and do not leave generic template text in
the final document. This template is shared by pre- and post-implementation
workflows. Replace `{{documentation_timing}}` with the exact timing note
supplied by the invoking skill; do not infer timing from this template. Keep
the visible note directly under the title.
-->

# [Change Name] Test Implementation Plan

> **Documentation timing:** {{documentation_timing}}

## 1. Purpose and implementation boundary

Explain how this document converts the scenarios in the testing plan into
executable automated or manual tests. State the systems under test, the test
levels covered, and what this document does not define.

Reference the source documents:

- Requirements: `[path]`
- Testing plan: `[path]`
- Technical design: `[path]`

The testing plan defines what must be verified. This document defines how the
verification will be implemented.

## 2. Existing test baseline

Record verified repository facts:

- Test frameworks and versions, where verified.
- Existing test directories, fixtures, factories, and helpers.
- Existing commands and CI jobs.
- Existing emulators, containers, databases, and test services.
- Known baseline failures or missing infrastructure.

Do not invent files, commands, dependencies, or test results. Record unknowns
as open questions.

## 3. Test architecture and boundaries

Describe the test architecture and the boundary each test level is allowed to
replace or exercise.

| Test level | System boundary | Real dependencies | Allowed test doubles | Primary purpose |
| --- | --- | --- | --- | --- |
| Unit | [Boundary] | [None or specified] | [Adapters only] | [Purpose] |

State which production paths must be exercised unchanged, especially
authorization, ownership, persistence, migration, and error handling paths.

## 4. Test data, fixtures, and state management

Define synthetic test data and reusable setup:

- Fixtures, factories, and builders.
- Valid, invalid, expired, duplicate, missing, and conflicting data.
- User, tenant, or ownership relationships.
- Database isolation, transactions, cleanup, and parallel execution.
- Emulator or sandbox identity lifecycle.
- Reset and destructive-operation safeguards.

Never use production credentials, real tokens, customer data, or personal data.

## 5. Test environment and dependency setup

Describe how each required test dependency is started, configured, and stopped.

| Dependency | Local behavior | CI behavior | Configuration source | Readiness check | Cleanup |
| --- | --- | --- | --- | --- | --- |
| [Service] | [Behavior] | [Behavior] | [Safe configuration] | [Check] | [Procedure] |

Explicitly document environment separation and fail-safe behavior. Test setup
must never silently select production services or credentials.

## 6. Test implementation tasks

Give each meaningful test implementation task a stable ID, scenario links,
affected areas, dependencies, implementation steps, and verification.

### TIP-001: [Task title]

**Outcome:** [Observable result]

**Scenario links:** `[TST-001]`, `[TST-002]`

**Requirement links:** `[REQ-001]`, `[NFR-001]`

**Depends on:** [Task IDs, design decisions, or None]

**Affected areas:**

- `[verified/path/or/module]`: [Test or fixture change]
- `[configuration/service]`: [Setup change]

**Implementation steps:**

1. [Concrete test implementation step]
2. [Fixture, mock, emulator, or environment step]
3. [Cleanup, documentation, or CI step]

**Verification:**

- [Command or procedure]
- [Expected result and failure evidence]

**Completion evidence:** [Test output, artifact, or review evidence]

Repeat for unit, component, API, integration, database, migration, contract,
end-to-end, security, accessibility, resilience, and manual-test work as
applicable.

## 7. Test-level implementation details

### Unit and component tests

Define fixtures, seams, mocks, and assertions for isolated behavior. Do not
mock away the rule being tested.

### API and integration tests

Define request setup, real framework boundaries, persistence behavior, cleanup,
and response or database oracles.

### Database and migration tests

Define migration fixtures, forward and rollback or recovery checks, constraint
verification, transaction failure injection, and data-preservation assertions.

### End-to-end tests

Define the environment, user journey, identity mechanism, synchronization
waits, cleanup, and diagnostics. Keep third-party consent UI automation out of
CI unless explicitly approved and supported.

### Security, resilience, accessibility, and manual tests

Define the concrete test procedure, environment, oracle, evidence, and owner
for each applicable category.

## 8. Test commands, CI, and execution order

Document verified commands and when they run:

| Check or suite | Command or procedure | Preconditions | Trigger | Blocks |
| --- | --- | --- | --- | --- |
| [Suite] | `[Verified command]` | [Setup] | [Change/PR/release] | [Merge/release] |

Define ordering where suites depend on emulators, databases, migrations, or
generated fixtures. Include bounded timeouts and diagnostic output for
eventual state transitions.

## 9. Scenario-to-task traceability

Map every mandatory scenario to one or more implementation tasks.

| Scenario ID | Requirement or acceptance ID | Test implementation task IDs | Test level | Evidence | Status or gap |
| --- | --- | --- | --- | --- | --- |
| [TST-001] | [REQ-001/AC-001] | [TIP-001] | [Unit/API/UI] | [Evidence] | [Planned/gap] |

## 10. Quality gates and evidence

Define the evidence required before test implementation is considered ready:

- Fixtures are isolated, deterministic, safe to rerun, and free of secrets.
- Each mandatory scenario has an implementation task and an observable oracle.
- Required commands and environment setup are documented and verified.
- Failure, security, ownership, migration, and cleanup paths are covered.
- CI behavior and blocking suites are explicit.
- Manual checks identify their evidence and owner.

## 11. Risks, assumptions, and open questions

### Risks and mitigations

| Risk | Impact | Likelihood | Detection | Mitigation or fallback | Owner |
| --- | --- | --- | --- | --- | --- |
| [Risk] | [Impact] | [Low/Medium/High] | [Signal] | [Action] | [Owner] |

### Assumptions

- [Assumption, evidence, and impact if false]

### Open questions

- [Question, decision owner, due point, and impact if unresolved]

## 12. Definition of done

- Every mandatory scenario maps to a completed or explicitly blocked task.
- Test fixtures, dependencies, and cleanup are documented.
- Required automated and manual tests have defined commands or procedures.
- Test oracles and failure evidence are explicit.
- CI, local, and release execution boundaries are documented.
- No credentials, raw tokens, personal data, or production identifiers are
  included.
- Known gaps, risks, and owners are documented.

## Authoring rules for the LLM

1. Read the requirements, testing plan, technical design, repository
   instructions, and relevant code before creating tasks.
2. Use the exact requirement, acceptance-criterion, and scenario IDs from the
   source documents.
3. Verify paths, symbols, commands, dependencies, and CI behavior before
   naming them.
4. Separate test strategy from test implementation; do not merely repeat the
   scenario catalog.
5. Preserve the production authorization, ownership, persistence, and error
   boundaries that the tests are intended to verify.
6. Make fixtures, failure injection, cleanup, and environment safety explicit.
7. Do not invent test results, coverage percentages, infrastructure behavior,
   or completed work.
8. Give every task an observable outcome, verification method, and evidence.
9. Record assumptions, blockers, and deferred coverage with owners and impact.
10. Remove unused sections, placeholders, and template instructions from the
    final change-specific document.
