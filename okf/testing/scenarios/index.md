# Testing Scenarios

## Purpose

This folder contains concrete behaviors, situations, and user flows that should
be tested. Each scenario should state its preconditions, action, and expected
outcome or link to the relevant oracle.

## Sections

- [Happy Path](./happy-path/index.md): Normal, valid, successful usage.
- [Edge](./edge/index.md): Unusual but valid boundary conditions.
- [Failure](./failure/index.md): Operations that cannot complete normally.
- [Regression](./regression/index.md): Previously discovered defects and
	incidents that must not return.

## Boundaries

Keep authoritative product rules in `../../../behaviour/`. Use
`../test-data/` for the data a scenario needs and `../oracles/` for how its
result is judged.
