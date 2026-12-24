---
name: studio-setup
description: 'Sets up a creator''s studio folder the first time, or checks it later. Interviews the creator in a few short questions, writes AGENTS.md, CLAUDE.md, HANDOFF.md and studio/ (brand kit, voice, content system, taste), checks the tools on this computer and whether a plugin update is out. Asks with clickable choices where the studio should live (this computer, an AI project, both, or a private repository). Use for "set up my studio", "جهزلي الاستوديو", "start", "change my setup", "move my studio", the first use after installing or updating, "onboard me", "change my brand colours", "is everything installed", or when another skill finds no studio/brand.json.'
---

# Set up the studio

Tools: `S` is the `scripts/` folder next to this SKILL.md. Use the full path when you run a command. On Windows, if `python3` is not found, use `py -3` or `python`. If Python itself is missing, say so in one line and offer the install (python.org/downloads); planning, scripts and post text work without it.

The creator's own data (brand, voice, taste, posts) lives in THEIR project folder, never inside the plugin,
so plugin updates never overwrite it.

## The first card
Ask these four together, with clickable choices if your tool has them, else as a short list with letters. In the person's own language and dialect. Leave out what you already know.

| Question | Options |
|---|---|
| Where should your studio live? | On this computer (Recommended when you work in a folder here) · In an AI project (Recommended in a normal chat) · Both · In a private online repository · Just try it now |
| What do you want to make first? | A video from my voice · A video from my camera · A carousel · A long video and clips |
| Which language is your content in? | العربية · English · Both |
| What should it look like? | Pick colours for me (Recommended) · I have brand colours · Match a picture I send |

Show at most 4 places, only the ones that work from where you are. `references/guided-setup.md` has the full steps: read it before you create anything. If you cannot open it, use this card and the steps in this file.

Two things every setup ends with, also without the guide:
- **`studio/SETUP.md`** with the plugin version (from `VERSION` next to this file), where it lives, and the answers.
- **In an AI project, or from a normal chat: one file, `My studio.md`,** as a download. It holds AGENTS.md, HANDOFF.md and the files in studio/, each part under a line `===== FILE: <path> =====`. Say where to add it (Claude: **Projects**, the project's files. ChatGPT: the project's **Sources**), and give a new one whenever something changes. Loose files in a chat's own storage are lost.

## 1. Check the computer (silently first)
Only when you work on the creator's own computer. In a chat or a cloud session skip this step.
Run `python3 S/doctor.py --update`.
- All required tools found: say nothing about tools.
- Missing ffmpeg, or an ffmpeg that cannot burn captions (`captions MISSING`, normal with the plain Homebrew one): say in one line what it is for, give the one install command the script printed for their system, and ask before installing. Do not block the setup on it.
- Update available: offer it in one line, with the command the script printed.
- Optional tools (Whisper, Playwright, Pillow) are offered only when a task needs them.

## 2. Find or create the studio
- If the current folder (or a parent) has `studio/brand.json`, or the project has a file named `My studio.md`, a studio exists. After an update follow step 5 of `references/guided-setup.md`. Otherwise this is a check-up: show the current kit in 5 lines and ask what to change.
- If there is none, follow `references/guided-setup.md` from the start. It says what to ask, how to show clickable choices, and how to build the studio in the place they choose. Work in that folder for the rest of the setup.

## 3. Turn the answers into the kit
- Colours: background, text, one accent, one highlight. "Pick for me": propose 2 palettes that pass 4.5:1 contrast (`S/contrast.py`) and take the first if they do not choose. A picture: take the colours from it.
- Fonts: system defaults, unless they name fonts installed on their computer whose licence allows the use.
- Posting time and time zone: 20:00 in their own time zone, and say so.
- Arabic content: `language` "ar" and `direction` "rtl" in brand.json.
- Write everything into studio/brand.json, studio/voice.md, studio/content-system.md and the placeholders in AGENTS.md and HANDOFF.md. What they skipped keeps a sensible default, marked as a default.
- Run `python3 S/contrast.py` from the studio folder and fix any FAIL before finishing.

## 4. Finish
- Show the folder tree and a 5-line summary of their kit.
- Tell them where the studio lives and how to come back, in the words of the guided setup for the place they chose.
- Tell them the next step in one line: "Say: plan a post about <topic>."
- Never put the creator's personal details, photos or fonts into the plugin folder or any public place.

## Other assistants (ChatGPT, Codex, Gemini, Cursor)
Codex and Cursor read AGENTS.md directly, Claude Code through CLAUDE.md, and Gemini CLI through `.gemini/settings.json`; new_studio.py writes all of them. A chat assistant without folders uses the one packed file `My studio.md`, see the guided setup.
