**🇺🇸 EN** · [🇨🇳 简中](docs/i18n/README.zh-CN.md) · [🇯🇵 日本語](docs/i18n/README.ja.md) · [🇰🇷 한국어](docs/i18n/README.ko.md) · [🇫🇷 FR](docs/i18n/README.fr.md) · [🇧🇷 PT-BR](docs/i18n/README.pt-BR.md) · [🇹🇷 TR](docs/i18n/README.tr.md) · [🇮🇩 ID](docs/i18n/README.id.md) · [🇪🇸 ES](docs/i18n/README.es.md)

# Lemo-Opuscar — Make Animated Videos with Claude

Pick the art style, tell your idea, and Claude makes the video for you.

There are **99 styles** to choose from: children's crayon drawings,
watercolor paintings, oil paintings, comics, 80s anime, TV news style,
chalkboards, and many more.

See examples of all the styles here:
**https://fandiplay.github.io/lemo-opuscar-plugin/**

On that preview page, you can switch the interface language between
**Indonesia / English** using the language buttons at the top. There is
also a link to this GitHub repo there.

> This guide is for **Claude in the browser** (claude.ai). You don't need
> to know how to code, and you don't need to install anything on your
> phone or computer.

---

## How to use it (5 steps)

### Step 1 — Install the skill in Claude (one time only)

1. Get the skill file ready: **`lemo-opuscar.skill`** (the file shared
   together with this guide / from the community).
2. Open **claude.ai**, go to **Settings → Capabilities**, and turn on
   **Code execution and file creation** (in the new interface it's called
   **Create and edit files**).
3. Open **Customize → Skills**, press the **+** button, choose
   **Create skill**, then **Upload a skill**.
4. Select the `lemo-opuscar.skill` file, then make sure the skill is
   **turned on (ON)**.

Done. This skill is now attached to your Claude account.

### Step 2 — Ask Claude for a video

Open a new chat, then send a message like this (just change the contents):

```text
/lemo-opuscar
Style: crayon-book
Format: 9:16
Story: A baby crying in the middle of the night
Duration: 10 seconds
```

- **Style** = the art style. Look at the style choices at the preview
  link above, then write its name. Not sure? Just write
  `Style: pick one that fits`.
- **Format** = `9:16` for vertical video (TikTok/Reels/Shorts),
  `16:9` for wide video (YouTube).
- **Story** = your video idea, one sentence is enough.
- **Duration** = roughly how many seconds the video should be.

### Step 3 — Claude gives you the narration text

Claude will reply with the **narration text** (the words that will be
spoken in the video) in one copy-ready block, plus a description of the
scenes.

At this stage Claude does stop first. That's normal, not an error.

### Step 4 — Make the narration voice (VO)

1. Copy the narration text from Claude.
2. Paste it into your favorite **text-to-speech (TTS)** app/website.
3. Generate it, then download the voice as a **WAV or MP3** file.

Don't quietly change the text. If you change the text in the TTS, send
the new version of the text to Claude later.

### Step 5 — Send it back to Claude, receive your video

In the same chat:

1. Paste the narration text again.
2. Attach the voice (VO) file you downloaded earlier.
3. Send it.

Claude will build the scenes, show you **preview images** first for your
approval, then render it into an **MP4 video file** that you can download
and upload to TikTok/Reels/YouTube.

Small note: the final video duration follows the length of your VO
(plus about 1 second at the end), so it may differ slightly from the
duration you asked for at the start. That's normal.

---

## More examples

```text
/lemo-opuscar
Style: impasto
Format: 16:9
Story: A small town in the rain, then the sun rises
Duration: 20 seconds
```

```text
/lemo-opuscar
Style: pick one that fits
Format: 9:16
Story: Why is the sky blue? Explain it for elementary school kids
Duration: 30 seconds
```

Already have your own narration text and voice? Send both together in
your first message, and the narration stage will be skipped.

---

## If something goes wrong

- **The skill doesn't appear / doesn't work** — make sure **Code
  execution** is turned on (Step 1, point 2) and the skill is **ON** in
  Customize → Skills. Then start a new chat.
- **Skill upload fails** — make sure the file you upload is
  `lemo-opuscar.skill`, not another file. If you downloaded it from
  GitHub as a ZIP, the folder inside it must be named `lemo-opuscar`.
- **Claude stops after giving the narration** — that's how the flow
  works. Continue to Steps 4 and 5.
- **The result looks different from the style example** — some styles
  originally use special photos/assets, so the result for your story may
  look slightly different. Ask Claude to revise it in the same chat, for
  example: "make the colors brighter" or "change the last scene to the
  baby smiling".
- **Claude says it can't render** — ask for the `scene.html` file and
  the local rendering steps. Don't accept an empty video.

---

## License (important, short version)

- Videos that **you make** with this skill are yours, and may be used
  commercially.
- This skill/package itself **must not be resold**. The style guides
  inside it are licensed CC BY-NC 4.0 from Lemo-Opuscar by Lemomo
  (LemoLab). Want a commercial license? Contact lemomo.studio@gmail.com.
- Full details: the `LICENSE` file and the `LICENSES/` folder in this
  repo.

Style source: [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar)
by Lemomo (LemoLab). Plugin packaging + VO workflow: Arfan Arfandi.
