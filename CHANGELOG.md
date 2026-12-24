# Changelog

## 0.3.0 (2026-12-24)
- Guided setup: choose with clickable options where it lives (your computer, an AI project on the web or phone, both, or a private online repository), and move it later. After an update it tells you what is new and asks only new questions.

## 0.2.1 (2026-12-23)
- Fixed Arabic captions and covers: the full stop is on the right side and lines that start with an English word read in order. The handle on the last carousel slide shows as @name.

## 0.2.0 (2026-12-22)
- Works in more AI tools: Claude Code, Codex and ChatGPT desktop, Gemini CLI, Cursor and Copilot. New pages in English and Arabic with a demo and steps for each tool.
- Clearer skill names: setup is `studio-setup`, plan is `plan-post`, voice-video is `voice-to-video`, camera-video is `camera-take-to-video`, long-video is `long-video-and-clips`, carousel is `make-carousel`, covers is `make-cover`, review is `check-render`, posting is `posting-pack`, ai-voice is `ai-voice-over`.
- Voice videos now show your voice as a waveform that fills while it plays (`--no-wave` turns it off), with a bigger cover title.
- Fixed: the Mac ffmpeg that cannot draw captions was reported as ready. The tool check now says so and gives the right install line.
- Fixed: levelled audio could go over the peak limit after encoding, or stay too quiet.
- Fixed: scripts were missing when the skills were installed one by one.
- Carousels use the Chrome or Edge you already have. Works on Windows paths with spaces.

## 0.1.1 (2026-12-15)
- Setup creates its own folder when not started in one, and ends by telling you which folder to open next time. README: install by link, chat-app zips.

## Renamed (2026-12-15)
- Plugin and repository renamed from creator-studio to ai-creator-studio. Install with `/plugin install ai-creator-studio@itsmahmoodfathi`. The old GitHub link forwards here.

## creator-studio 0.1.0 (2026-12-15)
- New kit: a content studio you customise. 10 skills (setup, plan, voice-video, camera-video, long-video, carousel, covers, review, posting, ai-voice), 15 Python + ffmpeg scripts with a smoke test, neutral sample brand kit and project template.
- Repo tools: tools/privacy_check.py, tools/package_skills.py (skill zips for other assistants), tools/release.py; CI workflow validating every plugin.

