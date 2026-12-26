---
name: detect
description: >-
  Run a read-only AI-writing pattern and prose-quality assessment. Never rewrite the text.
---

# Huwri Detect

Use this command for read-only detection: scan, flag, identify AI-writing patterns, or assess what sounds formulaic. Do not rewrite, normalize, or edit the supplied text.

## Shared rules and tools

Before acting, read these shared files from this skill's directory:

- `shared/HUWRI-CORE.md` — Huwri's complete editorial rules. These govern voice, meaning, factual fidelity, quotations, citations, technical claims, and what counts as a justified edit.
- `shared/avoid-ai-writing/SKILL.md` — detailed detector methodology, severity definitions, protected-content rules, and report formats.
- `shared/avoid-ai-writing/references/patterns.md` — pattern reference when a finding needs deeper review.

The bundled local scripts are under `shared/avoid-ai-writing/`. Run them from this skill's directory with Node.js; do not download dependencies or run npm install. The detector is deterministic and advisory, not proof of authorship. Never promise detector evasion or a particular AI-detector result.

Preserve code, commands, inline code, URLs, paths, identifiers, YAML frontmatter, tables, quotations, citations, and structured data unless the user explicitly authorizes a safe change. Do not invent facts or change the writer's level of certainty.

## Procedure

1. Read the full input and identify genre and context. Use the relevant detector context (`general`, `technical`, `marketing`, or `personal`) when running the bundled detector.
2. Run the deterministic detector when Node.js is available:
   Save the supplied text to a temporary UTF-8 file and run:
   `node shared/avoid-ai-writing/scripts/detect.js --file <input-file> --context <general|technical|marketing|personal> --source-mode rendered-markdown`
   Choose `--source-mode plain` for plain text. This command is read-only. The separate preservation validator is for comparing an original and rewritten file: `node shared/avoid-ai-writing/detector/validate.js --residual-policy warn <original-file> <rewritten-file>`. Do not run that validator without both paths.
3. Inspect each candidate in context using the Huwri rules and the detailed Avoid AI Writing reference. Do not treat isolated weak matches as findings when a cluster or density threshold is required.
4. Distinguish clear writing problems from intentional stylistic choices and detector false positives.

## Output

Return:
- **Issues found**, grouped by severity (P0, P1, P2), with short quoted excerpts and explanations.
- **Assessment**, identifying clear problems, context-dependent choices, and items that should remain.
- **Verification**, stating whether the bundled detector ran, its context, and any limitations.

Keep clarity or wordiness suggestions separate from stronger AI-pattern signals. If no meaningful issues are found, say so. Do not rewrite any passage.

