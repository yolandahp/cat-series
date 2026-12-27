# Review

Check every clip before you use it. Look and listen first, then decide. Don't rewrite a prompt from a guess.

## Look at the evidence

Frames, four per second:

```
ffmpeg -y -i EP01_S03.mp4 -vf "fps=4,scale=200:-1,tile=7x6" -frames:v 1 EP01_S03-frames.jpg
```

Name the picture after its clip, so you never judge one clip by another. It holds 42 frames, enough for the longest clip (10 seconds).

Zoom in on anything odd at full size before you call it wrong. Small frames lie.

Sound, as a picture:

```
ffmpeg -y -i EP01_S03.mp4 -lavfi "aformat=channel_layouts=mono,aresample=4000,showspectrumpic=s=600x256:legend=0:scale=log:drange=70" EP01_S03-sound.png
```

Voices are wavy lines. Long, flat, level lines are held notes, which means music. Short flat dashes are usually a machine beeping.

Words: transcribe the clip with any speech-to-text tool you have, and compare it to the script.

## Pass or fail

1. **Story:** cover the script. Can someone tell what happened? Does each face fit the moment?
2. **Cats:** the right number, fur and clothes, from the first frame to the last.
3. **Bodies:** four limbs, one tail, nothing passing through anything. Look hardest at close-ups of paws.
4. **Props:** none appears, doubles or vanishes.
5. **Mouths:** the right cat speaks, the words are right.
6. **Shots:** they follow the prompt's list.
7. **Sound:** no music.
8. **Room:** the same as in the other scenes there.

A clip fails when a viewer would notice it. Small misses are fine, but write them down and tell the user.

## Fix

Change only the sentence that caused it, then make the clip again. Two retakes at most. If the second one fails, stop and tell the user what you tried. The scene is probably too hard, so make it simpler in the script.

| What went wrong | What to change |
|---|---|
| The face shows the wrong feeling | Describe the ears, eyes and mouth. Say if the news is good or bad. Name what you don't want: "No smile" |
| Extra paws or a second cat | "In her own two front paws", "the only cat in the room", and where the camera is |
| The sweet, expected version of the scene came out | Say what doesn't happen: "She never puts the cake down" |
| A prop vanished or doubled | Say who holds it, and the exact number |
| It's in slow motion | Remove words like *slow* and *soft* from what the cats do |
| The wrong cat talks | Fewer lines, and "the other cat keeps its mouth closed" |
| The voice changed between scenes | Copy the voice from `cast.md` exactly |
| The room changed | Attach the first picture of that room, and add `room` |
| Music | Make it again, or keep it if it's faint and tell the user |
| A dead second at the start or end | Trim it |

When a fix works, add it to `episodes/lessons.md`.
