<!--
Use this template to write requirements for a repository change. Replace the
placeholders with change-specific content and remove guidance comments from
the final document. This template is shared by pre- and post-implementation
workflows. Replace `{{documentation_timing}}` with the exact timing note
supplied by the invoking skill; do not infer timing from this template. Keep
the visible note directly under the title.
-->

# [Change Name] Requirements

> **Documentation timing:** {{documentation_timing}}

## 1. Purpose

State the user or business problem this change addresses and the outcome it must
provide. Keep this section understandable to a stakeholder who does not need
to know the implementation details.

Include:

- The problem or opportunity.
- The intended users or systems.
- The measurable or observable outcome.
- Important business, product, or delivery constraints.

Do not describe a solution in detail here. Explain what success means.

## 2. Existing application context

Describe the relevant current system context needed to understand the change:

- Applications, services, or clients involved.
- Existing workflows, modules, or data that will be affected.
- Current behavior that will be preserved, replaced, or extended.
- Relevant technology or platform constraints.
- Known dependencies on other features or external systems.

Separate verified facts from assumptions. Do not invent repository behavior;
mark information that still needs investigation as an open question.

## 3. Scope

### In scope

List the capabilities and behavior included in this change. Each item should
be concrete enough to map to one or more requirements.

### Out of scope

List related capabilities explicitly excluded from this change. Explain the
boundary when excluding something that a reader might reasonably expect.

### Future extension points

List likely future needs that influence the requirements now, without silently
expanding the current scope.

## 4. Actors and terminology

Define the actors, systems, domain objects, and terms used in the document.
Use one term consistently for each concept. Identify permissions or trust
boundaries when different actors can perform different actions.

| Term | Definition |
| --- | --- |
| [Term] | [Precise definition for this change] |

## 5. User and system workflows

Describe the important workflows in order. Include the normal path and the
relevant alternate, failure, cancellation, and recovery paths.

### [Workflow name]

1. [Actor or system action]
2. [System response]
3. [Next action or outcome]

For workflows involving asynchronous work, external systems, or state changes,
state what happens when a dependency is unavailable, duplicated, delayed, or
returns invalid data.

## 6. Functional requirements

Write each requirement as a separate, uniquely identified statement. Use
normative language such as **shall** for mandatory behavior, **should** for a
strong recommendation, and **may** for optional behavior.

Every mandatory requirement must be:

- Specific: one behavior or closely related rule per requirement.
- Unambiguous: avoid subjective terms such as "easy", "fast", or "secure"
	without defining them.
- Testable: a reviewer can determine pass or fail from observable behavior.
- Feasible: consistent with the stated scope and constraints.
- Traceable: referenced by acceptance criteria and, later, the testing plan.

Group requirements by capability. Use stable IDs with a short category prefix,
for example `AUTH-001`, `DATA-001`, or `UI-001`. Do not reuse IDs when editing
the document.

### [Capability area]

#### [PREFIX]-001: [Short requirement title]

The [system or actor] shall [observable behavior].

Include relevant details such as:

- Preconditions and triggering event.
- Inputs, validation rules, and allowed values.
- Expected output or state change.
- Authorization and ownership rules.
- Error, retry, timeout, cancellation, and duplicate-request behavior.
- Rules for preserving or transforming existing data.

#### [PREFIX]-002: [Short requirement title]

The [system or actor] shall [observable behavior].

Repeat this structure for every requirement. Do not combine unrelated rules
into one large paragraph.

## 7. Data and state requirements

Specify the business meaning and lifecycle of important data without deciding
implementation details that belong in the technical design.

Cover where relevant:

- Entities, attributes, required and optional fields, and valid values.
- Identity, ownership, uniqueness, and relationship rules.
- State transitions and which actors can cause them.
- Creation, update, archival, deletion, and retention behavior.
- Consistency, ordering, idempotency, and concurrency expectations.
- Import, export, migration, and backward-compatibility needs.
- Handling of missing, stale, duplicate, or corrupt data.

### State transition rules

| Current state | Trigger | Required result | Invalid transition behavior |
| --- | --- | --- | --- |
| [State] | [Event] | [New state and side effects] | [Error or no-op] |

## 8. Interface and integration requirements

Describe observable contracts for user interfaces, APIs, events, files, or
external services. Do not prescribe internal classes or directory structures.

For each interface, define as applicable:

- Operation, route, command, or event name.
- Request/input shape and validation.
- Response/output shape and status or result values.
- Authentication, authorization, and ownership rules.
- Error format and failure behavior.
- Versioning, compatibility, retries, idempotency, and timeouts.
- External dependency assumptions and outage behavior.

For UI behavior, include loading, empty, success, validation-error, failure,
permission, cancellation, and responsive states when applicable.

## 9. Non-functional requirements

State measurable quality attributes and their conditions. Avoid listing a
quality adjective without a threshold, scope, or verification method.

Include only relevant categories, such as:

- **Performance:** response-time or throughput target, workload, and percentile.
- **Availability and resilience:** dependency failures, recovery, retries, and
	graceful degradation.
- **Security:** authentication, authorization, secret handling, threat
	boundaries, input validation, auditability, and abuse prevention.
- **Privacy and compliance:** collection, visibility, retention, deletion, and
	regulatory constraints.
- **Accessibility:** applicable standards and keyboard, screen-reader, focus,
	contrast, or motion behavior.
- **Usability:** user-visible feedback and recovery expectations.
- **Observability:** logs, metrics, traces, alerts, and sensitive-data rules.
- **Scalability:** supported data volume, users, concurrency, or growth.
- **Compatibility:** browsers, operating systems, API versions, and migrations.
- **Maintainability and operations:** configuration, deployment, rollback, and
	support requirements.

Use IDs such as `NFR-001` when these are independently testable requirements.

## 10. Configuration and environments

Document differences between local, test, staging, and production behavior.
Specify:

- Required configuration and safe defaults.
- Public values versus backend-only secrets.
- Environment-specific external services and data.
- Feature flags or rollout controls.
- Migration, seed, reset, and destructive-operation safeguards.
- Deployment, rollback, and compatibility expectations.

Never include real credentials, private keys, tokens, or personal data.

## 11. Security and privacy requirements

Use this section for security rules that deserve explicit visibility even when
they also appear under functional or non-functional requirements.

Address as applicable:

- Trust boundaries and sources of identity.
- Authorization for every protected operation.
- Tenant, user, or resource ownership isolation.
- Input validation and output disclosure.
- Secret storage and credential handling.
- Sensitive-data logging and audit events.
- Abuse, rate limiting, replay, and denial-of-service considerations.
- Data retention, deletion, export, and privacy expectations.

Do not treat frontend checks as a substitute for backend authorization.

## 12. Acceptance criteria

Write end-to-end, observable conditions that demonstrate the change is
complete. Number each criterion and cover the normal path, important failure
paths, permissions, data integrity, and relevant quality requirements.

Each criterion should describe a verifiable result, not an implementation
task. Use concrete inputs and expected outcomes where useful.

1. [Given a starting condition, when an action occurs, then the expected result occurs.]
2. [An invalid or unauthorized action produces the required result.]
3. [Existing data or behavior is preserved or changed as specified.]

## 13. Traceability matrix

Map each requirement to at least one acceptance criterion. Add a test reference
when a test plan exists. Every requirement and acceptance criterion should be
covered, or explicitly marked as needing clarification.

| Requirement ID | Acceptance criteria | Planned verification | Notes or open gap |
| --- | --- | --- | --- |
| [PREFIX-001] | [AC-001] | [Unit/API/UI/manual] | [None or explanation] |

## 14. Assumptions, open questions, and risks

Keep unresolved decisions visible instead of silently choosing for the
stakeholder.

### Assumptions

- [Assumption and why it is reasonable]

### Open questions

- [Question, decision owner, and impact if unresolved]

### Risks and mitigations

| Risk | Impact | Likelihood | Mitigation or fallback |
| --- | --- | --- | --- |
| [Risk] | [Impact] | [Low/Medium/High] | [Mitigation] |

## 15. Definition of done

State the evidence required before this change can be considered complete.
Include only applicable items, such as:

- All in-scope requirements are implemented and traceable.
- Acceptance criteria pass for normal and failure paths.
- Unit, integration, API, UI, or end-to-end tests are updated as appropriate.
- Security, privacy, accessibility, and performance checks are complete.
- Database migrations and rollback or recovery behavior are verified.
- Documentation, configuration templates, and operational notes are updated.
- No secrets, real personal data, or unapproved scope are included.

## Requirements authoring rules for the LLM

When using this template:

1. Ask clarifying questions when a missing decision could change scope,
	 architecture, security, data behavior, or acceptance criteria.
2. Do not invent product rules, repository facts, users, APIs, metrics, or
	 dependencies. Label assumptions and open questions instead.
3. Derive requirements from the user's goal and existing system context before
	 proposing implementation details.
4. Keep requirements independent where possible and assign stable unique IDs.
5. Prefer observable behavior and measurable thresholds over solution choices.
6. Include negative paths, authorization boundaries, data integrity, and
	 operational behavior, not only the happy path.
7. Keep out-of-scope items explicit so they are not accidentally implemented.
8. Check that terminology, IDs, workflows, data rules, and acceptance criteria
	 are consistent across the entire document.
9. End with a concise list of unresolved questions if any remain. Do not claim
	 the requirements are complete while material questions are unanswered.
10. Remove template instructions, placeholders, and unused sections from the
	 final change-specific document while preserving useful traceability.
