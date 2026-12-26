# Huwri 9.0.0 — Universal Agent Skills Package

Huwri is a writing and editorial toolkit built around five separate skills. Each skill is **self-contained**: its Huwri rules, upstream reference catalog, detector, and helper scripts are included inside that skill folder. Install one skill or all five without relying on files elsewhere in this repository.

## Skills

| Skill | What it does | Changes the source? |
|---|---|---:|
| `write` | Drafts or rewrites prose while preserving meaning and the writer's voice. | Returns a rewritten draft; does not silently edit a file. |
| `detect` | Reviews AI-associated patterns and prose quality. | No — read-only. |
| `edit` | Makes minimal, targeted in-place edits to an explicitly named prose file. | Yes — only when explicitly requested. |
| `structure` | Reviews order, argument flow, repetition, and organization. | No — read-only. |
| `audit` | Combines editorial review with the pattern scan. | No — read-only. |

## Install on Agent Skills-compatible harnesses

The simplest cross-harness installer is the Vercel Skills CLI. It detects supported agents or lets you select a target, then copies the selected skill folders into the correct location for that agent.

```bash
npx skills add lKavehamdl/huwri
```

Replace `lKavehamdl` with the GitHub account or organization where you publish this repository. Select all five skills and the agent(s) you use in the installer.

You can also use GitHub CLI's skill installer:

```bash
gh skill install lKavehamdl/huwri
```

It supports agent-specific installation with `--agent` and project/global scope options; consult `gh skill install --help` for the supported agent identifiers in your installed GitHub CLI version.

The Agent Skills format is supported by a broad and growing set of tools, including Claude Code, Codex, Cursor, Gemini CLI, Antigravity, GitHub Copilot, OpenCode, Cline, Windsurf, Roo Code, OpenHands, and others. Exact discovery paths, command syntax, and optional feature support vary by harness. No single package can guarantee compatibility with every current or future AI product; the portable skills work in hosts that implement the Agent Skills format.

## Native plugin layouts

This repository also includes provider manifests for hosts that support plugin installation:

- **Antigravity:** `.antigravity-plugin/plugin.json`
- **Claude Code:** `.claude-plugin/plugin.json`
- **Codex / Agent Plugins:** root `plugin.json` and `.codex-plugin/plugin.json` compatibility manifest

### Antigravity

```bash
agy plugin validate .
agy plugin install https://github.com/lKavehamdl/huwri
```

### Claude Code (local checkout)

```bash
claude --plugin-dir /path/to/huwri
```

### Codex / ChatGPT desktop local marketplace

When the repository is cloned into a workspace, Codex/ChatGPT desktop can use the included `.agents/plugins/marketplace.json` as a repository-local marketplace. Add the repository as a marketplace using the Codex plugin marketplace command, then install `huwri` from that marketplace. See the [Codex plugin documentation](https://developers.openai.com/plugins/build/plugins) for the exact commands supported by your installed client version.

For other harnesses, use the Agent Skills installer above or copy the individual skill folder into that harness's documented skills directory.

## How invocation works

The five skill names are `write`, `detect`, `edit`, `structure`, and `audit`. Hosts expose skills using their own conventions: a namespaced slash command may look like `/huwri:write`, while other hosts may show `/write`, `$write`, a skill picker, or automatic skill selection. The underlying skill names and behaviors are the same; slash-command syntax is not universal.

## Requirements and behavior

- **No npm install or network access is required at runtime.** The bundled scripts use Node.js directly.
- Node.js is needed only for the deterministic detector and mechanical verification scripts. Without Node.js, the language model can still perform the editorial workflow but must disclose that the deterministic detector did not run.
- The detector is advisory, not proof of authorship. Do not use its findings as the sole basis for academic, hiring, disciplinary, or other consequential decisions.
- The scripts do not promise to bypass or pass external AI detectors.
- The detector and reference material are bundled from [Conor Bronsdon's `avoid-ai-writing`](https://github.com/conorbronsdon/avoid-ai-writing), under its MIT license. Attribution and the license are included beside each copy.

## Repository layout

```text
huwri/
├── plugin.json                  # Portable Agent Plugins manifest
├── .antigravity-plugin/         # Antigravity plugin manifest
├── .claude-plugin/              # Claude Code plugin manifest
├── .codex-plugin/               # Codex compatibility manifest
├── .agents/plugins/             # Codex/ChatGPT local marketplace metadata
├── skills/
│   ├── write/                   # Self-contained skill bundle
│   ├── detect/
│   ├── edit/
│   ├── structure/
│   └── audit/
├── LICENSE
└── THIRD-PARTY-NOTICES.md
```

## Validation

Run the package checks locally:

```bash
python3 scripts/validate-package.py
```

The check validates manifest JSON, skill metadata and required bundled files, then checks the JavaScript syntax and smoke-tests the detector and preservation validator. The GitHub Actions workflow runs the same checks on pushes and pull requests.

## License

Huwri's own package files are licensed under MIT; see [`LICENSE`](LICENSE). The copied `avoid-ai-writing` component remains separately attributed and is accompanied by its upstream MIT license in each skill folder; see [`THIRD-PARTY-NOTICES.md`](THIRD-PARTY-NOTICES.md).
