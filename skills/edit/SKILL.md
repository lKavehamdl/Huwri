---
name: edit
description: >-
  Make minimal, targeted in-place edits to a prose file and verify protected content.
---

# Huwri Edit

Use this command only when the user explicitly asks to edit a named prose file in place. A path mention alone is not authorization.

## Shared rules and tools

Before acting, read these shared files from this skill's directory:

- `shared/HUWRI-CORE.md` — Huwri's complete editorial rules. These govern voice, meaning, factual fidelity, quotations, citations, technical claims, and what counts as a justified edit.
- `shared/avoid-ai-writing/SKILL.md` — detailed detector methodology, severity definitions, protected-content rules, and report formats.
- `shared/avoid-ai-writing/references/patterns.md` — pattern reference when a finding needs deeper review.

The bundled local scripts are under `shared/avoid-ai-writing/`. Run them from this skill's directory with Node.js; do not download dependencies or run npm install. The detector is deterministic and advisory, not proof of authorship. Never promise detector evasion or a particular AI-detector result.

Preserve code, commands, inline code, URLs, paths, identifiers, YAML frontmatter, tables, quotations, citations, and structured data unless the user explicitly authorizes a safe change. Do not invent facts or change the writer's level of certainty.

## Procedure

1. Confirm the target is prose (for example `.md`, `.txt`, or a prose document). Do not edit source code, configuration, generated data, or structured files as prose.
2. Read the current file completely, or in documented chunks if it is large. Identify protected regions before editing.
3. Run a read-only detection pass first where practical. Make minimal, targeted changes only to prose spans with justified findings. Leave already-good paragraphs untouched.
4. Preserve frontmatter, code fences, inline code, commands, paths, tables, quotations, citations, links, identifiers, and data.
5. Re-read the edited file. Compare protected content and verify that no unintended changes or omissions occurred.
6. Use no more than two editing passes.

## Output

Do not return the entire file unless asked. Report the file path, sections reviewed, concise before → after examples, editing passes, checks actually run, protected/intentional findings left in place, and anything not reviewed. If no changes are justified, leave the file untouched.

