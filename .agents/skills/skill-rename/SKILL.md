---
name: skill-rename
description: Rename an existing agent skill consistently across Codex, Claude, GitHub Copilot, and OpenCode while preserving its implementation and validating provider pointers.
---

# Rename a skill

1. Confirm the old and new names. Check local naming rules, working tree,
   destination collisions and the authoritative skill directory. If multiple
   independent definitions match, resolve ambiguity before editing.
2. Find active provider copies, pointers, configuration and invocation references.
   Preserve historical references, unrelated changes and supporting files.
3. Rename the source directory and update its frontmatter name and live paths.
   Rename existing provider entries following their own layouts. Preserve
   standalone implementations and provider-specific metadata. For mirrors
   using identical frontmatter and a single pointer, copy the updated header
   exactly and point to the new source using the existing path convention.
4. Verify all active references resolve, names and metadata match local rules,
   old operational paths are gone and supporting files remain intact. Review
   the final changes for unrelated edits.
