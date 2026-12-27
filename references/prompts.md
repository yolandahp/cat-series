# Prompts

Phase 4. One scene gets one image prompt and one video prompt, each in its own JSON block so it can be copied alone.

Above each block, outside the JSON, write the files to attach and the name to save under:

```
Attach: `EP01_S04.jpg`, `sheets/bruno.jpg`, `sheets/peaches.jpg`
Save as: `EP01_S04.mp4`
```

## Image prompt

The picture is the **first moment** of the scene, before anything happens. The clip starts from it, so a picture of the climax leaves nothing to move.

```json
{
  "scene_id": "EP01_S04",
  "task": "Create one new vertical 9:16 picture of this scene. The attached character sheets show only how each cat looks. Don't copy their layout or background.",
  "room": "The first attached picture is scene 3. Use the same room: same furniture, walls and windows. Don't copy its cats or their poses.",
  "aspect_ratio": "9:16",
  "look": "the Pictures look, copied from series.md",
  "shot": "size, height and side of the camera",
  "characters": ["locked line, copied from cast.md"],
  "outfits": ["Bruno: what he wears in this scene"],
  "first_moment": "where each cat is, what its paws hold, where it looks, its face",
  "place": "copied from series.md",
  "lighting": "the light of this scene",
  "avoid": "extra cats, people, text, logos, watermark"
}
```

Use `room` for every scene in a place we've already seen, and attach that picture first. Leave it out for the first picture of a room.

## Video prompt

Short on purpose. The picture already shows the room and the cats, so the prompt says who they are, what happens and how it's filmed.

```json
{
  "scene": 4,
  "title": "The orange crib",
  "prompt": "[The Clips look, copied from series.md.] [The place.] [Name, locked words, outfit, what the cat does, what its face shows.] [The next cat.]",
  "dialogue": [
    {"character": "Bruno", "line": "Orange crib, orange blanket. He'll look just like me!", "emotion": "his voice from cast.md, proud"},
    {"character": "Peaches", "line": "And if he doesn't?", "emotion": "her voice from cast.md, nervous"}
  ],
  "camera": {
    "shots": ["medium shot of Bruno painting and talking", "cut to a close-up of Peaches as her smile freezes and she speaks"],
    "motion": "light handheld"
  },
  "lighting": "Bright morning sunlight.",
  "duration_seconds": 6,
  "consistency": "Start from the attached scene picture. The other attached pictures show how each cat looks. Same character design, same outfits, same room in every shot.",
  "sound": "Dialogue and natural sounds of the scene only. No background music, no subtitles, no text."
}
```

- **`prompt`:** write a cat as its name, then its locked words: "Bruno, a big, round orange tabby tomcat with a white chin and green eyes, stands..."
- **`dialogue`:** the lines from `script.md`, same cat, same words, same order.
- **`emotion`:** the cat's voice from `cast.md` first, in the same words every time, then today's mood.
- **`shots`:** one to three, in order. Say "cut to" when you want a cut.
- **`duration_seconds`:** the scene's length from `script.md`.
- **`consistency` and `sound`** are the same in every scene.

## Writing it well

- **Show the feeling.** Name what the face does, and say if the news is good or bad for the cat. "Shocked" alone can come out as a happy smile.
- **Only ask for what you want to see.** "Close to tears" gives you tears.
- **Say whose paws hold a thing, and where the camera is,** whenever a shot is close to paws or a prop.
- **Say what must not happen** when the easy version of the scene would be wrong: "No smile and no tears."
- **Count things:** "one crib", "the only cat in the room".
- **One big move per shot.** The other cats hold still and react.
- *Slow* is fine for the camera, and *soft* for the light. Don't use *slow*, *gentle* or *soft* for what a cat does, because it can turn into slow motion.

`lessons.md` has what each of these is based on.
