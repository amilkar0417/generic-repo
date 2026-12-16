# System Behaviour

## Purpose

This folder is the normative part of the OKF. It describes what the system is
expected to do, independent of how that behavior is implemented.

## Use This Folder For

Use this area for decisions, allowed and prohibited actions, valid states,
conditions that must hold, and expected behavior when operations fail. Do not
use it for implementation architecture or test procedures.

## Sections

- [Business Rules](./business-rules/index.md): Business-level rules that
	determine decisions and outcomes.
- [Invariants](./invariants/index.md): Conditions that must always remain true.
- [State Transitions](./state-transitions/index.md): Valid states, transitions,
	prerequisites, and transition side effects.
- [Validations](./validations/index.md): Rules for valid and invalid inputs,
	actions, configurations, and data.
- [Error Behavior](./error-behavior/index.md): Expected behavior when an
	operation cannot complete normally.
