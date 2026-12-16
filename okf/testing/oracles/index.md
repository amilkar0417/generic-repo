# Testing Oracles

## Purpose

This folder explains how a test determines whether an observed result is
correct. An oracle states what outcome should be accepted for a given input and
situation.

## Sections

- [Expected Results](./expected-results/index.md): Explicit deterministic
	outputs and outcomes.
- [Tolerances](./tolerances/index.md): Acceptable variation when exact equality
	is not required.
- [Equivalence Rules](./equivalence-rules/index.md): Different outputs that
	are functionally equivalent.

## Boundaries

Keep test inputs in `../test-data/` and scenarios in `../scenarios/`. Do not
infer correctness only from the application's current behavior.
