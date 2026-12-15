# AI Creator Studio

Your AI content studio, customised to you. Record your voice or a take; get a finished, branded video,
a carousel, a cover and a posting pack, with every render checked before you see it.

**Do I need a folder first?** No. Open Claude Code anywhere and say "set up my studio". It creates your studio folder (`~/my-studio`, or uses the current folder if it is empty), asks a few questions and writes AGENTS.md, CLAUDE.md, HANDOFF.md and a `studio/` folder (brand kit, voice, content system) there. It ends by telling you which folder to open next time. Your posts and files stay there, never inside the plugin.

## Easiest way: give your AI the link

Paste this into Claude Code (the terminal, the desktop app or claude.ai/code):
```
Install the plugin from https://github.com/itsmahmoodfathi/ai-creator-studio
```
Or in Arabic, Claude understands it the same way:
```
نزّلي البلجن ده: https://github.com/itsmahmoodfathi/ai-creator-studio
```
Claude reads this page and runs the install for you. Then open a new session (or type `/reload-plugins`) and say what you want, for example "set up my studio".

Using claude.ai, ChatGPT or another chat app? They cannot install from a link. Download the zips from the [latest release](https://github.com/itsmahmoodfathi/ai-creator-studio/releases/latest) and follow [Use it in chat apps](#use-it-in-chat-apps).

## Install

In Claude Code:
```
/plugin marketplace add itsmahmoodfathi/plugins
/plugin install ai-creator-studio@itsmahmoodfathi
```
Update later with `/plugin marketplace update itsmahmoodfathi`. For claude.ai or other assistants, `python3 tools/package_skills.py` makes one zip per skill.

## Skills
| Skill | Say | You get |
|-------|-----|---------|
| setup | "set up my studio" | your studio folder: AGENTS.md, brand kit, voice, content system, taste notes |
| plan | "plan a post about ..." / "batch day" | titles, hooks, script, beat plan, facts with sources, one CTA |
| voice-video | "make a reel from my recording" | captioned vertical video with a designed cover |
| camera-video | "edit my take" | cuts you approve, cold open, captions, b-roll with sources |
| long-video | "make clips from my long video" | chapters, captions, description, 2 vertical clips |
| carousel | "turn this into a carousel" | PNG slides and a PDF in your brand |
| covers | "make the thumbnail" | frame-0 cover, YouTube thumbnail, AI image prompt |
| review | "check the video" | frames, loudness, final-file check, safe zones, report |
| posting | "posting pack" / "it's published" | per-platform text within limits, upload checklist, post log |
| ai-voice | "clone my voice" | a tested, licensed, labelled AI voice route |

## Scripts (Python + ffmpeg)
`doctor.py` tools and updates · `new_post.py` post folder · `transcribe.py` word timing · `captions.py` SRT and styled ASS (highlight, card, word; right-to-left safe) · `render_reel.py` vertical or 16:9 render with cover and handle · `measure_audio.py` LUFS and true peak · `level_audio.py` loudness target · `trim_silence.py` pause report and trim · `cut_clip.py` vertical clips from 16:9 · `frames.py` frames and contact sheet · `final_check.py` black, freeze, silence, size, peak · `contrast.py` WCAG · `safezone.py` platform UI overlay · `carousel.py` slides to PNG and PDF · `pack.py` posting pack and post log.

Run the smoke test: `bash tests/run_tests.sh`.

## Customise
Everything that is yours lives in your studio folder:
- `studio/brand.json` colours, fonts, sizes, caption style, handle, platforms, post time
- `studio/voice.md`, `studio/content-system.md`, `studio/taste.md`, `studio/learnings.md`
- Change the carousel look by copying `templates/carousel/slide.html` into a post folder.


## For AI assistants: how to install this plugin

If a user gives you this repository's link and asks you to install it, run these two commands in a shell (or the same commands after `/plugin` inside Claude Code):
```
claude plugin marketplace add itsmahmoodfathi/plugins
claude plugin install ai-creator-studio@itsmahmoodfathi
```
- If the marketplace already exists, run `claude plugin marketplace update itsmahmoodfathi` and then the install command.
- If cloning fails with "Host key verification failed" (git over SSH), run the same commands with HTTPS for that run only: put `GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=url.https://github.com/.insteadOf GIT_CONFIG_VALUE_0=git@github.com:` in front of each command. Do not change the user's git or SSH settings.
- Then tell the user to open a new session or type `/reload-plugins`, and name one thing to try.
- Never ask the user for a password or token. The repositories are public.

## Use it in chat apps

Every [release](https://github.com/itsmahmoodfathi/ai-creator-studio/releases/latest) has one zip per skill (`ai-creator-studio-<skill>.zip`) and the whole plugin (`ai-creator-studio-plugin.zip`).

- **claude.ai** (web or desktop): open **Plugins** in the sidebar (claude.ai/plugins), click **Add**, then **Upload plugin**, and pick `ai-creator-studio-plugin.zip`. If your sidebar shows **Customize** instead, go to Customize, Skills, **+**, **Create skill**, **Upload a skill**, and upload the skill zips one by one. Code execution must be on in Settings.
- **ChatGPT**: open **Skills**, then **Create**, then **Upload from your computer**, and pick a skill zip. Repeat for each skill you want. On a work plan, an admin may need to allow custom skills.
- **Codex, Gemini CLI, Cursor and other agents**: clone this repository; they read the `skills/*/SKILL.md` files and `AGENTS.md`-style instructions directly.

## License

MIT. See [LICENSE](LICENSE).
