#!/usr/bin/env python3
"""Create the creator's studio folder, on any system. Never overwrites a file that exists.

Usage: python3 new_studio.py [FOLDER]     (default: my-studio in the home folder)
Prints the folder it used. If FOLDER already is a studio, it only adds the files that are missing.
"""
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import TEMPLATES, die  # noqa: E402

GEMINI = '{\n  "context": {"fileName": ["AGENTS.md", "GEMINI.md"]}\n}\n'


def main():
    if len(sys.argv) > 2 or "-h" in sys.argv or "--help" in sys.argv:
        print(__doc__)
        return
    folder = Path(sys.argv[1] if len(sys.argv) == 2 else Path.home() / "my-studio").expanduser().resolve()
    if folder.is_file():
        die(f"{folder} is a file, not a folder")
    src, added = TEMPLATES / "project", 0
    for f in sorted(p for p in src.rglob("*") if p.is_file()):
        dst = folder / f.relative_to(src)
        if not dst.exists():
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(f, dst)
            added += 1
    settings = folder / ".gemini" / "settings.json"  # Gemini CLI reads AGENTS.md only when told to
    if not settings.exists():
        settings.parent.mkdir(parents=True, exist_ok=True)
        settings.write_text(GEMINI, encoding="utf-8")
        added += 1
    (folder / "posts").mkdir(exist_ok=True)
    print(f"{folder}  ({added} files added)")


if __name__ == "__main__":
    main()
