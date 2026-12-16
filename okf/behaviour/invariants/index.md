# Invariants

## Purpose

This folder contains conditions that must always remain true across every valid
workflow, state, and implementation path.

## Appropriate Content

Document consistency requirements such as stable identifiers, exclusive states,
ownership constraints, snapshot boundaries, and calculations that must always
equal their component values.

## Boundaries

An invariant describes an impossible or inconsistent state when violated. Use
`../business-rules/` for ordinary product decisions and
`../../testing/oracles/` for the way tests verify these conditions.

## Navigation

List each invariant document here with a short description of the consistency
condition it protects.
