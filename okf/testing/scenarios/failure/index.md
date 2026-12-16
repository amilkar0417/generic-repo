# Failure Scenarios

## Purpose

This folder contains scenarios for operations that cannot complete normally.

## Appropriate Content

Document unavailable dependencies, invalid requests, denied permissions,
timeouts, database or API failures, malformed data, missing resources, and
partial-processing failures.

## Boundaries

Each scenario should verify the expected behavior documented in
`../../../behaviour/error-behavior/`. Link to its test data and oracle where
those are maintained separately.

## Navigation

List each failure scenario with a short description of the trigger and the
expected recovery or surfaced error.
