# Guided setup

Four moments use this guide: the first use, the first use after an update, "change my setup", and moving to another place.
Goal: anyone, in any AI tool, is ready in about two minutes without knowing what a folder, a repository or a project is.

## How to ask
- **Use clickable choices when your tool has them**: AskUserQuestion in Claude Code and Cowork, the tappable question tool in Claude chat, request_user_input in Codex, ask_user in Gemini CLI, or the like. Up to 4 questions in a card, 2 to 4 options each, the recommended one first and marked "(Recommended)".
- **No such tool, or it fails:** ask the same questions as a short numbered list with lettered options, so the person can answer "1a 2c 3a". Do not mention the missing tool.
- At most two cards and one text question in the whole setup. Skip every question that the message, the files or the environment already answers.
- Write in the language and dialect the person writes in (Egyptian Arabic gets plain Egyptian Arabic), without decoration. Keep button names exactly as the app shows them.
- No answer, "you choose", or a run with nobody to ask: take the recommended options, go on, and list them at the end as "I chose these, change any".
- **Never hold a request hostage.** If the person already asked for something specific, do that first with only the facts it needs, then offer the setup in one line.

## 1. See where you are (silently)
Look at your tools and the current folder, then offer only the places that work from here:

| You are in | Offer, in this order |
|---|---|
| **A tool working in a folder on the person's own computer** (Claude Code in a terminal or in the desktop app on a local folder, Cowork with a folder, Codex, Gemini CLI, Cursor, Copilot) | On this computer (Recommended) · On this computer and in an AI project · In a private online repository · Just try it now |
| **A chat** on the web, the phone or a desktop app, outside a project | In an AI project (Recommended) · On my computer · Just try it now |
| **A chat inside a project** | In this project (Recommended) · On my computer · Just try it now |
| **A cloud coding session** working on a repository (Claude Code on the web, Codex cloud) | In this repository (Recommended, only if it is private) · On my computer · In an AI project · Just try it now |

Finished videos need the computer: ffmpeg and the recordings are there. Ideas, scripts, plans and post text work in every place. Say this in the option text.

A chat's own file area and a cloud session's disk are temporary. Never call them "your computer" and never leave the only copy there. If you cannot tell where you are, ask: "Are you using an app that opened a folder on your computer, or a normal chat?"

## 2. Ask
**Card 1**
| Question | Options |
|---|---|
| Where should your studio live? | from the table in step 1 |
| What do you want to make first? | A video from my voice · A video from my camera · A carousel · A long video and clips |
| Which language is your content in? | العربية · English · Both |
| What should it look like? | Pick colours for me (Recommended) · I have brand colours · Match a picture I send |

**Card 2**, only what is still unknown
| Question | Options |
|---|---|
| Where do you post? (more than one is fine) | Instagram and Facebook · TikTok · YouTube · LinkedIn |
| How often do you want to post? | Once a week · 2 or 3 times a week · Every day |
| How much should I ask before I decide? | Decide and tell me why (Recommended) · Ask me about each step |

**Then one text message**, all optional: studio or channel name and handle, who it is for in one line, 3 to 5 topics, and 3 lines they wrote or said that sound like them.

## 3. Set up the place they chose

**On this computer**
1. Use the current folder only if it is empty or the person said "here". Otherwise create `~/my-studio` (add `-2` if it exists and is something else). Never ask a first-time user to create, name or move a folder.
2. Create the files with `python3 "<this skill folder>/scripts/new_studio.py" "<folder>"`. It never overwrites a file. On Windows, if `python3` is not found, use `py -3` or `python`. Without Python, copy the setup skill's templates yourself.
3. End with: "Next time, open this folder in your AI tool: `<folder>`" (a desktop app: choose the folder when you start a session; a terminal: `cd "<folder>"`, then `claude`, `codex` or `gemini`).

**On my computer** (chosen from a chat): the chat cannot reach their folders, so finish the questions here, give them the one file (below), and say: install the plugin in an app that opens folders (for example the Claude desktop app, **Code** tab, or the Codex or ChatGPT desktop app), attach the file there and say "set up my studio". That session unpacks it, so nothing is asked twice.

**In an AI project** (web, phone or desktop)
1. Build the files in your temporary area, then join them into one file, `My studio.md`:
   `python3 "<this skill folder>/scripts/workspace_file.py" pack "<folder>" "My studio.md" AGENTS.md HANDOFF.md studio`
   Without Python, write that one file yourself: each part starts with a line `===== FILE: <path> =====`.
2. If you have a tool that saves files to the project, save it there. Otherwise give it as a download with these steps:
   - **Claude:** open **Projects**, create a project or open yours, add the file to the project's files. In the project instructions paste: "Read My studio.md before any work."
   - **ChatGPT:** create a project, add the file under **Sources**, then the three dots, **Project settings**, and paste the same line in the instructions.
   - **Gemini or another chat:** attach the file at the start of each new chat. (Gems left personal Google accounts in December 2026.)
3. Tell them the one habit: "When something changes I give you a new `My studio.md`. Replace the old one in the project." Then do that: at the end of any chat that changed the files, give the new file without being asked.
4. In later chats that one file is the studio. Each part is a file at the path in its heading.

**On this computer and in an AI project**
1. Do "On this computer". The folder is the main copy.
2. If the app can attach a folder to a project (Cowork projects, ChatGPT desktop projects), tell them to choose this folder there. Both then use the same files.
3. If not, make the one file as above for the project, and make it again when the folder changes.

**In a private online repository**
1. Check that the repository is private. It holds their brand, voice notes and unpublished ideas. If it is public or you cannot check, do not write personal data there; say so and offer another place.
2. Create the same files as "On this computer" in the repository. Commit only these files, and push only after the person's yes. The session's disk is deleted later, so say clearly what is not pushed yet.
3. On a computer, creating a new repository also needs their yes. Never make it public.

**Just try it now:** no files. Do the request in the chat. At the end say in one line what would be lost, and offer to save it.

## 4. Remember the answers
Write `studio/SETUP.md` in the studio (for a project, as a part of the one file):

```
# Setup
The assistant keeps this file. It stops the setup from asking twice.
- Plugin version: <the text of the VERSION file next to the setup SKILL.md>
- Lives in: this computer | AI project | computer and AI project | private repository
- AI tools used:
- Set up on: YYYY-MM-DD
- Answers: <one short line per answer>
- Skipped: <questions they skipped, not to be asked again>
```

Finish with five lines at most: what is ready, where it lives, how to come back, what you assumed, and the next step. Then plan the first post of the kind they chose.

## 5. After an update
First finish what the person asked. Then, in the same reply, do this. Another skill sent you here because `studio/SETUP.md` is missing or shows another version than `VERSION`.

1. **A studio exists** (`studio/brand.json`) but `studio/SETUP.md` does not: it is from an older version. Do not start over. Work out the answers from the files, and ask only where it should live, if that is not clear.
2. **The version differs:** read `whats-new.md` in this folder and take the entries newer than theirs. Tell the person in at most three lines what they can do now that they could not before. Skip fixes they would not notice. No newer entry: say nothing.
3. An entry with "Ask:" has a new question. Ask it in one card, unless it is answered or in "Skipped".
4. An entry with "Files:" adds files. Add only the missing ones. Never overwrite or rewrite a file of theirs; propose a change to an existing file and wait for a yes.
5. Write the new version in `studio/SETUP.md`, then go straight back to what they asked for. All of this once per update, never twice.

If the installed version is older than theirs (another computer was updated first), say in one line how to update, and go on.

## 6. Change or move later
- "Change my setup": show the answers from `studio/SETUP.md`, ask what to change in one card, change only that.
- **From a project to a computer:** they attach `My studio.md`. Run
  `python3 "<this skill folder>/scripts/workspace_file.py" unpack "My studio.md" "<folder>"`. It never overwrites a file and lists the ones it kept. Then create the files that are still missing, as in "On this computer".
- **From a computer to a project:** pack, as in step 3.
- Update "Lives in", and say which copy is now the main one.
