# Contributing

1. Keep kits generic: no personal names, handles, brand colours, fonts, photos or media. Examples use neutral sample values.
2. Skills: one folder per skill with a `SKILL.md` (name and a description that says when to use it). Keep it short and point to `references/` for depth.
3. Scripts: Python standard library plus ffmpeg. Optional extras must degrade gracefully with a one-line install hint.
4. Add or update a smoke test in `tests/run_tests.py` using synthetic media only.
5. Run before every pull request:
   ```bash
   python3 tools/privacy_check.py
   python3 tools/check_repo.py   # needs: pip install pyyaml
   claude plugin validate .
   python3 tests/run_tests.py
   ```
6. Releases: `python3 tools/release.py patch|minor|major "what changed"`, then push to main; the release is published by itself. Users receive an update only when the version changes.
