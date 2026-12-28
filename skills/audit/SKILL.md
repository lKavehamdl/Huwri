---
name: audit
description: >-
  Run a comprehensive read-only Huwri editorial and AI-pattern audit.
---

# Huwri Audit

Use this command for a comprehensive review when the user asks for an audit without specifying a rewrite. This command is read-only. A bare "audit" means detect plus editorial-quality review, not structure-only and not rewrite.

## Shared rules and tools

Before acting, read these shared files from this skill's directory:

- `shared/HUWRI-CORE.md` — Huwri's complete editorial rules. These govern voice, meaning, factual fidelity, quotations, citations, technical claims, and what counts as a justified edit.
- `shared/avoid-ai-writing/SKILL.md` — detailed detector methodology, severity definitions, protected-content rules, and report formats.
- `shared/avoid-ai-writing/references/patterns.md` — pattern reference when a finding needs deeper review.

The bundled local scripts are under `shared/avoid-ai-writing/`. Run them from this skill's directory with Node.js; do not download dependencies or run npm install. The detector is deterministic and advisory, not proof of authorship. Never promise detector evasion or a particular AI-detector result.

Preserve code, commands, inline code, URLs, paths, identifiers, YAML frontmatter, tables, quotations, citations, and structured data unless the user explicitly authorizes a safe change. Do not invent facts or change the writer's level of certainty.

## Procedure

1. Read the complete text and determine audience, genre, purpose, and context.
2. Run the bundled deterministic detector when available. Use the most appropriate context: `general`, `technical`, `marketing`, or `personal`.
3. Review the detector output against Huwri's complete editorial rules and the detailed pattern reference. Assess voice, specificity, clarity, rhythm, factual precision, structure, unnecessary repetition, inflated claims, stock transitions, and chatbot residue.
4. Separate actual writing problems from deliberate choices and weak detector matches. Do not claim that a detector can establish authorship.
5. Do not change the text, run quote normalization, or modify any file.

## Output

Return:
- **P0 — Must fix:** credibility, factual, or serious clarity problems.
- **P1 — Strong candidates:** conspicuous formulaic or AI-associated patterns.
- **P2 — Optional polish:** weaker style or flow improvements.
- **What to keep:** effective, intentional, or voice-defining choices.
- **Overall assessment:** concise editorial judgment and whether any change is genuinely necessary.
- **Verification:** detector execution status, context, and limitations.

Quote only the relevant excerpts. If the text is already effective, say so plainly. Do not manufacture findings to fill categories.

