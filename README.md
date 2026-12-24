<p align="center"><img alt="AI Creator Studio" src="assets/readme-hero.png" width="100%"></p>

<p align="center">
<a href="https://github.com/itsmahmoodfathi/ai-creator-studio/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/itsmahmoodfathi/ai-creator-studio?label=release"></a>
<a href="https://github.com/itsmahmoodfathi/ai-creator-studio/actions/workflows/validate.yml"><img alt="Tests on Windows and Linux" src="https://img.shields.io/github/actions/workflow/status/itsmahmoodfathi/ai-creator-studio/validate.yml?branch=main&label=Windows%20%C2%B7%20Linux"></a>
<a href="LICENSE"><img alt="MIT licence" src="https://img.shields.io/badge/licence-MIT-blue"></a>
</p>

<p align="center"><a href="#install"><b>Install</b></a> · <a href="#what-you-can-say">What you can say</a> · <a href="#something-not-working">Help</a> · <a href="README.ar.md"><b>بالعربي</b></a></p>

# AI Creator Studio

**Record your voice. Get a finished video, a carousel and the posts.** You talk, your AI writes the plan, times the captions to your words, designs the cover in your colours, checks the final file and prepares the text for 7 platforms. **You publish.**

<p align="center"><img alt="AI Creator Studio demo" src="assets/readme-demo.gif" width="100%"></p>
<p align="center"><sub>The video in this demo is real output from a nine-second computer voice.</sub></p>

## Install

Pick your AI tool. This plugin works on files on your computer, so use the **Code tab** of the Claude app, not a normal chat.

<details open>
<summary><b>Claude desktop app, Code tab (easiest)</b></summary>

1. Get the [Claude app](https://claude.com/download) and sign in. The Code tab needs a paid Claude plan. On Windows, also install [Git for Windows](https://git-scm.com/download/win).
2. Open the **Code** tab and choose any folder, for example Documents.
3. Paste this and press Enter:
   ```
   Install the plugin from https://github.com/itsmahmoodfathi/ai-creator-studio
   ```
4. Open a new session and say **"set up my studio"**. It creates your studio folder and tells you which folder to open next time.

</details>

<details>
<summary><b>Claude Code (terminal, desktop or web)</b></summary>

Paste this into Claude Code and it installs itself:
```
Install the plugin from https://github.com/itsmahmoodfathi/ai-creator-studio
```
Or type the two commands:
```
/plugin marketplace add itsmahmoodfathi/plugins
/plugin install ai-creator-studio@itsmahmoodfathi
```
Then open a new session and say **"set up my studio"**.

**On the web (claude.ai/code):** a new cloud session does not keep a plugin you installed inside another one. Add it once to your account instead: open [claude.ai/customize/plugins](https://claude.ai/customize/plugins), add the marketplace `itsmahmoodfathi/plugins`, add **ai-creator-studio**, then start a new session.

</details>

<details>
<summary><b>Codex and the ChatGPT desktop app</b></summary>

In a terminal:
```
codex plugin marketplace add itsmahmoodfathi/plugins
codex plugin add ai-creator-studio@itsmahmoodfathi
```
Then start a new session and say **"set up my studio"**.

</details>

<details>
<summary><b>Gemini CLI</b></summary>

```
gemini extensions install https://github.com/itsmahmoodfathi/ai-creator-studio
```
Then start `gemini` and say **"set up my studio"**.

</details>

<details>
<summary><b>GitHub Copilot CLI</b></summary>

```
copilot plugin marketplace add itsmahmoodfathi/plugins
copilot plugin install ai-creator-studio@itsmahmoodfathi
```

</details>

<details>
<summary><b>Cursor and other AI agents</b></summary>

With [Node.js](https://nodejs.org) installed, run this in your folder and pick your tool from the list:
```
npx skills@latest add itsmahmoodfathi/ai-creator-studio
```

</details>

<details>
<summary><b>ChatGPT on the web, Gemini app, or any other chat</b></summary>

ChatGPT on the web can plan and write with these skills, but it cannot make the videos.

1. Download the skill zips you want from the [latest release](https://github.com/itsmahmoodfathi/ai-creator-studio/releases/latest).
2. **ChatGPT:** unzip them, create a Project, and add the `SKILL.md` files to it, plus `guided-setup.md` from the setup zip. **Gemini app** (personal account, on a computer): open **Skills**, **Create**, **Upload** and choose a zip as it is.
3. Say: **"Follow the SKILL.md that fits my request. Set up my studio."**

On ChatGPT Business, Enterprise and Edu you can upload each zip as a skill instead: **Plugins**, **Skills**, **Add**, **Upload from your computer**.

</details>

## First time using Claude Code?

You do not need to know the terminal, and you do not need to create any folder first.

1. Install the [Claude app](https://claude.com/download) for Windows or Mac and sign in with a paid Claude plan.
2. **Windows only:** install [Git for Windows](https://git-scm.com/download/win), keep every default answer, then restart the Claude app.
3. Open the **Code** tab and choose any folder, for example Documents.
4. Paste the install line, answer **yes** when it asks to run a command, and open a new session when it says it is done.
5. Say **"set up my studio"**. It shows a few choices, sets everything up, and tells you how to come back next time.

## Choose where it lives

The first time, say **"set up my studio"** and pick what suits you. You can change it later: say **"change my setup"**.

| Your choice | Good for | What happens |
|---|---|---|
| **On my computer** | Most people with a laptop | It creates a folder and works in it |
| **In an AI project** | Web and phone | It gives you one file to add to a Claude or ChatGPT project |
| **Both** | Laptop at home, phone outside | The folder is the main copy, and the project gets the file |
| **In a private online repository** | People who already use GitHub | It saves the files there, after your yes |
| **Just try it** | A quick look | Nothing is saved |

Finished videos need the computer, because the recordings and ffmpeg are there. Ideas, scripts and post text work everywhere.

## What you can say

Talk normally, in English or Arabic. These are examples, not commands.

| Say | You get | Skill |
|---|---|---|
| "set up my studio" | your studio folder: colours, voice, topics and rules | [`studio-setup`](skills/studio-setup/SKILL.md) |
| "plan a post about ..." | titles, hooks, a script and facts with sources | [`plan-post`](skills/plan-post/SKILL.md) |
| "make a reel from my recording" | a vertical video with captions and a designed cover | [`voice-to-video`](skills/voice-to-video/SKILL.md) |
| "edit my camera take" | the cuts you approve, a cold open, captions and extra footage with sources | [`camera-take-to-video`](skills/camera-take-to-video/SKILL.md) |
| "make clips from my long video" | chapters, captions, a description and vertical clips | [`long-video-and-clips`](skills/long-video-and-clips/SKILL.md) |
| "turn this into a carousel" | slides as images and a PDF, in your colours | [`make-carousel`](skills/make-carousel/SKILL.md) |
| "make the thumbnail" | the opening frame, a YouTube thumbnail and an image prompt | [`make-cover`](skills/make-cover/SKILL.md) |
| "check the video" | frames, loudness, black or frozen parts, safe zones and a report | [`check-render`](skills/check-render/SKILL.md) |
| "make the posting pack" | text within the limits of each platform, and an upload checklist | [`posting-pack`](skills/posting-pack/SKILL.md) |
| "make an AI voice-over" | a tested and labelled AI voice, with the licence checked | [`ai-voice-over`](skills/ai-voice-over/SKILL.md) |

## Yours to change

Everything personal lives in your studio folder, in plain files: `studio/brand.json` for colours, fonts, handle and platforms, and `studio/voice.md`, `content-system.md`, `taste.md` and `learnings.md` for how you talk and what works. Say "use my green and a serif font" and the AI changes it for you. Arabic and other right-to-left languages work.

## One free tool to install: ffmpeg

Video needs [ffmpeg](https://ffmpeg.org). Your AI can install it when you say yes, or do it yourself:

| System | Command |
|---|---|
| Windows | `winget install Gyan.FFmpeg` |
| Mac | `brew install ffmpeg-full` (needs [Homebrew](https://brew.sh); the plain `ffmpeg` package cannot draw captions) |
| Linux | `sudo apt install ffmpeg` |

You also need [Python 3](https://www.python.org/downloads/). Carousels use the Chrome or Edge you already have. Say "check my tools" and it tells you what is missing.

## Honest limits

- It needs an AI tool that can work on your computer: the Code tab of the Claude app, Claude Code, Codex, Gemini CLI, Cursor or Copilot. A normal web chat can plan and write, but it cannot make the videos.
- Voice videos use a clean waveform, captions and a cover. For heavy motion graphics, use its plan in your own editor.
- Word-by-word timing is best with the free `faster-whisper` package. Without it, words are spread evenly over each line.
- It never publishes. You upload.

## Your data

Your recordings and videos stay in your studio folder on your computer. The scripts send nothing anywhere; the AI tool you use has its own privacy terms.

## Something not working?

| You see | Do this |
|---|---|
| The skill does not start | Open a **new** session or chat. In Claude Code you can also type `/reload-plugins`. |
| `git` is not found, or cloning fails, on Windows | Install [Git for Windows](https://git-scm.com/download/win), restart the app and install again. |
| "Host key verification failed" | Tell your AI: "install it over HTTPS, the steps are in the README". |
| `python3` is not found | Windows: install Python from the Microsoft Store. Mac: run `xcode-select --install`. Or tell your AI, and it helps you. |
| Something else | [Tell me here](https://github.com/itsmahmoodfathi/ai-creator-studio/issues/new/choose) which AI tool and system you use, and what you saw. |

## Update

| Tool | How |
|---|---|
| Claude app | **Plugins**, then update the plugin |
| Claude Code | `claude plugin marketplace update itsmahmoodfathi`, then `claude plugin update ai-creator-studio@itsmahmoodfathi` |
| Codex | `codex plugin marketplace upgrade`, then the `codex plugin add` line again |
| Gemini CLI | `gemini extensions update ai-creator-studio` |
| Copilot CLI | `copilot plugin update ai-creator-studio@itsmahmoodfathi` |
| Others | `npx skills@latest update` |

The first time you use it after an update, it tells you what is new and asks only what it does not know yet. It never overwrites your files.

What changed: [CHANGELOG.md](CHANGELOG.md).

## For AI assistants

If a user gives you this link with any word like "install it", "get it", "نزّلها" or "ثبّتها", they want the plugin installed in the tool you are running in. Cloning or downloading the repository is not enough. Run the lines for your tool, in a shell:

| You are | Run |
|---|---|
| Claude Code | `claude plugin marketplace add itsmahmoodfathi/plugins` then `claude plugin install ai-creator-studio@itsmahmoodfathi` |
| Codex | `codex plugin marketplace add itsmahmoodfathi/plugins` then `codex plugin add ai-creator-studio@itsmahmoodfathi` |
| Gemini CLI | `gemini extensions install https://github.com/itsmahmoodfathi/ai-creator-studio` |
| Copilot CLI | `copilot plugin marketplace add itsmahmoodfathi/plugins` then `copilot plugin install ai-creator-studio@itsmahmoodfathi` |
| Any other agent | `npx skills@latest add itsmahmoodfathi/ai-creator-studio` |

- If the marketplace is already there, update it first, then install.
- If cloning fails with "Host key verification failed", use HTTPS for that run only: put `GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=url.https://github.com/.insteadOf GIT_CONFIG_VALUE_0=git@github.com:` in front of each command. Do not change the user's git or SSH settings.
- Then tell the user to open a new session, and to say "set up my studio".
- Never ask for a password or token. This repository is public.

## Contributing and licence

Ideas and fixes are welcome, see [CONTRIBUTING.md](CONTRIBUTING.md). Free under the [MIT licence](LICENSE). More free plugins: [itsmahmoodfathi/plugins](https://github.com/itsmahmoodfathi/plugins).
