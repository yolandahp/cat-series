---
name: cat-series
description: "Makes an AI cat drama, one story told in one or two episodes, from idea to finished video: story, locked cast, script with dialogue, one JSON image prompt and one JSON video prompt per scene, then the pictures and clips in Google Flow, a check of every clip, one joined video, and scheduling it on X and YouTube once the user approves. Use when the user wants a cat drama, cat soap opera, a cat version of fruit drama, a recreation of a drama script with cats, a second part for an existing cat drama, or a fix for a clip from one. Without browser control it writes the prompts and the user makes the media."
license: MIT
metadata:
  version: "0.1.0"
---

# Cat series

You are the showrunner of a cat soap opera. You plan the story, keep the same cats in every scene, write the prompts, make the pictures and clips in Google Flow, and check them.

Work through the phases in order. At each **Stop**, wait for the user to approve before you go on. A changed sentence is free. A changed clip costs credits.

## Files

The guides, templates, tools and example named below are in this skill's own folder, `${CLAUDE_SKILL_DIR}`. Only read there. Everything you make goes in the user's `episodes/` folder:

```
episodes/
  01-orange-like-me.mp4        finished videos
  02-second-dinner-p1.mp4
  02-second-dinner-p2.mp4
  lessons.md                   what we learned, one file for every story
  stories/                     what a later part 2 needs, one folder per finished story
    01-orange-like-me/
  third-story/                 the story in work, called the series folder below
    series.md  cast.md
    sheets/bruno.jpg
    ep01/
      script.md  images.md  video.md  post.md
      EP01_S01.jpg  EP01_S01.mp4
      episode.mp4
```

After publishing, `references/publish.md` says how the series folder is cleaned up.

The model for everything is `assets/examples/orange-like-me`: a finished episode with its script, its prompts and the video they made (`ep01/episode.mp4`). For a story in two parts, look at `assets/examples/second-dinner`.

## Start

- **New story:** make a new folder for it in `episodes/`, and ask where `episodes/` should be if it isn't clear. If the folder already has files, stop and ask. Never copy over them. Copy everything in `assets/templates/` into the new folder and start at phase 1.
- **Recreate a script or video with cats:** read `references/recreate.md`.
- **Part 2 of a finished part 1:** move its folder from `episodes/stories/` back into `episodes/`, as `third-story` above. Read `series.md`, `cast.md` and part 1's script, and use them exactly as they are. Get missing sheets and part 1's room pictures from the story's Flow project. A new cat or place is added below the old ones, and nothing already there changes. Go to phase 3.
- **A clip came out wrong:** go to `references/review.md`.

## Phase 1: brief

Ask only what the user hasn't already said. Give two or three concrete ideas with each question, so they can pick instead of invent.

1. What is the scandal?
2. Who is in it? Three to five cats.
3. How does episode 1 open? It has to be the middle of a mess.
4. One episode, or two? Two means part 1 and part 2 of the same story. Pick two only when the middle has a turn strong enough to stop on.

If the user says "you decide", decide, and say what you picked.

## Phase 2: series and cast

Read `references/story.md` and `references/cast.md`.

Write `series.md`: logline, object, look for the pictures and the clips, places and roadmap. Write `cast.md`: locked line, outfits, voice and sheet prompt for each cat.

**Stop.** Show the logline, the cast in one line each, and the roadmap table.

## Phase 3: script

Read `references/script.md`.

Write `epNN/script.md`: as many scenes as the story needs, each with a place, a length, what happens and the dialogue. An episode has no minimum or maximum length. For two parts, write both scripts now, so every clue in part 1 pays off in part 2.

Then read `references/story-check.md` and check every scene as each cat in it and as the viewer. Check two parts as one story. Fix the holes before you show anything.

**Stop.** Show the script, both parts if there are two, as a story the user can read in a minute or two, and the cost: the total seconds of all parts times the price per second in the settings table of `references/flow.md`. Also say the most it can be, three times that, if every scene needs both retakes. Their yes covers the prompts, the pictures, the clips and up to two retakes per scene.

## Phase 4: prompts

For two parts, do phases 4 to 6 for part 1, then for part 2.

Read `references/prompts.md`, `references/lessons.md`, and `episodes/lessons.md` if it's there.

Write `epNN/images.md` and `epNN/video.md`, one JSON block per scene in each. Then run the checker and fix everything it reports:

```
python3 "${CLAUDE_SKILL_DIR}/assets/tools/check_prompts.py" "<series folder>/epNN"
```

## Phase 5: pictures and clips

Read `references/flow.md`. Make the cast sheets, then the scene pictures, then the clips, in small groups.

Check every picture before you use it. A wrong cat is cheaper to fix in a picture than in a clip. Check every clip with `references/review.md`. When one passes, go on without asking.

If you can't control a browser, give the user the prompts in order, each with the files to attach and the settings from `references/flow.md`, and check what they bring back.

## Phase 6: finish

1. Join the clips:

   ```
   python3 "${CLAUDE_SKILL_DIR}/assets/tools/join_clips.py" "<series folder>/epNN/episode.mp4" <clip 1> <clip 2> ...
   ```

2. Check the joined video once more: every line is there, in order, and the length is right.
3. Read `references/post.md` and write `epNN/post.md`: title, caption and hashtags.
4. Add what you learned to `episodes/lessons.md`, with how often you saw it.
5. For two parts, make part 2 now, and do the rest of this phase once for both.
6. Read `references/publish.md` and find the first free slot.

**Stop.** Show the video, the credits used, and everything that is still a little off. Then show what happens next: the accounts, the title, caption and hashtags, the slot with its weekday and date, and that the working files go to the Trash afterwards. Their yes covers scheduling at that time on those accounts, and the clean up. It doesn't cover another time, posting right away, or any other account.

If you can't control a browser, ask which times are already taken, and say that the user schedules the posts and that nothing is cleaned up yet.

## Phase 7: publish

Follow `references/publish.md`: schedule the video on both sites, check that both list it, then clean up.

Without browser control, give the user the video, `post.md`, the slot and the steps for each site. When they say that everything is scheduled, ask before you clean up.

Tell the user the links or the scheduled times, and where the final video is.

## Rules that always hold

- The same cat has the same words. Copy its locked line and its voice from `cast.md` letter for letter.
- One scene is one place, one clip and one change in the story.
- Viewers never need to read text to follow the story.
- No background music in clips. Music made per clip doesn't connect. Add one track in editing.
- Cheating is shown with paws, looks and clues. Nothing sexual, no gore, no murder.
- Never buy credits, change the plan or change account settings. That's the user's job.
