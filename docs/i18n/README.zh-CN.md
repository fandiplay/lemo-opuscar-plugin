[🇺🇸 EN](../../README.md) · **🇨🇳 简中** · [🇯🇵 日本語](README.ja.md) · [🇰🇷 한국어](README.ko.md) · [🇫🇷 FR](README.fr.md) · [🇧🇷 PT-BR](README.pt-BR.md) · [🇹🇷 TR](README.tr.md) · [🇮🇩 ID](README.id.md) · [🇪🇸 ES](README.es.md)

# Lemo-Opuscar — 用 Claude 制作动画视频

选好画风，讲出你的想法，Claude 就会为你把视频做出来。

共有 **99 种风格**可选：儿童蜡笔画、水彩画、油画、漫画、80 年代动画、
电视新闻风格、黑板风等等，还有很多。

在这里查看所有风格的示例：
**https://fandiplay.github.io/lemo-opuscar-plugin/**

在那个预览页面上，可以用顶部的语言按钮把界面语言切换为
**Indonesia / English**。那里也有指向这个 GitHub 仓库的链接。

> 本指南适用于**浏览器版 Claude**（claude.ai）。你不需要会编程，
> 也不需要在手机或电脑上安装任何东西。

---

## 使用方法（5 步）

### 第 1 步 — 在 Claude 里安装这个 skill（只需一次）

1. 准备好 skill 文件：**`lemo-opuscar.skill`**（随本指南一起分享的
   文件 / 来自社区的文件）。
2. 打开 **claude.ai**，进入 **Settings → Capabilities**，打开
   **Code execution and file creation**（新界面里叫
   **Create and edit files**）。
3. 打开 **Customize → Skills**，点 **+** 按钮，选择 **Create skill**，
   然后选 **Upload a skill**。
4. 选择 `lemo-opuscar.skill` 文件，然后确认这个 skill 处于
   **开启（ON）**状态。

完成。这个 skill 现在已经挂在你的 Claude 账号上了。

### 第 2 步 — 向 Claude 要一个视频

打开一个新对话，然后发送这样一条消息（把内容换成你自己的就行）：

```text
/lemo-opuscar
Style: crayon-book
Format: 9:16
故事：一个宝宝在半夜哭闹
时长：10 秒
```

- **Style** = 画风。先在上面的预览链接里看风格选项，然后写下它的
  名字。拿不准？直接写 `Style: 帮我选合适的` 就行。
- **Format** = `9:16` 是竖版视频（TikTok/Reels/Shorts），
  `16:9` 是宽版视频（YouTube）。
- **故事** = 你的视频想法，一句话就够了。
- **时长** = 视频大概多少秒。

### 第 3 步 — Claude 给你旁白文本

Claude 会回复**旁白文本**（视频里要念出来的话），放在一个可以直接
复制的文本块里，还会附上画面场景的描述。

在这一步 Claude 确实会先停下来。这是正常的，不是出错。

### 第 4 步 — 制作旁白配音（VO）

1. 复制 Claude 给的旁白文本。
2. 粘贴到你喜欢的**文字转语音（TTS）**应用/网站里。
3. 生成后，把声音下载为 **WAV 或 MP3** 文件。

不要偷偷改文本。如果你在 TTS 里改了文本，之后要把新版文本发给
Claude。

### 第 5 步 — 发回给 Claude，拿到你的视频

在同一个对话里：

1. 再次粘贴旁白文本。
2. 附上你刚才下载的配音（VO）文件。
3. 发送。

Claude 会把场景做出来，先给你看**预览图**让你确认，然后渲染成一个
**MP4 视频文件**，你可以下载后上传到 TikTok/Reels/YouTube。

小提示：最终视频的时长会跟随你的配音长度（末尾再加约 1 秒），所以
可能和你一开始要求的时长略有不同。这是正常的。

---

## 更多示例

```text
/lemo-opuscar
Style: impasto
Format: 16:9
故事：一座小镇下着雨，然后太阳升起来了
时长：20 秒
```

```text
/lemo-opuscar
Style: 帮我选合适的
Format: 9:16
故事：天空为什么是蓝色的？讲给小学生听
时长：30 秒
```

已经有自己的旁白文本和配音了？在第一条消息里把两者一起发过去，
旁白这一步就会跳过。

---

## 如果遇到问题

- **skill 没出现 / 不起作用** — 确认 **Code execution** 已打开
  （第 1 步第 2 点），并且 skill 在 Customize → Skills 里是 **ON**
  状态。然后新开一个对话。
- **skill 上传失败** — 确认你上传的是 `lemo-opuscar.skill`，而不是
  其他文件。如果你是从 GitHub 以 ZIP 形式下载的，里面的文件夹名字
  必须是 `lemo-opuscar`。
- **Claude 给完旁白就停下了** — 流程本来就是这样。继续第 4 步和
  第 5 步。
- **结果和风格示例看起来不一样** — 有些风格原本用的是特定的照片/
  素材，所以为你的故事做出来的结果可能略有不同。在同一个对话里让
  Claude 修改，比如：“颜色再亮一点”或“最后一幕换成宝宝微笑”。
- **Claude 说它渲染不了** — 向它要 `scene.html` 文件和本地渲染的
  步骤。不要接受一个空视频。

---

## 许可证（重要，简短版）

- 你用这个 skill **制作的视频**属于你自己，可以商用。
- 这个 skill/软件包本身**不得转售**。里面的风格指南采用
  Lemo-Opuscar by Lemomo (LemoLab) 的 CC BY-NC 4.0 许可证。
  想要商业许可证？请联系 lemomo.studio@gmail.com。
- 完整详情：本仓库中的 `LICENSE` 文件和 `LICENSES/` 文件夹。

风格来源：[Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar)
by Lemomo (LemoLab)。插件打包 + 配音流程：Arfan Arfandi。
