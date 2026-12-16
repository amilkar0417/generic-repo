# OKF File System Index

## Purpose

This file is the entry point for the Open Knowledge Format (OKF) file system.
Start here when you need durable knowledge about how the system is built, what
it should do, how it is tested, or how its data is stored and queried.

## How to Navigate

Read the short descriptions below and open only the areas that are relevant to
the current task. Each folder has its own `index.md` with links to its direct
children. This progressive-loading approach keeps the initial context small
while making deeper knowledge discoverable when it is needed.

All OKF documents should use clear, complete sentences so that both people and
LLM agents can read and edit them.

## Top-Level Areas

- [System](./system/index.md): This area explains how the system is built and
	how its parts work together.
- [Behaviour](./behaviour/index.md): This area defines what the system is
	expected to do.
- [Testing](./testing/index.md): This area explains how correctness should be
	verified.
- [Tables](./tables/index.md): This area documents the physical database
	structure.
- [Queries](./queries/index.md): This area contains reusable queries for
	retrieving, investigating, and validating data.
- [Development](./development/index.md): This area documents repository
	development governance, including shared agent guidance and naming
	conventions.

## Agent Instructions

- [How to Determine Good OKFs](./agent_instructions/how_to_determine_good_okf.md)
  explains which information belongs in the knowledge base.
- [How to Document an OKF](./agent_instructions/how_to_document_an_okf.md)
  describes the format and review requirements for knowledge files.

## Maintenance

Add a link and a short description here whenever a new top-level area is
created. Keep authoritative information in the area that best matches the
question it answers, and link to related information instead of duplicating
entire explanations.
