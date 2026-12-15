#!/usr/bin/env python3
"""Cut a release: bump the plugin's version (users only receive updates when it changes) and add a
CHANGELOG heading. Then commit and push to main; the release workflow publishes the GitHub release with the zips.
Usage: python3 tools/release.py patch|minor|major "One line on what changed"
"""
import json
import sys
from datetime import date
from pathlib import Path


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    part, note = sys.argv[1], sys.argv[2]
    mf = Path(".claude-plugin/plugin.json")
    data = json.loads(mf.read_text())
    major, minor, patch = (int(x) for x in data["version"].split("."))
    if part == "major":
        major, minor, patch = major + 1, 0, 0
    elif part == "minor":
        minor, patch = minor + 1, 0
    else:
        patch += 1
    data["version"] = f"{major}.{minor}.{patch}"
    mf.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    cl = Path("CHANGELOG.md")
    old = cl.read_text() if cl.exists() else "# Changelog\n"
    head, _, rest = old.partition("\n")
    cl.write_text(f"{head}\n\n## {data['version']} ({date.today()})\n- {note}\n{rest}")
    print(f"{data['name']} {data['version']}. Next: git commit -am 'Release {data['version']}' && git push. The release workflow publishes v{data['version']} with the zips.")


if __name__ == "__main__":
    main()
