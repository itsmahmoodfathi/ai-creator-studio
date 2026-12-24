---
name: make-carousel
description: 'Builds carousels and document posts (Instagram, LinkedIn, Facebook, Threads) from a topic or a script - one idea per slide, a cover that stops the scroll, progress cue, one call to action on the last slide - exported as PNG slides and an image-only PDF in the creator''s brand. Use for "make a carousel", "turn this into slides", "LinkedIn document post", "cheat sheet".'
---

# Carousel

**First step, always:** find the studio: a folder with `studio/brand.json` (check the current folder before you search elsewhere), or a project file named `My studio.md`. Then read its `studio/SETUP.md` and `../studio-setup/VERSION`.
- **No studio, or it is still an empty template:** do what the person asked with only the facts it needs. Last line of your reply: offer the setup (`../studio-setup/SKILL.md`).
- **`studio/SETUP.md` has the same version:** go on, and do not mention it.
- **`studio/SETUP.md` is missing or has another version:** the studio is valid, only made with another version of this plugin. Go on, and end your reply with the "After an update" part at the bottom of this file.

**Shared tools:** `S` is `../studio-setup/scripts` and the craft notes are in `../studio-setup/references`, both relative to this SKILL.md. Use the full path when you run a command. On Windows, if `python3` is not found, use `py -3` or `python`.

Read AGENTS.md, studio/voice.md and studio/taste.md first.

## Steps
1. **Concept first**: name the shape of the idea (steps, a comparison, myths vs facts, a list of tools, a calculation) and one visual thread that runs through every slide (a progress bar, a running total, one object that changes).
2. **Copy**: 5 to 10 slides. Cover: a promise in 8 words or fewer plus a small kicker ("SAVE THIS", a number). Body: one idea per slide, 12 to 30 words. Last slide: the one CTA with the handle. Facts go in facts.md.
3. **Write** posts/NNN-slug/slides.json (kinds: cover, body, list, quote, cta).
4. **Build**: `python3 S/carousel.py slides.json out/` makes out/carousel-vNNN/ with slide-NN.png and carousel.pdf.
   - Uses the Chrome or Edge already on the computer, or Playwright if installed. With neither, offer to install one, or hand over the HTML files.
   - Size and fonts come from studio/brand.json (`carousel.width`, `carousel.height`, default 1080x1350).
5. **Look** at every PNG. Check: text at least 26 px, contrast 4.5:1 (`S/contrast.py`), nothing cut at the edges, the cover reads in one second at phone size.
6. Custom designs: copy `../studio-setup/templates/carousel/slide.html` next to slides.json and edit it there (carousel.py picks it up by itself); keep brand values as CSS variables.

## After an update
Only when the first step found no `studio/SETUP.md`, or another version in it. Do step 1 before you reply, so the person gets one message with their answer first and step 2 under it:
1. Write `studio/SETUP.md` now, without asking (it is this plugin's own note): `# Setup`, then the lines `- Plugin version: ` with the text of `../studio-setup/VERSION`, `- Lives in: ` and `- Updated on: `. If the file exists, change only the version and the date.
2. Add "New in this version:" with at most three lines from `../studio-setup/references/whats-new.md`, and its "Ask:" question if you cannot answer it yourself.
