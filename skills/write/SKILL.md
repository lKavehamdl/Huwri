---
name: write
description: >-
  Rewrite or draft prose using Huwri's voice-preserving editorial rules.
---

# Huwri Write

Use this command for drafting, rewriting, or humanizing prose. Natural-language requests can specify audience, genre, tone, length, and constraints.

## Shared rules and tools

Before acting, read these shared files from this skill's directory:

- `shared/HUWRI-CORE.md` — Huwri's complete editorial rules. These govern voice, meaning, factual fidelity, quotations, citations, technical claims, and what counts as a justified edit.
- `shared/avoid-ai-writing/SKILL.md` — detailed detector methodology, severity definitions, protected-content rules, and report formats.
- `shared/avoid-ai-writing/references/patterns.md` — pattern reference when a finding needs deeper review.

The bundled local scripts are under `shared/avoid-ai-writing/`. Run them from this skill's directory with Node.js; do not download dependencies or run npm install. The detector is deterministic and advisory, not proof of authorship. Never promise detector evasion or a particular AI-detector result.

Preserve code, commands, inline code, URLs, paths, identifiers, YAML frontmatter, tables, quotations, citations, and structured data unless the user explicitly authorizes a safe change. Do not invent facts or change the writer's level of certainty.

## Procedure

1. Read the complete input and identify its purpose, reader, genre, voice, and factual boundaries.
2. Follow the complete Huwri core rules. Audit for applicable AI-writing patterns, but treat pattern matches as candidates rather than proof.
3. Make only justified edits. Preserve the writer's point, structure where appropriate, voice, evidence, technical meaning, quotations, citations, and certainty.
4. Read the result aloud mentally for rhythm and specificity. Remove artificial drama, generic transitions, inflated claims, and formulaic wording only where they actually weaken the passage.
5. Compare against the source for omissions, altered claims, changed numbers, lost qualifiers, and accidental edits to protected content.
6. Use no more than two editing passes: initial rewrite and one corrective pass if needed.

## Output

Return the complete final text once. If asked to show changes, add a short useful summary. State whether a separate detector actually ran; never describe a model-only review as mechanical verification. If no edit is justified, return the original unchanged.

This command rewrites. For a read-only scan, use `detect` or `audit`; for in-place file changes, use `edit`; for argument order only, use `structure`.

