# Cast

Phase 2. The same cat has to look the same in every clip, and each clip is made from nothing.

## Locked line

Each cat gets one line in a `text` block in `cast.md`: its name in capitals, a colon, then its locked words. Every prompt copies those words letter for letter.

```text
BRUNO: a big, round orange tabby tomcat with a white chin and green eyes
```

Order: size and shape, coat, one face detail, eyes. Only the body, about 15 words. No clothes and no mood, because those change.

## Outfits

List each cat's outfits under its locked line. Give each a short name (work, home, sleep) and use the same words every time. Change clothes only when the place or the time changes.

## Voice

One line, such as "deep male voice, 35, warm and strong". It goes in front of the mood in every line that cat speaks, in the same words, because each clip makes its voice again from nothing. Give two cats in the same scene voices that are easy to tell apart.

## Choosing the cats

- **Default look:** big and chubby. No skinny cats and no black cats. Young kittens are fine.
- **Every cat has a different coat,** unless the story needs two that match. Cover the faces: you should still know who is who.
- **Glasses never cover the eyes.**
- **Three to five cats in the story, one to three in a scene.** Models lose count after that.

## Sheet prompt

One picture per cat, made once per story, then attached every time that cat appears.

```
Character sheet of one cat, three views side by side on a plain light grey background: head and shoulders from the front, full body from the front, full body from behind. The cat stands upright on its back legs like a person. The same cat, same fur and same outfit in all three views.

[locked line]

Outfit: [the outfit it wears most].

[Pictures look from series.md]

One cat only, whole head visible in every view, no text, no logo, no watermark.
```

Save it as `sheets/<name>.jpg`, or `.png` if that's what Flow gave you. A newborn can't stand, so its sheet is one picture of it lying down.

If the first picture is wrong, fix the locked line and make the sheet again before anything else is made. After part 1 is out, don't replace a sheet.
