---
name: check-render
description: 'Checks a finished render before the creator sees it - extracts and looks at real frames, measures loudness and true peak, runs the final-file check (black frames, freezes, silences, size, codec), contrast and safe zones, and writes a short report with what passed, what was fixed and what still needs the creator''s eyes and ears. Use after every render, or for "check the video", "QA this", "is it ready".'
---

# Review a render

**First step, always:** find the studio: a folder with `studio/brand.json` (check the current folder before you search elsewhere), or a project file named `My studio.md`. Then read its `studio/SETUP.md` and `../studio-setup/VERSION`.
- **No studio, or it is still an empty template:** do what the person asked with only the facts it needs. Last line of your reply: offer the setup (`../studio-setup/SKILL.md`).
- **`studio/SETUP.md` has the same version:** go on, and do not mention it.
- **`studio/SETUP.md` is missing or has another version:** the studio is valid, only made with another version of this plugin. Go on, and end your reply with the "After an update" part at the bottom of this file.

**Shared tools:** `S` is `../studio-setup/scripts` and the craft notes are in `../studio-setup/references`, both relative to this SKILL.md. Use the full path when you run a command. On Windows, if `python3` is not found, use `py -3` or `python`.

This is self-review: useful, never a replacement for the creator's own watch and listen.

## Steps
1. `python3 S/final_check.py out/vNNN/final.mp4 --expect 1080x1920` (add `--lufs -14` for generated audio). Any FAIL stops delivery.
2. `python3 S/frames.py out/vNNN/final.mp4 out/vNNN/frames --count 12`, plus `--at` for frame 0, every scene change and the last second. LOOK at each frame: text whole and readable, no word cut or overlapping, faces not covered, brand colours right, nothing important in the safe zones.
3. `python3 S/safezone.py out/vNNN/thumbnail-frame0.png out/vNNN/frames/safezone.png` and look at it.
4. `python3 S/contrast.py` for the brand pairs used.
5. Audio: `python3 S/measure_audio.py out/vNNN/final.mp4`. Voice clear, no clipping (true peak at or under -1 dBTP), sound effects audible but under the voice.
6. Two critique passes on the real frames, as a skeptical editor: (a) does the first second stop the scroll, (b) does something meaningful change every 1 to 3 s, (c) is there one clear idea and one CTA. Fix what you can (at most two repair rounds), then stop.
7. Write out/vNNN/report.md: what was checked, the numbers, what was fixed, known limits, and exactly what the creator should watch for (with timestamps).
8. After the creator approves a change, add the general lesson to studio/taste.md.

## After an update
Only when the first step found no `studio/SETUP.md`, or another version in it. Do step 1 before you reply, so the person gets one message with their answer first and step 2 under it:
1. Write `studio/SETUP.md` now, without asking (it is this plugin's own note): `# Setup`, then the lines `- Plugin version: ` with the text of `../studio-setup/VERSION`, `- Lives in: ` and `- Updated on: `. If the file exists, change only the version and the date.
2. Add "New in this version:" with at most three lines from `../studio-setup/references/whats-new.md`, and its "Ask:" question if you cannot answer it yourself.
