---
name: long-video-and-clips
description: 'Turns a long 16:9 talking video (8 to 15 minutes, camera or screen) into a YouTube-ready video with captions, chapters and description, plus 2 vertical clips with their own hooks for shorts and reels. Use for "long video", "YouTube video", "make clips from my video", "chapters", "podcast to shorts", or a landscape recording.'
---

# Long video and clips

**First step, always:** find the studio: a folder with `studio/brand.json` (check the current folder before you search elsewhere), or a project file named `My studio.md`. Then read its `studio/SETUP.md` and `../studio-setup/VERSION`.
- **No studio, or it is still an empty template:** do what the person asked with only the facts it needs. Last line of your reply: offer the setup (`../studio-setup/SKILL.md`).
- **`studio/SETUP.md` has the same version:** go on, and do not mention it.
- **`studio/SETUP.md` is missing or has another version:** the studio is valid, only made with another version of this plugin. Go on, and end your reply with the "After an update" part at the bottom of this file.

**Shared tools:** `S` is `../studio-setup/scripts` and the craft notes are in `../studio-setup/references`, both relative to this SKILL.md. Use the full path when you run a command. On Windows, if `python3` is not found, use `py -3` or `python`.

Read AGENTS.md and studio/taste.md first.

## Long video
1. Inspect and look at frames (`python3 S/frames.py media/long.mp4 out/look --every 60`). Measure audio.
2. Transcript: `python3 S/transcribe.py media/long.mp4 words.json` (faster-whisper strongly recommended for long files).
3. Chapters: 4 to 8, at real topic changes, first one at 0:00, titles of 2 to 5 words. Write YouTube chapters (`0:00 Title` lines) into copy.json.
4. Captions: `python3 S/captions.py words.json out/ --size 1920x1080` (upload the srt; burn in only if the creator wants).
5. Render (when graphics or captions are burned in): `python3 S/render_reel.py --video media/long.mp4 --long --ass out/captions.ass --out out/`. A long render is slow: offer a low-resolution check first.
6. Thumbnail: the creator's face plus 2 to 4 words (make-cover skill).

## Clips (2 by default, more only when a moment has its own hook)
1. Find moments that stand alone: a claim plus its proof, a story with a turn, a strong opinion. 30 to 60 s each. List start, end, the hook line and why it works; the creator picks.
2. Cut: `python3 S/cut_clip.py media/long.mp4 12:05 12:52 media/clip1.mp4 --mode crop --x 0.5` (crop around one person) or `--mode blur` (screens, two people).
3. Re-time captions for the clip (transcribe the clip), add a 6-word cover hook and a final line pointing to the full video, render with `render_reel.py --video`.
4. Check every clip with the check-render skill.

## After an update
Only when the first step found no `studio/SETUP.md`, or another version in it. Do step 1 before you reply, so the person gets one message with their answer first and step 2 under it:
1. Write `studio/SETUP.md` now, without asking (it is this plugin's own note): `# Setup`, then the lines `- Plugin version: ` with the text of `../studio-setup/VERSION`, `- Lives in: ` and `- Updated on: `. If the file exists, change only the version and the date.
2. Add "New in this version:" with at most three lines from `../studio-setup/references/whats-new.md`, and its "Ask:" question if you cannot answer it yourself.
