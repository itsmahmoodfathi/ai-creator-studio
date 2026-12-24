---
name: posting-pack
description: 'Prepares the posting pack for an approved video or carousel - post text per platform within each platform''s limits, YouTube title and description, hashtags, the AI-content label reminder, an upload checklist with the planned time - and logs the post after the creator confirms it is live; also runs a weekly numbers read and post retro. Never publishes. Use for "write the captions", "posting pack", "it''s published", "log the post", "weekly read", "what worked".'
---

# Posting pack

**First use, or after an update:** look for `studio/SETUP.md` in the studio folder (in an AI project it is a part of the one packed file). If it is missing, or its plugin version is not the one in `../studio-setup/VERSION`, follow `../studio-setup/references/guided-setup.md`. It is short, and a request the person already made comes first. Then continue here.

**Shared tools:** `S` is `../studio-setup/scripts` and the craft notes are in `../studio-setup/references`, both relative to this SKILL.md. Use the full path when you run a command. On Windows, if `python3` is not found, use `py -3` or `python`.

Nothing is published, scheduled or uploaded by this skill. The creator uploads, or explicitly asks for a tool to do it.

## Pack
1. Re-check each platform's current limits and features on its official help page when anything looks off; update platforms.json if a limit changed.
2. Write posts/NNN-slug/copy.json: shared text (first line = the hook again, in words a stranger understands), per-platform overrides (YouTube title and description, a shorter X text that links to the full video), 3 to 5 hashtags, the one CTA, `aiDisclosure` true when any voice or footage is generated.
3. `python3 S/pack.py posts/NNN-slug --media out/vNNN/final.mp4` writes pack-vNNN/ with one paste file per platform and CHECKLIST.md (file hash, time, steps). Fix every WARN.
4. Hand the creator a short numbered upload list in the chat: platform, file, paste file, AI label on or off, time.

## After it is live (only after the creator confirms)
`python3 S/pack.py posts/NNN-slug --published "YYYY-MM-DD HH:MM" --links youtube=<url> ...` appends a row to studio/post-log.csv.

## Weekly read and retro
- Ask for (or read, if a connector is available) views, average watch time or completion, shares, saves, follows per post.
- Compare each post with its 72-hour success line from plan.md. Write 1 to 3 lessons into studio/learnings.md with the number behind each.
- Turn repeated comments and questions into next week's ideas.
- Never invent a number: a missing metric is written as missing.
