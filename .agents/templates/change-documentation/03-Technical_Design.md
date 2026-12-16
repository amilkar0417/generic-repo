<!--
Use this template to write a technical design for a repository change. Replace
the placeholders with verified project and change details, remove guidance
comments, and do not leave generic template text in the final document. This
template is shared by pre- and post-implementation workflows. Replace
`{{documentation_timing}}` with the exact timing note supplied by the invoking
skill; do not infer timing from this template. Keep the visible note directly
under the title.
-->

# [Change Name] Technical Design

> **Documentation timing:** {{documentation_timing}}

## 1. Status and purpose

State the design status, author, date, and the requirements and testing-plan
documents that this design answers. Explain what this document decides and
what it deliberately leaves to implementation.

Use statuses such as `Draft`, `Proposed`, `Accepted`, `Superseded`, or
`Rejected`. Record the decision owner and review date when the design affects
security, data, public APIs, infrastructure, or irreversible operations.

Do not present an unverified assumption as an existing system fact. Mark
assumptions, open questions, and decisions that require approval.

## 2. Design goals and non-goals

### Goals

List the technical outcomes the design must achieve. Include relevant
requirements, quality attributes, compatibility constraints, and operational
outcomes.

### Non-goals

State related problems this design does not solve. Explain how the boundary
prevents accidental scope expansion.

### Design constraints

List verified constraints such as existing frameworks, supported platforms,
backward compatibility, data retention, deployment model, latency targets,
security policies, team capabilities, or deadlines.

## 3. Existing system context

Describe the current architecture that the change touches:

- Applications, services, modules, processes, and ownership boundaries.
- Current routes, commands, events, schemas, jobs, or user workflows.
- Existing data models, migrations, configuration, and deployment behavior.
- Existing abstractions or conventions that the design should reuse.
- External services and their known contracts or limitations.
- Current behavior that must be preserved, replaced, or migrated.

Every repository-specific statement must be verified by inspecting the code,
configuration, documentation, tests, or history. If evidence is unavailable,
write it as an assumption or open question instead of guessing.

## 4. Architecture overview

Explain the proposed architecture at the level needed to implement and review
it. Identify components, responsibilities, trust boundaries, data flows, and
ownership. Prefer an accurate Mermaid diagram when the change crosses
components.

```mermaid
flowchart LR
	 Actor[Actor or client] --> Boundary[Application boundary]
	 Boundary --> Service[Affected service]
	 Service --> Data[(Data store)]
	 Service --> External[External dependency]
```

For every component, state:

- What it owns and what it must not own.
- Inputs, outputs, invariants, and failure behavior.
- Whether it is synchronous, asynchronous, stateful, or stateless.
- Its authentication, authorization, and trust boundary.
- Its expected scaling and availability characteristics.

Do not introduce a new service, abstraction, queue, cache, or framework unless
the design explains the problem it solves and why existing mechanisms are
insufficient.

## 5. Responsibilities and boundaries

Use subsections for the relevant clients, services, workers, data stores, and
external systems. For each one, define responsibilities and explicit
non-responsibilities.

### [Component or boundary]

- **Owns:** [State, rules, or operations owned by this component]
- **Consumes:** [Inputs, commands, events, or dependencies]
- **Produces:** [Responses, events, files, or side effects]
- **Must not:** [Rules preventing coupling or duplicated authority]
- **Failure behavior:** [Timeout, retry, fallback, and user-visible result]

Keep authorization and business invariants at the authoritative backend or
domain boundary. Do not treat frontend checks, client state, or duplicated
validation as security enforcement.

## 6. Key workflows and control flow

Describe the important normal, alternate, failure, cancellation, retry,
duplicate, concurrent, delayed, and recovery paths. Use sequence diagrams for
multi-component interactions and numbered steps for implementation clarity.

### [Workflow name]

```mermaid
sequenceDiagram
	 participant A as Actor
	 participant C as Client
	 participant S as Affected service
	 participant D as Data store
	 A->>C: [Action]
	 C->>S: [Request]
	 S->>D: [Read or write]
	 D-->>S: [Result]
	 S-->>C: [Response]
	 C-->>A: [Outcome]
```

Document:

1. Trigger and preconditions.
2. Validation and authorization decisions.
3. State changes and side effects.
4. Response, event, or user-visible outcome.
5. Timeout, retry, idempotency, and duplicate behavior.
6. Recovery or compensation when a later step fails.

Do not use diagrams as a substitute for explaining invariants and failure
handling.

## 7. Data model and state

Describe the logical data model and lifecycle before describing implementation
details. For each entity, table, document, event, or cache entry, specify:

- Identity and ownership.
- Required and optional fields, types, valid values, and defaults.
- Uniqueness, foreign keys, indexes, and relationship rules.
- Creation, update, archival, deletion, and retention behavior.
- State transitions and which actors or events may cause them.
- Consistency, ordering, concurrency, and idempotency rules.
- Handling of missing, stale, duplicate, corrupt, or incompatible data.
- Sensitive fields, access controls, encryption, and logging restrictions.

### [Entity or state model]

| Field or state | Type or meaning | Required | Constraints | Owner or access rule |
| --- | --- | --- | --- | --- |
| [Field] | [Meaning] | [Yes/No] | [Rule] | [Rule] |

### State transitions

| Current state | Trigger | Validation | New state | Side effects | Invalid behavior |
| --- | --- | --- | --- | --- | --- |
| [State] | [Event] | [Rule] | [State] | [Effects] | [Error/no-op] |

## 8. Database, migration, and data-change design

When persistent data changes, specify:

- Schema or model changes and their compatibility with existing data.
- Migration ordering, backfill strategy, validation, and rollback limits.
- Locking, transaction boundaries, expected duration, and concurrency impact.
- Behavior for partially completed migrations or failed deployments.
- Whether old and new application versions can run during rollout.
- Backup, restore, retention, and destructive-operation safeguards.
- Data import, export, archival, or deletion requirements.

Never claim that a migration is reversible if data may be lost. If rollback
requires a forward migration or restore, state that explicitly.

## 9. Interfaces and contracts

Define every externally observable interface affected by the change:

- HTTP/API routes and methods.
- Request, response, event, file, or command shapes.
- Required, optional, and default values.
- Validation and normalization rules.
- Authentication, authorization, ownership, and rate limits.
- Success, error, timeout, retry, and cancellation semantics.
- Idempotency and duplicate-request behavior.
- Versioning, compatibility, and deprecation strategy.

### [Interface name]

**Operation:** `[METHOD /path or event name]`

**Authentication and authorization:** [Rules]

**Request or input:**

```json
{
	 "field": "example"
}
```

**Success result:** [Status, shape, and observable behavior]

**Failure results:**

| Condition | Status or result | Error shape | Retryable |
| --- | --- | --- | --- |
| [Condition] | [Result] | [Shape] | [Yes/No] |

Do not define an interface only from the client perspective. Document the
server-side authorization and validation rules that make it safe.

## 10. Configuration and environments

Define environment-specific behavior for local, test, staging, and production
where relevant. For every setting, state whether it is public, private,
build-time, runtime, required, or optional.

| Setting | Purpose | Local/test value | Hosted value | Secret | Validation |
| --- | --- | --- | --- | --- | --- |
| [Name] | [Purpose] | [Value or placeholder] | [Source] | [Yes/No] | [Rule] |

Specify:

- Safe defaults and startup validation.
- Secret storage, rotation, and access boundaries.
- Feature flags, rollout controls, and environment guards.
- Test doubles, emulators, sandbox services, and external endpoints.
- Migration, seed, reset, and destructive-operation safeguards.
- Configuration compatibility during rolling deployment.

Never include real credentials, private keys, access tokens, or personal data.

## 11. Security and privacy design

Describe the threat boundaries and controls relevant to the change:

- Sources of identity and token or session validation.
- Authorization for every protected operation and resource ownership rule.
- Trust boundaries between browser, API, workers, data stores, and providers.
- Input validation, output encoding, and sensitive-data disclosure rules.
- Secret storage, least privilege, rotation, and revocation.
- Replay, abuse, brute force, rate limiting, and denial-of-service controls.
- Audit events and what must never be logged.
- Data collection, visibility, retention, deletion, and export.
- Encryption in transit and at rest where required.

State which component is authoritative for each security decision. Explain
what happens when an identity provider, authorization service, or secret store
is unavailable.

## 12. Reliability, performance, and scalability

State measurable targets and the conditions under which they apply. Address
only relevant qualities, but do not leave critical qualities as adjectives.

Include:

- Latency percentile, throughput, payload, and concurrency targets.
- Timeouts, retries, backoff, circuit breaking, and retry budgets.
- Idempotency and duplicate side-effect protection.
- Resource limits, connection pools, queue behavior, and backpressure.
- Dependency outage and graceful-degradation behavior.
- Capacity assumptions and scaling boundaries.
- Recovery point objective, recovery time objective, and restore behavior when
  data or service recovery matters.

If a target is unknown, record it as an open question rather than inventing a
number.

## 13. Observability and operations

Define how operators will know that the change is working or failing:

- Structured logs and required fields.
- Metrics, traces, dashboards, and alert thresholds.
- Correlation or request IDs across boundaries.
- Health, readiness, liveness, and dependency checks.
- Deployment, migration, backup, and rollback signals.
- Sensitive-data redaction and log retention.
- Runbooks for common failures and escalation ownership.

Every alert should identify the symptom, impact, likely cause, and next action.
Do not log secrets, bearer tokens, private keys, or unnecessary personal data.

## 14. Deployment, rollout, and rollback

Describe how the design reaches users safely:

- Build artifacts and reproducibility.
- Ordering of infrastructure, schema, backend, worker, and frontend changes.
- Feature flags, canary, phased rollout, or approval gates where relevant.
- Pre-deployment checks and post-deployment smoke tests.
- Compatibility between old and new versions.
- Signals that stop, pause, or reverse the rollout.
- Rollback steps, data compatibility limits, and recovery ownership.

Do not promise zero downtime, automatic rollback, or reversible migrations
without verifying that the platform and data design support it.

## 15. Alternatives and tradeoffs

Record meaningful alternatives considered, especially when the choice affects
cost, complexity, reliability, security, performance, vendor coupling, or
future migration.

| Option | Benefits | Costs or risks | Why selected or rejected |
| --- | --- | --- | --- |
| [Option] | [Benefits] | [Costs] | [Decision] |

Avoid listing alternatives that were not genuinely relevant. Explain why the
chosen approach fits the stated goals and constraints.

## 16. Decisions and open questions

### Decisions

Record decisions that implementers and reviewers must not reinterpret.

| Decision | Rationale | Requirement IDs | Owner | Status |
| --- | --- | --- | --- | --- |
| [Decision] | [Reason] | [IDs] | [Owner] | [Proposed/Accepted] |

### Assumptions

- [Assumption, evidence, and impact if false]

### Open questions

- [Question, decision owner, due point, and impact if unresolved]

Do not hide unresolved decisions inside implementation tasks. A design is not
complete if a material security, data, compatibility, or operational choice is
still unknown.

## 17. Requirement and test traceability

Map design decisions to requirements and planned verification. Every mandatory
requirement should have a design response, and every important design risk
should have a test or review reference.

| Requirement ID | Design section or decision | Test scenario or verification | Gap or note |
| --- | --- | --- | --- |
| [REQ-001] | [Section/decision] | [TST-001 or review] | [None/open gap] |

## 18. Implementation sequence

Provide an ordered implementation plan that respects dependencies and keeps
the repository buildable where practical.

1. [Add or change the foundational boundary]
2. [Add data or migration changes]
3. [Implement service and interface behavior]
4. [Add client, worker, or integration behavior]
5. [Add tests, observability, configuration, and documentation]
6. [Run migration, rollout, and recovery verification]

For each step, identify affected areas, prerequisite decisions, compatibility
concerns, and the verification that should pass before proceeding.

Check planned tests or manual procedures against the design, setup and expected outcomes. For completed work, record actual coverage and gaps.

## 19. Implementation completion checklist

- [ ] All mandatory requirements have a design response and traceability entry.
- [ ] Component responsibilities and boundaries are explicit.
- [ ] Normal, failure, retry, duplicate, cancellation, and recovery flows are
		documented where applicable.
- [ ] Data ownership, invariants, migrations, and rollback limits are defined.
- [ ] Public interfaces include validation, authorization, errors, and
		compatibility behavior.
- [ ] Security, privacy, secret handling, and logging rules are defined.
- [ ] Configuration and environment differences are documented without secrets.
- [ ] Performance, reliability, scalability, and recovery targets are stated
		or recorded as open questions.
- [ ] Observability, deployment, rollout, and operational recovery are covered.
- [ ] Meaningful alternatives and tradeoffs are recorded.
- [ ] Testing-plan scenarios cover the design's important risks.
- [ ] Each scenario links to a test, manual procedure or coverage gap.
- [ ] Open questions have owners and do not silently block implementation.

## Authoring rules for the LLM

When generating a change-specific technical design from this template:

1. Read the requirements, testing plan, repository instructions, and relevant
	implementation before proposing architecture.
2. Start from the smallest existing abstraction that directly controls the
	behavior; reuse established patterns unless a new boundary is justified.
3. Separate verified facts, design decisions, assumptions, recommendations,
	and open questions.
4. Do not invent files, classes, commands, APIs, schemas, dependencies,
	metrics, infrastructure capabilities, or test results.
5. Use the exact requirement IDs, interface names, domain terms, and state names
	already established by the requirements.
6. Describe behavior and contracts before prescribing directory structure or
	implementation details.
7. Make the authoritative owner of each decision explicit, especially for
	identity, authorization, data ownership, validation, and state transitions.
8. Cover failure behavior, timeouts, retries, duplicate requests, concurrency,
	partial completion, recovery, and rollback wherever they can affect users
	or data.
9. Treat migrations and external integrations as compatibility problems, not
	isolated code changes.
10. Use Mermaid only when the diagram is accurate and add prose for invariants
	 and failure paths that the diagram cannot express.
11. Keep examples synthetic. Never include real secrets, tokens, private keys,
	 personal data, or production identifiers.
12. Record tradeoffs instead of presenting one approach as universally best.
13. Make every material open question visible with an owner and impact.
14. Ensure the design is implementable and testable by checking it against the
	 testing plan and traceability matrix.
15. Remove unused sections, placeholders, and template instructions from the
	 final change-specific document while preserving important decisions and
	 unresolved risks.
