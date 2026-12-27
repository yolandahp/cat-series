<div align="center">

# Cat Series

A Claude Code skill that writes the story, keeps the same cats in every scene, makes the clips in Google Flow, checks every one, and schedules the finished video on X and YouTube.

[![Version](https://img.shields.io/badge/version-0.1.0-f08a24?style=flat-square)](.claude-plugin/plugin.json)
[![License: MIT](https://img.shields.io/badge/license-MIT-3fa34d?style=flat-square)](LICENSE)
[![Claude Code](https://img.shields.io/badge/skill%20for-Claude%20Code-5b2c0c?style=flat-square)](#install)
[![Google Flow](https://img.shields.io/badge/clips%20made%20in-Google%20Flow-63b9f2?style=flat-square)](#stack)

[Examples](#examples) · [Features](#features) · [How it works](#how-it-works) · [Install](#install) · [Stack](#stack)

</div>

## Examples

<table>
<tr>
<td width="32%"><img src="docs/sneeze.gif" width="100%" alt="An orange kitten sneezes, a huge cloud of orange powder fills the room, and the kitten is grey"></td>
<td>

### Orange Like Me

*One episode, 58 seconds*

A proud orange husband can't wait for his orange son. He doesn't know what his wife and his boss do during his night shifts.

> **MOCHI:** "What are you doing?"<br>
> **PEACHES:** "Giving my husband a son."

[Video](assets/examples/orange-like-me/ep01/episode.mp4) · [Script](assets/examples/orange-like-me/ep01/script.md) · [Cast](assets/examples/orange-like-me/cast.md) · [Image prompts](assets/examples/orange-like-me/ep01/images.md) · [Video prompts](assets/examples/orange-like-me/ep01/video.md)

</td>
</tr>
</table>

<p align="center">
  <img src="docs/orange-like-me.jpg" width="100%" alt="Six frames: a nurse cat stares at a grey newborn, the mother rubs orange cheese powder on it, the orange father beams at his orange son, his grey boss looks at the baby in horror, the baby sneezes, the father holds a grey kitten and looks heartbroken">
</p>
<p align="center"><sub><b>Orange Like Me.</b> The baby is grey, just like Dad's boss. Dad is at the door. Mum finds a bag of cheese puffs.</sub></p>

<table>
<tr>
<td width="32%"><img src="docs/splat.gif" width="100%" alt="A white cat in a pink dress throws a slice of pie, and it hits a ginger cat in the face"></td>
<td>

### Second Dinner

*Two parts, 42 seconds each*

A greedy husband says he goes running. Every evening he eats at Pearl's house instead. He doesn't know that she steals the pies from his own wife.

> **OTTO:** "So I never cheated! I only ate your pie!"<br>
> **ROSIE:** "You said I can't cook."

Part 1: [Video](assets/examples/second-dinner/ep01/episode.mp4) · [Script](assets/examples/second-dinner/ep01/script.md) · [Cast](assets/examples/second-dinner/cast.md) · [Image prompts](assets/examples/second-dinner/ep01/images.md) · [Video prompts](assets/examples/second-dinner/ep01/video.md)<br>
Part 2: [Video](assets/examples/second-dinner/ep02/episode.mp4) · [Script](assets/examples/second-dinner/ep02/script.md) · [Cast](assets/examples/second-dinner/cast.md) · [Image prompts](assets/examples/second-dinner/ep02/images.md) · [Video prompts](assets/examples/second-dinner/ep02/video.md)

</td>
</tr>
</table>

<p align="center">
  <img src="docs/second-dinner.jpg" width="100%" alt="Seven frames: a white cat crouches under a window with a pie on it, a tabby in a tracksuit eats, a ginger cat marches down a street with a wooden spoon, the tabby is caught, the ginger cat has pie on her face, an oven full of shoes, a plate with one green pea">
</p>
<p align="center"><sub><b>Second Dinner.</b> Otto says he's out running. Rosie finds him at Pearl's house, eating her own pie.</sub></p>

## Features

### Same cat, every scene

Every cat gets one locked sentence and one character sheet. The sentence goes into every prompt word for word, and the sheet is attached to every clip.

<p align="center">
  <img src="docs/pearl-sheet.jpg" width="100%" alt="Character sheet of Pearl, a white Persian cat in a pink dress and pearls, from the front, full body and from behind">
  <img src="docs/pearl-scenes.jpg" width="100%" alt="Five frames of the same white cat in five scenes: carrying a pie, serving it, protecting it, throwing it, and explaining herself">
</p>

### A story that survives a second look

Before you see the script, the skill reads every scene as each cat in it. *What do I know? What do I want? Would I really do this?* Then it reads it as a viewer who knows nothing. Holes get fixed while they're still free.

### A checker before you pay

A script compares every prompt with the cast and the story. It stops you when a cat's description changed, the wrong sheet is attached, a line is too long for its scene, or a word like *slowly* could turn the clip into slow motion.

### A real look at every clip

It goes through each clip as a sheet of frames, looks for extra paws, wrong faces, vanished props and hidden music, and makes a scene again when something is off. The three episodes here took 30 takes for 24 scenes.

<details>
<summary><b>See a real prompt</b>: the cheese puff scene</summary>

<br>

This is the prompt that made the scene, shortened. The scene picture and three character sheets were attached to it.

```json
{
  "scene": 6,
  "title": "Cheese",
  "prompt": "High-end cinematic 3D animation, very detailed, shallow depth of field. The same hospital room. Peaches, a chubby calico cat with an orange patch over her left eye and yellow eyes, in a pale blue hospital gown, leans over the crib with an open bag of cheese puffs in one front paw. Her other front paw is covered in bright orange cheese powder, and she rubs it quickly over the baby's face, again and again. [...] Peaches is desperate and very serious. Nobody smiles.",
  "dialogue": [
    {
      "character": "Mochi",
      "line": "What are you doing?",
      "emotion": "cheerful female voice, 45, fast, shocked"
    },
    {
      "character": "Peaches",
      "line": "Giving my husband a son.",
      "emotion": "young female voice, 28, warm, desperate, very serious"
    }
  ],
  "camera": {
    "shots": [
      "medium shot of Peaches rubbing the powder on, while Mochi speaks",
      "cut to a close-up of the baby's face, half grey and half orange, with only Peaches's one paw",
      "cut to a close-up of Peaches as she speaks"
    ],
    "motion": "urgent handheld"
  },
  "duration_seconds": 6
}
```

[Read the full prompt](assets/examples/orange-like-me/ep01/video.md)

</details>

## How it works

You approve three times. Everything between those stops runs by itself.

```mermaid
flowchart LR
    A[1 Brief] --> B[2 Story and cast] --> B1{{you approve}}
    B1 --> C[3 Script] --> C1{{you approve<br>script and cost}}
    C1 --> D[4 Prompts] --> E[5 Pictures and clips] --> F[6 Finish] --> F1{{you approve<br>video and post}}
    F1 --> G[7 Publish]
```

| Phase | What happens | You get |
|---|---|---|
| 1. Brief | four short questions, with ideas to pick from | a scandal |
| 2. Story and cast | one secret, one object that gives it away, three to five cats | `series.md`, `cast.md` |
| 3. Script | scenes with dialogue, checked as every cat and as a viewer | `script.md` |
| 4. Prompts | one picture prompt and one video prompt per scene, then the checker | `images.md`, `video.md` |
| 5. Pictures and clips | made in Google Flow in your browser, up to two retakes per scene | every clip |
| 6. Finish | clips joined, title, caption and hashtags written | `episode.mp4`, `post.md` |
| 7. Publish | scheduled on X and YouTube, with their AI labels on | a post that goes out by itself |

## Install

You need the tools under [Stack](#stack). Then, in Claude Code:

```
/plugin marketplace add yolandahp/cat-series
```
```
/plugin install cat-series@cat-series
```

Or copy it as a skill:

```bash
git clone https://github.com/yolandahp/cat-series ~/.claude/skills/cat-series
```

Then bring a scandal:

> *"Make a cat drama about a wife who finds a second food bowl in her husband's car."*

Or bring nothing: *"Make a cat drama. You decide."*

## Stack

| Tool | What it does here |
|---|---|
| Claude Code | writes the story, the script and the prompts, and runs everything else |
| [Claude in Chrome](https://code.claude.com/docs/en/chrome) | works in Google Flow, X and YouTube, signed in as you |
| Google Flow | makes the pictures with Nano Banana 3 and the clips with Omni 1.2 Flash |
| Python 3.9 or newer | runs the prompt checker and the clip joiner, no packages |
| [ffmpeg](https://ffmpeg.org/download.html) | joins the clips, and turns them into frames to check |

Without Claude in Chrome, the skill writes everything and you make the clips and the posts yourself.
