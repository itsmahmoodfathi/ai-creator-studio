---
name: plan-post
description: 'Plans a post before anything is recorded or rendered - topic check, packaging (titles and thumbnail first), hook, script in the creator''s voice, beat-by-beat scene plan, facts with sources and one call to action. Also runs a batch day (several scripts and one recording brief) and finds timely ideas. Use for "plan a post", "write a script", "give me hooks", "ideas for this week", "batch day", "which format fits this".'
---

# Plan a post

**First step, always:** find the studio: a folder with `studio/brand.json` (check the current folder before you search elsewhere), or a project file named `My studio.md`. Then read its `studio/SETUP.md` and `../studio-setup/VERSION`.
- **No studio, or it is still an empty template:** do what the person asked with only the facts it needs. Last line of your reply: offer the setup (`../studio-setup/SKILL.md`).
- **`studio/SETUP.md` has the same version:** go on, and do not mention it.
- **`studio/SETUP.md` is missing or has another version:** the studio is valid, only made with another version of this plugin. Go on, and end your reply with the "After an update" part at the bottom of this file.

**Shared tools:** `S` is `../studio-setup/scripts` and the craft notes are in `../studio-setup/references`, both relative to this SKILL.md. Use the full path when you run a command. On Windows, if `python3` is not found, use `py -3` or `python`.

Read the creator's AGENTS.md, studio/voice.md, studio/content-system.md and studio/taste.md first. If there is no studio/brand.json, run the studio-setup skill.

Planning only: nothing is recorded, generated or rendered before the creator approves the plan.

## Steps
1. **Folder**: `python3 S/new_post.py "<working title>"` creates posts/NNN-slug/.
2. **Why now**: name the live subject and a dated source (launch, news, trend, season), or mark it evergreen and name the platform it targets. For news, search the web for the latest facts first.
3. **Lane**: voice, camera take, long video or carousel, with one line of why. Name the creator's effort (minutes of recording, screen recording, extra shooting) because their time is the real limit.
4. **Packaging first**: 10 title candidates, keep the best 3; 2 cover or thumbnail concepts; a screen hook of 6 words or fewer for frame 0.
5. **Hook**: read ../studio-setup/references/hooks.md. Write 3 spoken first lines of different types, each checked against its failure note. Recommend one.
6. **Script** (script.txt): read ../studio-setup/references/script-craft.md. One sentence per line, an empty line between sentences, in the creator's voice (studio/voice.md). Story over list: one tension, one turn, one payoff. Estimate length: words divided by speaking pace (default 2.5 words per second; use the creator's measured pace once known). Shorts 20 to 60 s; one-take shorts 60 to 90 s; long videos 8 to 15 min.
7. **Beats** (plan.md table): per beat, what is said, what changes on screen and why it moves. Something meaningful changes every 1 to 3 seconds; a planned pause is fine. Read ../studio-setup/references/visual-pacing.md and propose at least one visual beyond text and charts.
8. **Facts** (facts.md): every number, name and date with its source. Unsourced claims are cut or said as an example.
9. **One CTA**: follow, comment, save or send. Only promise what exists.
10. Deliver: 2 or 3 angles, 3 endings and the recommended version, ready to paste. Ask once: "Approve the script, hook and plan?"

## Batch day (on request)
1. Research 8 to 12 ideas with dated sources and windows (time-sensitive first).
2. Shortlist by demand and by the creator's minutes.
3. For each kept idea: packaging, scripts (steps 4 to 9).
4. One recording brief (RECORDING-BRIEF.md): outfit fit for the season, light, framing, mic check, take order; and TELEPROMPTER.md, one block per take, one sentence per line.
5. SCHEDULE.md: post, date, time, lane. Nothing is scheduled on any platform from here.

## After an update
Only when the first step found no `studio/SETUP.md`, or another version in it. Do step 1 before you reply, so the person gets one message with their answer first and step 2 under it:
1. Write `studio/SETUP.md` now, without asking (it is this plugin's own note): `# Setup`, then the lines `- Plugin version: ` with the text of `../studio-setup/VERSION`, `- Lives in: ` and `- Updated on: `. If the file exists, change only the version and the date.
2. Add "New in this version:" with at most three lines from `../studio-setup/references/whats-new.md`, and its "Ask:" question if you cannot answer it yourself.
