#!/usr/bin/env python3
"""Cut a release: bump the version in every manifest (people only get updates when it changes) and add a
CHANGELOG heading. Then commit and push to main; the release workflow publishes the release with the zips.
Usage: python3 tools/release.py patch|minor|major "One line on what changed"
"""
import json
import sys
from datetime import date
from pathlib import Path

MANIFESTS = [Path(".claude-plugin/plugin.json"), Path("plugin.json"), Path("gemini-extension.json")]


def bump(version, part):
    major, minor, patch = (int(x) for x in version.split("."))
    return {"major": f"{major + 1}.0.0", "minor": f"{major}.{minor + 1}.0", "patch": f"{major}.{minor}.{patch + 1}"}[part]


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("patch", "minor", "major"):
        sys.exit(__doc__)
    part, note = sys.argv[1:]
    new = bump(json.loads(MANIFESTS[0].read_text(encoding="utf-8"))["version"], part)
    for mf in MANIFESTS:
        data = json.loads(mf.read_text(encoding="utf-8"))
        data["version"] = new
        mf.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for vf in Path("skills").glob("*/VERSION"):
        vf.write_text(new + "\n", encoding="utf-8")
    cl = Path("CHANGELOG.md")
    head, _, rest = cl.read_text(encoding="utf-8").partition("\n")
    cl.write_text(f"{head}\n\n## {new} ({date.today()})\n- {note}\n{rest}", encoding="utf-8")
    print(f"{new}. Next: commit and push to main. The release workflow publishes v{new} with the zips.")


if __name__ == "__main__":
    main()
