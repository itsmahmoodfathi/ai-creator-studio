---
name: voice-to-video
description: 'Turns a recorded voice note or a generated (AI) voice into a finished vertical video with the creator''s brand - word-timed captions, a designed cover on frame 0, the handle, and optional background image or footage - rendered with ffmpeg, then checked. Use for "voice to video", "make a reel from my recording", "I recorded the voice", "turn this audio into a short", or a voice file plus a script in a post folder.'
---

# Voice to video

**First step, always:** find the studio: a folder with `studio/brand.json` (check the current folder before you search elsewhere), or a project file named `My studio.md`. Then read its `studio/SETUP.md` and `../studio-setup/VERSION`.
- **No studio, or it is still an empty template:** do what the person asked with only the facts it needs. Last line of your reply: offer the setup (`../studio-setup/SKILL.md`).
- **`studio/SETUP.md` has the same version:** go on, and do not mention it.
- **`studio/SETUP.md` is missing or has another version:** the studio is valid, only made with another version of this plugin. Go on, and end your reply with the "After an update" part at the bottom of this file.

**Shared tools:** `S` is `../studio-setup/scripts` and the craft notes are in `../studio-setup/references`, both relative to this SKILL.md. Use the full path when you run a command. On Windows, if `python3` is not found, use `py -3` or `python`.

Read the creator's AGENTS.md and studio/taste.md first.
Needs an approved script.txt (plan-post skill) and the voice file in posts/NNN-slug/media/.

## Steps
1. **Measure the voice**: `python3 S/measure_audio.py media/voice.*`. Report loudness and true peak in one line.
   - A recorded human voice stays as recorded by default (no levelling, EQ or noise removal) unless the creator asks; it is their sound.
   - A generated voice is levelled: `python3 S/level_audio.py media/voice.wav media/voice-14.wav --lufs -14 --tp -1`.
2. **Pauses**: report only (`python3 S/trim_silence.py media/voice.wav`). Shorten pauses only if the creator asks; list them first.
3. **Timing**: `python3 S/transcribe.py media/voice.wav words.json --script script.txt`
   - With faster-whisper or openai-whisper installed it uses real word timing and keeps the words from the script (dialect and technical terms are never rewritten).
   - Without them it spreads the script over the detected speech (good for line captions). Offer to install faster-whisper (free, MIT) when word timing matters.
   - Compare what was said with the script; captions follow what was actually said.
4. **Captions**: `python3 S/captions.py words.json out/` (srt for platforms, ass to burn in). Mode: `highlight` (spoken word coloured, left-to-right languages), `card` (default for Arabic and other right-to-left text), `word` (one big word at a time).
5. **Cover and render**: write the frame-0 screen hook (6 words or fewer) and render:
   `python3 S/render_reel.py --audio media/voice-14.wav --ass out/captions.ass --cover "<screen hook>" --handle --out out/`
   Optional `--background media/bg.jpg` or a looping clip. Each run makes out/vNNN/ with final.mp4 and thumbnail-frame0.png.
6. **Richer motion (optional)**: for animated scenes, charts and kinetic text, build a Remotion composition (if the Remotion skills are installed) using the same brand.json values, then mux the voice. Keep one visual style from start to end; every movement must reveal, mark a change, focus attention or connect beats.
7. **Check**: run the check-render skill (frames, audio, final check, safe zones). Fix at most two rounds, then show the creator.
8. **Stop** for the creator's full watch and listen. The posting-pack skill comes after their yes.

## After an update
Only when the first step found no `studio/SETUP.md`, or another version in it. Do step 1 before you reply, so the person gets one message with their answer first and step 2 under it:
1. Write `studio/SETUP.md` now, without asking (it is this plugin's own note): `# Setup`, then the lines `- Plugin version: ` with the text of `../studio-setup/VERSION`, `- Lives in: ` and `- Updated on: `. If the file exists, change only the version and the date.
2. Add "New in this version:" with at most three lines from `../studio-setup/references/whats-new.md`, and its "Ask:" question if you cannot answer it yourself.
