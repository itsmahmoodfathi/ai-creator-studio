---
name: make-cover
description: 'Makes covers and thumbnails - the designed first frame of a video exported as a lossless image, YouTube thumbnails (face plus 2 to 4 words), and prompts for an AI image tool when the creator wants one. Use for "thumbnail", "cover", "first frame", "YouTube thumbnail", "make the cover pop".'
---

# Covers and thumbnails

**First step, always:** find the studio: a folder with `studio/brand.json` (check the current folder before you search elsewhere), or a project file named `My studio.md`. Then read its `studio/SETUP.md` and `../studio-setup/VERSION`.
- **No studio, or it is still an empty template:** do what the person asked with only the facts it needs. Last line of your reply: offer the setup (`../studio-setup/SKILL.md`).
- **`studio/SETUP.md` has the same version:** go on, and do not mention it.
- **`studio/SETUP.md` is missing or has another version:** the studio is valid, only made with another version of this plugin. Go on, and end your reply with the "After an update" part at the bottom of this file.

**Shared tools:** `S` is `../studio-setup/scripts` and the craft notes are in `../studio-setup/references`, both relative to this SKILL.md. Use the full path when you run a command. On Windows, if `python3` is not found, use `py -3` or `python`.


## Video cover (shorts and reels)
- The cover is frame 0 of the video, designed inside the opening scene; no extra frame is added before it. render_reel.py saves it as out/vNNN/thumbnail-frame0.png.
- Screen hook: 6 words or fewer, the number if there is one, different from the first spoken line.
- Check it at phone size (scale the PNG to 360 px wide and look) and against the safe zones (`S/safezone.py`).
- Upload: most platforms let you pick a frame or upload a cover; check each platform's current help page when you build the pack.

## YouTube thumbnail (long videos)
- The creator's face with a clear expression plus 2 to 4 words; one focal point; high contrast; readable at 160 px wide.
- Face source: a frame from their video (`S/frames.py media/long.mp4 out/faces --every 5`, pick a good expression) or a photo they provide. Never invent or alter their face.
- Build it as an HTML page with brand CSS variables, or in their design tool; export 1280x720 PNG.

## AI image prompt (optional)
When the creator wants an AI-made thumbnail, write the prompt in English: subject, expression, composition (rule of thirds, face on one side, empty side for the words), lighting, background, colours from brand.json, "no text" (add the words yourself afterwards). They generate it in their own account. Keep a note that it is AI-made for the platform label.

## After an update
Only when the first step found no `studio/SETUP.md`, or another version in it. Do step 1 before you reply, so the person gets one message with their answer first and step 2 under it:
1. Write `studio/SETUP.md` now, without asking (it is this plugin's own note): `# Setup`, then the lines `- Plugin version: ` with the text of `../studio-setup/VERSION`, `- Lives in: ` and `- Updated on: `. If the file exists, change only the version and the date.
2. Add "New in this version:" with at most three lines from `../studio-setup/references/whats-new.md`, and its "Ask:" question if you cannot answer it yourself.
