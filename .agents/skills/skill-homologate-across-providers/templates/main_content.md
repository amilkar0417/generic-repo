
# Homologate skills

Agent skills use the same basic structure across these providers: one folder
per skill containing a `SKILL.md` file with YAML frontmatter. The frontmatter
must include `name` and `description`; the Markdown body contains the
instructions. Supporting `scripts/`, `references/`, and `assets/` folders are
optional and stay beside `SKILL.md`.

## Provider-specific repository paths

Use the following repository paths for a skill named `<skill-name>`:

| Provider | Expected repository path |
|---|---|
| Codex | `.agents/skills/<skill-name>/SKILL.md` |
| GitHub Copilot | `.github/skills/<skill-name>/SKILL.md` |
| OpenCode | `.opencode/skills/<skill-name>/SKILL.md` |
| Claude | `.claude/skills/<skill-name>/SKILL.md` |

GitHub Copilot also recognizes `.claude/skills` and `.agents/skills` as
project compatibility locations. OpenCode likewise recognizes `.claude/skills`
and `.agents/skills` in addition to its preferred `.opencode/skills` location.

Claude and Codex should use their native paths when provider-specific
discovery is required. When a shared compatibility path is sufficient,
`.agents/skills/<skill-name>/SKILL.md` is the common choice for Codex,
GitHub Copilot, and OpenCode.

## Skill format

```markdown
---
name: <skill-name>
description: Explain what the skill does and when it should be used.
---

Instructions for the agent.
```

Keep the skill instructions provider-neutral unless a provider-specific
command, tool, or discovery behavior is required.

## Homologation workflow

1. Identify the canonical skill root and intended providers from the request,
   project configuration and existing skills. The paths above are examples.
   Resolve ambiguous sources before editing. Skip unused providers.
2. Inspect each source skill and supporting files. Report missing or invalid
   definitions. Preserve the source and any provider-specific customizations.
3. Create missing entries for targeted providers. Follow their existing format.
   For pointer files, copy source frontmatter exactly and use only the actual
   repository-relative source path as the body. For standalone copies, align
   instructions and required resources while preserving provider adaptations.
   Shared discovery needs no duplicate files.
4. Verify names, metadata, pointer targets and resource links for each target.
   Report changes, conflicts and unresolved differences.
