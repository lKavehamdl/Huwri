#!/usr/bin/env python3
"""Validate the Huwri Agent Skills package without third-party dependencies."""
from pathlib import Path
import json, re, subprocess, sys, tempfile

ROOT = Path(__file__).resolve().parents[1]
MODES = ("write", "detect", "edit", "structure", "audit")
errors = []

def require(condition, message):
    if not condition:
        errors.append(message)

# Parse the simple required frontmatter fields without depending on PyYAML.
for mode in MODES:
    skill_dir = ROOT / "skills" / mode
    skill = skill_dir / "SKILL.md"
    require(skill.is_file(), f"missing {skill.relative_to(ROOT)}")
    if not skill.exists():
        continue
    text = skill.read_text(encoding="utf-8")
    require(text.startswith("---\n"), f"{mode}: missing YAML frontmatter")
    end = text.find("\n---\n", 4)
    require(end >= 0, f"{mode}: frontmatter is not closed")
    if end >= 0:
        fm = text[4:end]
        name = re.search(r"^name:\s*([a-z0-9-]+)\s*$", fm, re.M)
        desc = re.search(r"^description:\s*(?:>|\S)", fm, re.M)
        require(bool(name), f"{mode}: missing valid name field")
        if name:
            require(name.group(1) == mode, f"{mode}: frontmatter name does not match folder")
        require(bool(desc), f"{mode}: missing description field")

    required = [
        "shared/HUWRI-CORE.md",
        "shared/avoid-ai-writing/SKILL.md",
        "shared/avoid-ai-writing/references/patterns.md",
        "shared/avoid-ai-writing/scripts/detect.js",
        "shared/avoid-ai-writing/scripts/diff-spans.js",
        "shared/avoid-ai-writing/detector/patterns.js",
        "shared/avoid-ai-writing/detector/validate.js",
        "shared/avoid-ai-writing/LICENSE",
        "shared/avoid-ai-writing/UPSTREAM.md",
    ]
    for rel in required:
        require((skill_dir / rel).is_file(), f"{mode}: missing {rel}")

# All shipped JSON manifests must parse.
for rel in ["plugin.json", ".antigravity-plugin/plugin.json", ".claude-plugin/plugin.json", ".codex-plugin/plugin.json", ".agents/plugins/marketplace.json"]:
    p = ROOT / rel
    require(p.is_file(), f"missing {rel}")
    if p.exists():
        try:
            json.loads(p.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"invalid JSON in {rel}: {exc}")

# Node syntax checks, detector analysis, and preservation-validator smoke test.
node = "node"
try:
    subprocess.run([node, "--version"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
except Exception:
    errors.append("Node.js not found; Node syntax and detector smoke tests were not run")
else:
    for p in (ROOT / "skills").rglob("*.js"):
        r = subprocess.run([node, "--check", str(p)], capture_output=True, text=True)
        if r.returncode:
            errors.append(f"JavaScript syntax error in {p.relative_to(ROOT)}: {r.stderr.strip()}")
    for mode in MODES:
        skill_dir = ROOT / "skills" / mode
        detector = skill_dir / "shared/avoid-ai-writing/scripts/detect.js"
        validator = skill_dir / "shared/avoid-ai-writing/detector/validate.js"
        sample = "A short sample paragraph with concrete details.\n"
        with tempfile.TemporaryDirectory() as td:
            src = Path(td) / "source.md"
            out = Path(td) / "rewritten.md"
            src.write_text(sample, encoding="utf-8")
            out.write_text(sample, encoding="utf-8")
            r = subprocess.run([node, str(detector), "--file", str(src), "--context", "technical", "--source-mode", "rendered-markdown"], capture_output=True, text=True)
            if r.returncode:
                errors.append(f"{mode}: detector smoke test failed: {r.stderr.strip()}")
            else:
                try:
                    json.loads(r.stdout)
                except Exception as exc:
                    errors.append(f"{mode}: detector did not emit valid JSON: {exc}")
            r = subprocess.run([node, str(validator), "--residual-policy", "warn", str(src), str(out)], capture_output=True, text=True)
            if r.returncode:
                errors.append(f"{mode}: preservation validator smoke test failed: {r.stdout.strip()} {r.stderr.strip()}")

if errors:
    print("Huwri package validation: FAILED")
    for e in errors:
        print(f" - {e}")
    sys.exit(1)
print("Huwri package validation: PASS")
print(" - 5 self-contained skills checked")
print(" - plugin manifest JSON checked")
print(" - bundled JavaScript syntax checked")
print(" - detector and preservation validator smoke tests passed for all skills")
