# Google Flow

Phase 5. How to make the pictures and clips. Buttons move, so take a screenshot before the first click of a session.

Prices and limits below are from [Google's credits page](https://support.google.com/flow/answer/16526234?hl=en), read on 2026-12-26.

## Settings

| | Pictures | Clips |
|---|---|---|
| Mode | Image | Video, Ingredients |
| Model | Nano Banana 3 | Omni 1.2 Flash |
| Shape | 9:16 for scenes, 16:9 for sheets | 9:16 |
| Size | 2k | 360p |
| Results | x1 | x1 |
| Length | | `duration_seconds` from the prompt |
| Cost shown | 0 credits | 1 credit per second (3 at 720p) |

Keep the Agent switch off. Before every clip, read the length and the credits in the settings. Moving the length slider can reset it.

Omni makes 360p clips up to 10 seconds. Paid plans can upscale those to 720p or 1080p for free, so test and finish in 360p, then download the good clips in 720p.

## Order

1. **New project** for each story. Both parts share it.
2. **Sheets.** One per cat, made once for the whole story. Download each to `sheets/`. If part 2 is made later in another project, upload those files instead of making new sheets. Rename each to a name you can search, like `BRUNO`. Flow names things by itself, and a clip often gets the same name as the picture it came from.
3. **Scene pictures, in rounds.** Round 1 is the first picture of every room. Round 2 is every scene that uses one of those as its room. Round 3 is the rest. Rename each to `EP01_S01`, `EP01_S02` and so on.
4. **Look at every picture full size.** Right cats, right clothes, right room, four limbs, nothing doubled.
5. **Clips, in groups of three or four.** Send one, set up the next while it renders, then check the whole group before you send another.

Attach in the order of the `Attach` line: the scene picture first, then the sheets of the cats in it. In the picker, check that you chose the image and not a clip with the same name.

Type the prompt as one line, because a line break can send it early.

## Speed

A clip renders in about a minute, and others render at the same time. The slow part is setting them up, so don't sit and wait for a render.

Don't send all of them at once. One mistake in the prompts would then cost every clip, and Google slows down accounts that make a lot in a day. If Flow says you're going too fast, stop and wait.

## Downloads

Download from the picture's or the clip's own page, with normal clicks. Chrome quietly blocks downloads that a script starts one after another. If a download doesn't arrive, open the page in a new tab and click again. Find the button by its name, because on a clip's page **Share** sits where a picture has **Download**. Upscale one clip at a time. Match each file to its scene by looking at it, not by its name. Then save it in the episode folder under the `Save as` name from the prompt file.

## Stop and tell the user when

- there aren't enough credits for the next group
- Flow asks for a login, a payment, a captcha or new terms
- the same generation fails twice. Google says credits for failed generations come back within an hour
