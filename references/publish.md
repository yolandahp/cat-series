# Publish

Phase 7. Schedule the approved video on X and YouTube, then clean up. Buttons move, so take a screenshot before the first click on each site.

Both lists of steps were done once, on 2026-12-26, with `orange-like-me`.

## Slots

Three a day, in the user's own time zone: **12:00 am, 12:00 pm, 6:00 pm**.

1. Look at what is already scheduled: on X under **Drafts > Scheduled**, on YouTube in Studio's **Content** list.
2. Take the first slot that is at least 30 minutes away and free on both sites. Both get the same slot.
3. For two parts, part 1 takes the first free slot and part 2 the next one.
4. Schedule exactly the slot the user approved. If it's taken by now, or less than 10 minutes away, show the next free one and ask again.
5. Before you schedule on a site, check that the video isn't in its list already. If one site worked and the other didn't, only do the other one, in the same slot.

If the user posts on only one of the two sites, "both sites" below means that one.

12:00 am is the start of a day. The one after Saturday evening is Sunday, 12:00 am. Always write the slot with its weekday and date.

## File

Claude in Chrome uploads files of up to 10 MB. If `episode.mp4` is bigger, make a smaller copy for uploading and keep the original. The video bitrate is `75000 / seconds - 128`, so 1165 for 58 seconds:

```
ffmpeg -i episode.mp4 -c:v libx264 -preset slow -b:v 1165k -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart upload.mp4
```

Check that it is under 10 MB, has the same length, and still looks sharp.

If it looks bad, or the video is longer than 90 seconds, don't use a small copy. Open the site's upload window, ask the user to pick `episode.mp4` there, and go on when it's in.

## X

1. Check that the account shown is the user's channel.
2. Open a new post, add the video, and wait until it has finished uploading.
3. Type the caption and hashtags from `post.md`.
4. Tag icon (**Content Disclosures**): turn on **Made with AI**. Open the menu again and check for the tick, because the first click may not take.
5. Calendar icon (**Schedule post**): pick the day, type the time into its field, and check the time zone. Scrolling the page closes this window. Its **Schedule** button only sets the time, it doesn't send.
6. Read everything once more. The post must say "Will send on" with the right day and time, and the main button must say **Schedule**, not **Post**. Click it.
7. Open **Drafts > Scheduled** and check that the post is there with the right time.

## YouTube

1. Open YouTube Studio and check the channel name. The browser's first Google account may not be the one with the channel.
2. **Create > Upload videos**, and add the file.
3. Title and caption from `post.md`, with the hashtags at the end of the description. Replace the channel's default description if it has one.
4. Audience: **No, it's not made for kids**.
5. **Show more**, then **AI use: Yes**. [YouTube](https://support.google.com/youtube/answer/14328491) doesn't ask for it on animation, but we say it anyway. It doesn't limit the audience or earnings.
6. On the **Checks** page, the copyright check must find nothing.
7. Visibility: open **Schedule** and set the date, time and time zone. **Public** is chosen when the page opens, and **Publish** sits where **Next** was, so look before you click.
8. Check in the **Content** list that the video says **Scheduled**, with the right time.

## Clean up

Only when every part is in the scheduled list of both sites.

1. Move each final `episode.mp4` out of the series folder, into the folder above it, as `NN-name.mp4`: `01-orange-like-me.mp4`. `NN` is the next free number. Two parts share one number and end in `-p1` and `-p2`. Never replace a file that is already there.
2. Check that the moved videos play, then move the clips, pictures, `images.md`, `video.md`, `post.md` and `upload.mp4` to the Trash. Leave files the skill didn't make.
3. What's left is what a later part 2 needs: `series.md`, `cast.md`, `sheets/` and the scripts. Move that folder to `stories/NN-name/`, with the same number as the video.
4. Leave the Flow project.
5. Use the Trash, so a mistake can be undone. If there isn't one, ask before you delete for good.

When a part 2 is made later, it takes part 1's number. Rename part 1's video to end in `-p1`.

## Stop and tell the user when

- a site asks for a login, a code, a captcha, a payment or new terms
- the account or channel isn't the one the user named
- a site refuses the file, or its copyright check finds something
- a post went to only one of the two sites. Say which one, and don't clean up
