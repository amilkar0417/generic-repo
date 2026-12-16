# Business Rules

## Purpose

This folder contains business-level rules that determine system decisions or
outcomes based on product and domain concepts.

## Appropriate Content

Document eligibility, calculation, policy, permission, display, prioritization,
and entity-interaction rules. A rule should ideally be expressible as, “When
condition X is true, the system must behave as Y.”

## Boundaries

Use `../validations/` for low-level validity checks unless they express a
genuine business requirement. Use `../state-transitions/` for lifecycle rules
that depend on both current and next state.

## Navigation

Link each business-rule document here with a short description of the decision
it governs.

## Business Rules

