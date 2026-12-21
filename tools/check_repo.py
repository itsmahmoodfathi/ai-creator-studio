#!/usr/bin/env python3
"""Check that the skills load in every tool, not only in the most forgiving one. Runs in CI.

  - SKILL.md front matter is strict YAML with a name that matches its folder and a description of 1 to 1024
    characters (Codex, Gemini CLI and the skills installer skip a skill that breaks this).
  - No tool-specific path variable in a skill, and every relative path a skill names exists.
  - All manifests and VERSION files carry the same version.
  - Every local link and image in the README files exists.
Needs: pip install pyyaml
"""
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
errors = []


def text(p):
    return p.read_text(encoding="utf-8")


def check_skill(md):
    rel, folder = md.relative_to(ROOT), md.parent
    t = text(md)
    m = re.match(r"^---\n(.*?)\n---\n", t, re.S)
    if not m:
        return errors.append(f"{rel}: no front matter")
    try:
        fm = yaml.safe_load(m.group(1))
    except yaml.YAMLError as e:
        return errors.append(f"{rel}: front matter is not valid YAML: {str(e).splitlines()[0]}")
    name, desc = fm.get("name"), fm.get("description")
    if name != folder.name or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", str(name)) or len(name) > 64:
        errors.append(f"{rel}: name '{name}' must match the folder, in lowercase with hyphens")
    if not isinstance(desc, str) or not 1 <= len(desc) <= 1024:
        errors.append(f"{rel}: description must be 1 to 1024 characters")
    if "CLAUDE_PLUGIN_ROOT" in t:
        errors.append(f"{rel}: uses a Claude-only path variable; use a path relative to SKILL.md")
    for ref in set(re.findall(r"(?:\.\./[a-z0-9-]+/|(?<![\w/.])(?:scripts|references|templates)/)[\w./-]*", t)):
        ref = ref.rstrip(".")
        if not (folder / ref).exists():
            errors.append(f"{rel}: path not found: {ref}")


def check_links(md):
    for ref in re.findall(r"\]\(([^)\s]+)\)|(?:src|srcset|href)=\"([^\"]+)\"", text(md)):
        ref = (ref[0] or ref[1]).split("#")[0]
        if ref and not re.match(r"[a-z]+:", ref) and not (md.parent / ref).exists():
            errors.append(f"{md.relative_to(ROOT)}: broken link {ref}")


def main():
    skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
    for md in skills:
        check_skill(md)
    versions = {}
    for name in (".claude-plugin/plugin.json", "plugin.json", "gemini-extension.json"):
        versions[name] = json.loads(text(ROOT / name))["version"]
    for vf in (ROOT / "skills").glob("*/VERSION"):
        versions[str(vf.relative_to(ROOT))] = text(vf).strip()
    if len(set(versions.values())) != 1:
        errors.append(f"versions differ: {versions}")
    for md in ROOT.glob("*.md"):
        check_links(md)
    for e in errors:
        print("FAIL ", e)
    print(f"{len(skills)} skills checked, {len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
