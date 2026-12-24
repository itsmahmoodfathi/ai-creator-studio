---
name: camera-take-to-video
description: 'Edits one vertical camera take of the creator (phone or camera) into a finished short - keeps the take whole or shortens pauses on request, adds a cold open, captions, the frame-0 cover, b-roll or screen-recording inserts with their sources, and checks it. Use for "I recorded a take", "edit my video", "remove the pauses", "add captions to this clip", "put b-roll over this", or a vertical .mov or .mp4 of someone talking.'
---

# Camera take to short

**First step, always:** find the studio: a folder with `studio/brand.json` (check the current folder before you search elsewhere), or a project file named `My studio.md`. Then read its `studio/SETUP.md` and `../studio-setup/VERSION`.
- **No studio, or it is still an empty template:** do what the person asked with only the facts it needs. Last line of your reply: offer the setup (`../studio-setup/SKILL.md`).
- **`studio/SETUP.md` has the same version:** go on, and do not mention it.
- **`studio/SETUP.md` is missing or has another version:** the studio is valid, only made with another version of this plugin. Go on, and end your reply with the "After an update" part at the bottom of this file.

**Shared tools:** `S` is `../studio-setup/scripts` and the craft notes are in `../studio-setup/references`, both relative to this SKILL.md. Use the full path when you run a command. On Windows, if `python3` is not found, use `py -3` or `python`.

Read AGENTS.md and studio/taste.md first. Copy the take into posts/NNN-slug/media/ (originals are never changed).

## Steps
1. **Inspect**: `ffprobe` the file (size, fps, rotation, HDR). Phone HDR (HLG) clips: convert to SDR before joining several clips, or colours go flat.
2. **Frames**: `python3 S/frames.py media/take.mov out/look --count 8` and LOOK at them: framing, light, skin tone. Never darken the creator's face; if you grade, compare face patches before and after.
3. **Audio**: `python3 S/measure_audio.py media/take.mov`. Keep the voice as recorded unless the creator asks.
4. **Cuts**: the default keeps the take whole. Report pauses and repeated lines (`python3 S/trim_silence.py media/take.mov`); apply only what the creator approves (`--apply`). Start the video 2 frames before the first spoken word.
5. **Cold open** (optional, recommended when a later line is stronger than the first): copy the strongest 2 to 4 seconds to the front, then play the take from its start. It is a copy, never a cut. Offer 2 candidates.
6. **Timing and captions**: `python3 S/transcribe.py media/take.mov words.json --script script.txt`, then `python3 S/captions.py words.json out/`.
7. **B-roll and screen inserts**: stock first (sites whose licence allows commercial use without attribution: read the licence page on first use), the company's own official clip for a product demo, your own screen recording for a tool demo. Record every clip's URL, licence and date in posts/NNN-slug/broll-sources.md. Keep the creator's voice under every insert.
8. **Render**: `python3 S/render_reel.py --video media/take-edit.mov --ass out/captions.ass --cover "<screen hook>" --out out/` (centre-cropped to 9:16).
9. **Check** with the check-render skill, then stop for the creator's watch.

## After an update
Only when the first step found no `studio/SETUP.md`, or another version in it. Do step 1 before you reply, so the person gets one message with their answer first and step 2 under it:
1. Write `studio/SETUP.md` now, without asking (it is this plugin's own note): `# Setup`, then the lines `- Plugin version: ` with the text of `../studio-setup/VERSION`, `- Lives in: ` and `- Updated on: `. If the file exists, change only the version and the date.
2. Add "New in this version:" with at most three lines from `../studio-setup/references/whats-new.md`, and its "Ask:" question if you cannot answer it yourself.
