#!/usr/bin/env python3
"""Package each skill as one self-contained zip, for apps that take single skills (claude.ai, ChatGPT)
or for a plain download.

Skills in this repository may use files of a neighbour skill, written as ../<other-skill>/... in SKILL.md.
Inside a zip the neighbour's files are copied to shared/<other-skill>/ and the path is rewritten, so every
zip works on its own.
Usage: python3 tools/package_skills.py [.] [--out dist]
"""
import argparse
import re
import shutil
import tempfile
import zipfile
from pathlib import Path

SKIP = shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store")
NEIGHBOUR = re.compile(r"\.\./([a-z0-9][a-z0-9-]*)/")


def build(skill, skills, out, prefix):
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t) / skill.name
        shutil.copytree(skill, tmp, ignore=SKIP)
        text = (skill / "SKILL.md").read_text(encoding="utf-8")
        for other in sorted(set(NEIGHBOUR.findall(text))):
            if not (skills / other).is_dir():
                raise SystemExit(f"{skill.name}: ../{other}/ does not exist")
            dst = tmp / "shared" / other
            shutil.copytree(skills / other, dst, ignore=SKIP)
            # one SKILL.md per zip: the neighbour's becomes a plain reference file
            (dst / "SKILL.md").rename(dst / "INSTRUCTIONS.md")
            text = text.replace(f"../{other}/SKILL.md", f"shared/{other}/INSTRUCTIONS.md").replace(f"../{other}/", f"shared/{other}/")
        (tmp / "SKILL.md").write_text(text, encoding="utf-8")
        z = out / f"{prefix}-{skill.name}.zip"
        with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
            for f in sorted(tmp.rglob("*")):
                if f.is_file():
                    zf.write(f, f.relative_to(tmp.parent))
    return z


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plugin", nargs="?", default=".")
    ap.add_argument("--out", default="dist")
    a = ap.parse_args()
    plugin, out = Path(a.plugin).resolve(), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    skills = plugin / "skills"
    for skill in sorted(p for p in skills.iterdir() if (p / "SKILL.md").is_file()):
        print(build(skill, skills, out, plugin.name))


if __name__ == "__main__":
    main()
