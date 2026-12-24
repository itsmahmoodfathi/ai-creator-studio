#!/usr/bin/env python3
"""Move a set of text files between a folder and one single file, for AI projects that take files and not folders.

  python3 workspace_file.py pack FOLDER FILE.md NAME [NAME ...]   join these files and subfolders into FILE.md
  python3 workspace_file.py unpack FILE.md FOLDER                 write them back; a file that exists is never changed

Only text files up to 300 KB are packed (.md .txt .csv .json); the rest is listed. Standard library only. MIT licence.
"""
import re
import sys
from pathlib import Path

TEXT = {".md", ".txt", ".csv", ".json"}
MARK = "===== FILE: {} ====="
PART = re.compile(r"^===== FILE: (.+?) =====[ \t]*$", re.M)
HEAD = "One file made from a folder. Each part below is a file, at the path in its heading.\n"


def pack(folder, target, names):
    folder, target = Path(folder).expanduser().resolve(), Path(target).expanduser()
    if target.exists() and not target.read_text(encoding="utf-8", errors="replace").startswith(HEAD):
        sys.exit(f"{target} exists and was not made by this script. Choose another name.")
    files, left = [], []
    for name in names:
        p = folder / name
        for f in sorted(p.rglob("*")) if p.is_dir() else [p]:
            rel = f.relative_to(folder)
            if not f.is_file() or any(x.startswith((".", "_to_delete")) for x in rel.parts):
                continue
            (files if f.suffix.lower() in TEXT and f.stat().st_size <= 300_000 else left).append(rel)
    if not files:
        sys.exit(f"nothing to pack in {folder}")
    parts = []
    for rel in files:
        text = (folder / rel).read_text(encoding="utf-8-sig")
        if PART.search(text):
            sys.exit(f"{rel} holds a packed file already")
        parts.append(f"{MARK.format(rel.as_posix())}\n{text.rstrip()}\n")
    target.write_text(HEAD + "\n" + "\n".join(parts), encoding="utf-8")
    print(f"{target}: {len(files)} files")
    for rel in left:
        print(f"  not included: {rel.as_posix()}")


def unpack(source, folder):
    text, folder = Path(source).expanduser().read_text(encoding="utf-8-sig"), Path(folder).expanduser().resolve()
    bits = PART.split(text)[1:]
    if not bits:
        sys.exit(f"{source} has no '===== FILE: ... =====' lines")
    added, kept = 0, []
    for name, body in zip(bits[::2], bits[1::2]):
        dst = (folder / name.strip().replace("\\", "/")).resolve()
        if folder not in dst.parents or dst.suffix.lower() not in TEXT:
            sys.exit(f"refused: {name} is not a text file inside the folder")
        body = body.strip("\r\n") + "\n"
        if dst.exists():
            if dst.read_text(encoding="utf-8-sig").strip() != body.strip():
                kept.append(name)
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(body, encoding="utf-8")
        added += 1
    print(f"{folder}  ({added} files added)")
    for name in kept:
        print(f"  kept yours, the packed one is different: {name}")


def main():
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            s.reconfigure(encoding="utf-8", errors="replace")
    a = sys.argv[1:]
    if len(a) >= 4 and a[0] == "pack":
        pack(a[1], a[2], a[3:])
    elif len(a) == 3 and a[0] == "unpack":
        unpack(a[1], a[2])
    else:
        print(__doc__)
        return 0 if not a or a[0] in ("-h", "--help") else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
