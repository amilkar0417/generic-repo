# Testing Data

## Purpose

This folder contains knowledge and resources describing the data required to
execute tests. It does not define what the correct result should be.

## Sections

- [Fixtures](./fixtures/index.md): Stable, predefined datasets and records.
- [Synthetic](./synthetic/index.md): Artificial data, generators, and
	combination rules.
- [Known Special Cases](./known-special-cases/index.md): Specific unusual
	records or datasets retained because they expose important behavior.

## Boundaries

Expected outcomes belong in `../oracles/`. Scenarios that consume this data
belong in `../scenarios/`.
