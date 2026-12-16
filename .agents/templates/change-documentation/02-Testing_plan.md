<!--
Use this template to write a testing plan for a repository change. Replace the
placeholders with verified project and change details, remove guidance
comments, and do not leave generic template text in the final document. This
template is shared by pre- and post-implementation workflows. Replace
`{{documentation_timing}}` with the exact timing note supplied by the invoking
skill; do not infer timing from this template. Keep the visible note directly
under the title.
-->

# [Change Name] Testing Plan

> **Documentation timing:** {{documentation_timing}}

## 1. Purpose

Explain what the testing plan proves and which requirements or risks it
covers. State the intended quality outcome, the systems under test, and the
boundaries of the plan.

Include:

- The change and user or business outcome being verified.
- The requirements document and requirement IDs covered.
- The main correctness, security, reliability, compatibility, or usability
	risks.
- What is explicitly excluded from testing and why.

Do not claim that a test proves more than it actually exercises. Distinguish
change verification from general regression coverage.

## 2. Existing test and system context

Describe only verified facts about the repository and its test tooling:

- Applications, services, modules, APIs, data stores, and external services
	involved.
- Existing unit, integration, contract, end-to-end, performance, security, or
	accessibility test suites.
- Existing test commands, fixtures, factories, mocks, emulators, containers,
	CI jobs, and environment conventions.
- Current coverage that will be preserved, extended, or replaced.

Separate verified facts, assumptions, and open questions. Do not invent a
test framework, command, endpoint, fixture, or CI job. Mark information that
requires implementation or confirmation as an open question.

## 3. Testing principles

State the rules that keep the plan trustworthy. Address applicable items such
as:

- Prefer deterministic automated tests over repeated manual checks.
- Keep unit tests isolated from network services, browsers, real credentials,
	and production data.
- Use integration tests where behavior depends on real persistence, protocol,
	serialization, transactions, queues, or framework wiring.
- Make tests safe to rerun, parallelize, and execute in CI.
- Use stable identifiers and explicit data when exact results are asserted.
- Do not weaken the behavior under test by mocking the authorization,
	validation, or business rule being verified.
- Avoid tests coupled to visual layout or incidental implementation details
	when accessible roles, public interfaces, or domain behavior are available.
- Treat flaky tests as defects: quarantine them only with an owner, reason,
	issue, and removal target.
- Never use production credentials, tokens, personal data, or customer data in
	automated tests.

## 4. Scope and risk-based strategy

### In scope

List the behaviors, interfaces, state transitions, integrations, and quality
attributes that this plan must verify. Link each item to requirement IDs.

### Out of scope

List related behavior that will not be tested by this plan. Explain
how it is covered elsewhere or why the risk is accepted.

### Risk assessment

Identify the highest-impact and highest-likelihood failure modes. For each
risk, state the test level, scenario, oracle, and fallback if automation is
not feasible.

| Risk | Impact | Likelihood | Detection method | Mitigation or fallback |
| --- | --- | --- | --- | --- |
| [Failure mode] | [Low/Medium/High] | [Low/Medium/High] | [Test or review] | [Action] |

Testing depth shall be proportional to risk. Security, data loss, payment,
authorization, migration, and destructive-operation risks require negative and
recovery scenarios, not only happy-path tests.

## 5. Test levels and responsibilities

Describe which test level owns each behavior and why. Use only levels relevant
to the change.

### 5.1 Static checks and unit tests

Specify pure functions, validation, parsing, transformations, state logic,
error mapping, and small failure cases that should run quickly without
external services.

### 5.2 Component or module tests

Specify behavior at a module boundary, including rendering, event handling,
loading, empty, success, validation-error, permission, cancellation, and
failure states where applicable.

### 5.3 API, service, or integration tests

Specify tests that exercise routing, middleware, authorization, serialization,
transactions, persistence, queues, filesystem behavior, or framework wiring
together. Use real dependencies when mocks would hide the risk.

### 5.4 Contract and compatibility tests

Include these when one service, client, event producer, file, or external
provider depends on another. Verify request and response shapes, status/error
semantics, event schemas, version compatibility, and backward compatibility.

### 5.5 End-to-end tests

Specify a small number of high-value user journeys across the real application
boundaries. Keep them independent, deterministic, and focused on outcomes.
Do not automate third-party login or payment UIs in CI when an emulator,
stub, dedicated test account, or provider contract test is safer.

Use existing scenario IDs or assign stable IDs such as `TST-001`.
For automated scenarios in scope, draft tests before implementation using
the project's framework, language and test locations. Link scenarios to
test paths and titles. If automation is unavailable or outside scope,
document manual steps, expected results and gaps.
Keep pre-implementation failures separate from acceptance results.

For a retrospective testing plan, record the existing tests, procedures and
IDs, and identify missing coverage without implying tests were created
before implementation.

### 5.6 Performance, load, resilience, or recovery tests

Include measurable scenarios when the change affects latency, throughput,
concurrency, resource usage, availability, retries, timeouts, failover,
backups, restore, or recovery. State workload, duration, thresholds, and test
data volume.

### 5.7 Security and privacy tests

Cover authentication, authorization, ownership isolation, input validation,
secret handling, logging, replay, rate limiting, abuse resistance, sensitive
data exposure, and access after state changes when applicable.

### 5.8 Accessibility and cross-platform tests

For user interfaces, specify keyboard navigation, focus management, semantic
roles and names, screen-reader behavior, contrast, responsive layout, reduced
motion, and supported browser or device coverage as applicable.

## 6. Scenario catalog

List concrete scenarios with unique IDs. Every important requirement shall map
to one or more scenarios. Include normal, boundary, invalid, unauthorized,
duplicate, concurrent, delayed, unavailable, cancelled, and recovery paths as
the change requires.

Use a table like this for concise scenarios:

| ID | Requirement | Preconditions and data | Action | Expected result | Test level | Test or manual procedure | Automation |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [TST-001] | [REQ-001] | [State] | [Action] | [Observable result] | [Unit/API/E2E] | [Test path and title or manual procedure] | [Automated/Manual] |

For complex workflows, add a subsection with numbered steps. Expected results
must be observable and testable; avoid words such as â€œworks correctlyâ€ without
defining the result.

## 7. Test data, fixtures, and state management

Define how data is created, isolated, reset, and removed.

Address as applicable:

- Factories for minimal per-test data.
- Named fixtures for reusable states.
- Deterministic identifiers and clocks.
- Valid, invalid, boundary, empty, duplicate, stale, and corrupt data.
- User, tenant, role, ownership, and permission combinations.
- Database migrations and schema version used by tests.
- Seed data versus test fixtures versus development/demo data.
- Isolation for parallel workers.
- Cleanup after success and failure.
- Explicit guards against destructive actions on development or production
	environments.

State whether tests use transactions, disposable databases, schemas,
containers, emulators, or service virtualization, and explain why.

## 8. Test environments and external dependencies

Define the environments in which each test category runs:

| Environment | Purpose | Services | Data policy | Trigger |
| --- | --- | --- | --- | --- |
| [unit] | [Fast isolated checks] | [Mocks only] | [Synthetic] | [Every change] |

Document configuration requirements, safe defaults, startup and shutdown
behavior, network access, service versions, timeouts, retries, and failure
behavior. Tests shall fail clearly when required configuration is missing and
shall never silently fall back to production credentials or data.

For external providers, explain whether the plan uses a fake, emulator, local
container, sandbox account, contract test, or manual smoke test. Record what
cannot be reliably automated and why.

## 9. Test oracles and observability

For every scenario, define how pass or fail is determined. Prefer observable
outcomes such as response status and body, persisted state, emitted event,
visible UI state, log/metric, or recovery result.

Specify:

- Assertions that must be made.
- Relevant logs, metrics, traces, screenshots, videos, or artifacts.
- How sensitive values are redacted.
- How asynchronous work is awaited without arbitrary sleeps.
- Timeout, retry, polling, and eventual-consistency rules.
- How failures identify the test, commit, environment, and relevant service.

## 10. Traceability matrix

Map every requirement to at least one test scenario and planned verification.
Map every acceptance criterion as well. Do not leave mandatory requirements
uncovered; record an owner and decision for every gap.

| Requirement ID | Acceptance criterion | Test IDs | Verification type | Status or gap |
| --- | --- | --- | --- | --- |
| [REQ-001] | [AC-001] | [TST-001] | [Automated/manual/review] | [Planned/covered/gap] |

## 11. Execution plan and quality gates

Describe when tests run and what blocks progress.

### Before implementation

- Confirm requirements, risks, test levels, test data, and unresolved
	dependencies.
- Identify seams, fixtures, emulators, containers, and CI changes needed.

### During implementation

- Verify planned behavior against applicable scenarios.
- Add or update unit, component, API, and integration tests alongside the
  behavior they protect.
- Keep failures local and diagnostic.
- Update scenarios and traceability when requirements change.

### Acceptance test execution and reporting

Use the project QA workflow or the qa-test-execution skill when available.
Start the execution record alongside the plan or in the designated location before
the first test command, then update it as each command completes. Record results
for every planned scenario reference, including failures, skips, deselected tests, and
checks not run.

### Pull request gate

Specify the exact checks required before merge, their order or parallelism,
expected duration where known, and the policy for failures or quarantined
tests.

### Release gate

Specify migration checks, smoke tests, deployment verification, security scans,
performance checks, backup/restore checks, and manual approvals that apply
before release.

### Minimum quality gate

Define objective completion conditions. A change shall not be considered
tested merely because the happy path passes. Include relevant negative,
authorization, data-integrity, regression, accessibility, and recovery checks.

## 12. Manual testing and exploratory testing

Document manual checks that are valuable but impractical or unsafe to automate.
For each check, specify tester, environment, data, steps, expected result,
evidence, and cleanup.

Include exploratory charters for ambiguous, novel, high-risk, or highly visual
behavior. Manual testing shall supplement, not replace, deterministic automated
coverage for repeatable requirements.

## 13. Defects, flaky tests, and failure handling

Define:

- What constitutes a test failure, product defect, infrastructure failure, or
	test defect.
- Required defect information: scenario ID, requirement ID, commit,
	environment, reproduction steps, expected result, actual result, logs, and
	artifacts.
- Whether failures block merge or release.
- Ownership and time limits for quarantined or flaky tests.
- Retry policy and how retries avoid hiding real intermittent failures.
- Reproduction and cleanup expectations.

## 14. Coverage and maintenance

Define meaningful coverage measures without relying only on a global percentage.
Consider requirement coverage, branch or mutation coverage for critical rules,
API/error coverage, browser coverage, contract versions, and risk coverage.

Explain how the plan will be maintained when requirements, schemas, APIs,
providers, browsers, dependencies, or deployment environments change. Remove
obsolete tests instead of preserving misleading checks.

## 15. Assumptions, open questions, and risks

### Assumptions

- [Assumption, evidence, and impact if false]

### Open questions

- [Question, decision owner, due point, and impact if unresolved]

### Testing risks and mitigations

| Risk | Impact | Likelihood | Mitigation or fallback | Owner |
| --- | --- | --- | --- | --- |
| [Risk] | [Impact] | [Low/Medium/High] | [Action] | [Owner] |

## 16. Definition of done

State the evidence required before the testing plan and change can be
considered complete. Include, as applicable:

- All in-scope requirements and acceptance criteria have traceable coverage.
- Required automated tests pass in the documented environment.
- Negative, boundary, authorization, and failure/recovery scenarios are
	covered according to risk.
- Test data is isolated, synthetic or approved, and safe to clean up.
- CI and release quality gates are configured and verified.
- Manual and exploratory checks are recorded with results and evidence.
- Security, privacy, accessibility, compatibility, and performance checks are
	complete when applicable.
- Known gaps, flaky tests, residual risks, and follow-up owners are documented.

## Authoring rules for the LLM

When generating a change-specific testing plan from this template:

1. Read the requirements and technical design first; use their IDs and terms
	 consistently.
2. Inspect the repository before naming tools, commands, files, endpoints,
	 fixtures, or existing tests.
3. Preserve verified facts and label assumptions or open questions explicitly.
4. Derive scenarios from every mandatory requirement and acceptance criterion.
5. Cover both successful and unsuccessful behavior, including security and
	 data-integrity boundaries.
6. Choose the lowest test level that can prove a behavior, then add higher-level
	 tests for important integration and user journeys.
7. Prefer a small, high-value end-to-end suite over duplicating every unit case
	 in a browser.
8. Never invent passing test results, coverage numbers, commands, tools, or
	 infrastructure that have not been verified.
9. Use normative language for required gates and label recommendations as
	 recommendations.
10. Keep the final document change-specific: remove unused sections or mark
	 them not applicable with a reason rather than leaving generic placeholders.
