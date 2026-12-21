---
name: studio-setup
description: 'Sets up a creator''s studio folder the first time, or checks it later. Interviews the creator in a few short questions, writes AGENTS.md, CLAUDE.md, HANDOFF.md and studio/ (brand kit, voice, content system, taste), checks the tools on this computer and whether a plugin update is out. Use for "set up my studio", "start", "onboard me", "change my brand colours", "is everything installed", or when another skill finds no studio/brand.json.'
---

# Set up the studio

Tools: `S` is the `scripts/` folder next to this SKILL.md. Use the full path when you run a command. On Windows, if `python3` is not found, use `py -3` or `python`. If Python itself is missing, say so in one line and offer the install (python.org/downloads); planning, scripts and post text work without it.

The creator's own data (brand, voice, taste, posts) lives in THEIR project folder, never inside the plugin,
so plugin updates never overwrite it.

## 1. Check the computer (silently first)
Run `python3 S/doctor.py --update`.
- All required tools found: say nothing about tools.
- Missing ffmpeg, or an ffmpeg that cannot burn captions (`captions MISSING`, normal with the plain Homebrew one): say in one line what it is for, give the one install command the script printed for their system, and ask before installing. Do not block the setup on it.
- Update available: offer it in one line, with the command the script printed.
- Optional tools (Whisper, Playwright, Pillow) are offered only when a task needs them.

## 2. Find or create the studio folder
- If the current folder (or a parent) has `studio/brand.json`, this is a check-up: read it, show the current kit in 5 lines and ask what to change.
- Otherwise pick the studio folder yourself, without asking: use the current folder only if it is empty or the creator said "here"; in any other case (home folder, Desktop, Downloads, another project) create `~/my-studio` (or `~/<studio-name>` once you know the name; add `-2` if it exists). Create it with
  `python3 S/new_studio.py "<folder>"`. It works on every system, never overwrites a file and prints the folder. Without Python, copy the files of `templates/project/` yourself.
- Work in that folder for the rest of the setup.

## 3. Interview (one message, numbered, each with a default they can accept)
1. Studio or channel name, and handle.
2. Who it is for, in one line.
3. Language on screen and in speech (and right-to-left or not).
4. Brand colours: background, text, one accent, one highlight (hex, or "pick for me": then propose 2 palettes that pass 4.5:1 contrast with `S/contrast.py`).
5. Fonts installed on their computer for headings and body (or keep the system defaults). Only fonts whose licence allows their use.
6. Platforms they post on and their usual posting time and time zone.
7. 3 to 5 content pillars, and one series idea if they have one.
8. Paste 3 lines they wrote or said that sound like them (for studio/voice.md).

Write the answers into studio/brand.json, studio/voice.md, studio/content-system.md and the placeholders in AGENTS.md and HANDOFF.md.
Run `python3 S/contrast.py` from the studio folder and fix any FAIL before finishing.

## 4. Finish
- Show the folder tree and a 5-line summary of their kit.
- Tell them where the studio lives and how to come back: "Next time, open this folder in your AI tool: `<folder>`" (a desktop app: choose the folder when you start a session; a terminal: `cd "<folder>"`, then `claude`, `codex` or `gemini`).
- Tell them the next step in one line: "Say: plan a post about <topic>."
- Never put the creator's personal details, photos or fonts into the plugin folder or any public place.

## Other assistants (ChatGPT, Codex, Gemini, Cursor)
Codex and Cursor read AGENTS.md directly, Claude Code through CLAUDE.md, and Gemini CLI through `.gemini/settings.json`; new_studio.py writes all of them. For a chat assistant without files, paste AGENTS.md and studio/*.md into the project instructions or knowledge.
