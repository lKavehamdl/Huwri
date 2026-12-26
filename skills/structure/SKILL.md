---
name: structure
description: >-
  Audit the order, argument, and development of a piece without rewriting it.
---

# Huwri Structure

Use this command only when the user asks to inspect structure, outline, argument flow, narrative beats, or organization. It is read-only and never authorizes rewriting.

## Shared rules and tools

Before acting, read these shared files from this skill's directory:

- `shared/HUWRI-CORE.md` — Huwri's complete editorial rules. These govern voice, meaning, factual fidelity, quotations, citations, technical claims, and what counts as a justified edit.
- `shared/avoid-ai-writing/SKILL.md` — detailed detector methodology, severity definitions, protected-content rules, and report formats.
- `shared/avoid-ai-writing/references/patterns.md` — pattern reference when a finding needs deeper review.

The bundled local scripts are under `shared/avoid-ai-writing/`. Run them from this skill's directory with Node.js; do not download dependencies or run npm install. The detector is deterministic and advisory, not proof of authorship. Never promise detector evasion or a particular AI-detector result.

Preserve code, commands, inline code, URLs, paths, identifiers, YAML frontmatter, tables, quotations, citations, and structured data unless the user explicitly authorizes a safe change. Do not invent facts or change the writer's level of certainty.

## Procedure

Read the complete piece and map its argumentative or narrative beats in their existing order. Then assess:

1. **Beat order:** does each move follow from the previous one, or does the piece jump, repeat, or bury its point?
2. **Thesis placement and repetition:** is the central claim clear, and is it stated too early, too late, or too often?
3. **Thread resolution:** are questions, examples, claims, and themes introduced and then resolved or deliberately left open?
4. **Tangents:** does each section serve the main purpose?
5. **Named versus vague references:** are important people, systems, studies, mechanisms, and events identified clearly?

## Output

Return three sections: **Skeleton**, **Findings**, and **Assessment**. Number the beats in their current order. Mark each finding as a clear problem or a judgment call. Give no numerical score, do not rewrite, and do not silently rearrange the piece.

