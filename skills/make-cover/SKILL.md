---
name: make-cover
description: 'Makes covers and thumbnails - the designed first frame of a video exported as a lossless image, YouTube thumbnails (face plus 2 to 4 words), and prompts for an AI image tool when the creator wants one. Use for "thumbnail", "cover", "first frame", "YouTube thumbnail", "make the cover pop".'
---

# Covers and thumbnails

**First use, or after an update:** look for `studio/SETUP.md` in the studio folder (in an AI project it is a part of the one packed file). If it is missing, or its plugin version is not the one in `../studio-setup/VERSION`, follow `../studio-setup/references/guided-setup.md`. It is short, and a request the person already made comes first. Then continue here.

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
