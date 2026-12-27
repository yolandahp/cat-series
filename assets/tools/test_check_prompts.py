import re
import shutil
import tempfile
import unittest
from pathlib import Path

from check_prompts import check_episode

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "orange-like-me"


class CheckEpisodeTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.series = Path(self.temp.name) / "series"
        shutil.copytree(EXAMPLE, self.series, ignore=shutil.ignore_patterns("*.mp4"))
        self.episode = self.series / "ep01"

    def edit(self, filename, pattern, new):
        path = self.series / filename
        text, count = re.subn(pattern, new, path.read_text(encoding="utf-8"), flags=re.S)
        self.assertGreater(count, 0, f"{pattern} not found in {filename}")
        path.write_text(text, encoding="utf-8")

    def problems(self):
        return check_episode(self.episode)[0]

    def problems_after(self, filename, old, new):
        path = self.episode / filename
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")
        return "\n".join(check_episode(self.episode)[0])

    def test_example_passes(self):
        self.assertEqual(check_episode(self.episode), ([], 58))

    def test_changed_cat_in_image(self):
        self.assertIn("not a locked line", self.problems_after("images.md", "yellow eyes", "blue eyes"))

    def test_changed_cat_in_video(self):
        self.assertIn("video 1: Peaches is named without the locked words",
                      self.problems_after("video.md", "yellow eyes", "blue eyes"))

    def test_changed_voice(self):
        self.assertIn("video 3: Peaches's emotion must start with the voice",
                      self.problems_after("video.md", "young female voice, 28, warm", "old female voice"))

    def test_line_not_in_script(self):
        self.assertIn("video 4: line 2 is Peaches: And if he isn't? The script has Peaches: And if he doesn't?",
                      self.problems_after("video.md", "And if he doesn't?", "And if he isn't?"))

    def test_line_dropped_from_the_video(self):
        self.edit("ep01/video.md", r',\s*\{\s*"character": "Peaches",\s*"line": "And if he[^}]*\}', "")
        self.assertEqual(self.problems(), ["video 4: lines of dialogue: 2 in script.md, 1 here"])

    def test_line_given_to_the_wrong_cat(self):
        self.edit("ep01/video.md", r'"character": "Bruno",(\s*"line": "Are you lonely[^}]*?)deep male voice, 35, warm and strong',
                  r'"character": "Peaches",\1young female voice, 28, warm')
        self.assertEqual(self.problems(), ["video 2: line 1 is Peaches: Are you lonely without me, honey? "
                                           "The script has Bruno: Are you lonely without me, honey?"])

    def test_script_line_without_a_mood_still_counts(self):
        self.edit("ep01/script.md", r"(Why:\*\* No words[^\n]*\n)", r'\1\nBRUNO: "Bless you."\n')
        self.assertEqual(self.problems(), ["video 9: lines of dialogue: 1 in script.md, 0 here"])

    def test_scene_dropped_from_both_prompt_files(self):
        for name in ("images.md", "video.md"):
            self.edit(f"ep01/{name}", r"## Scene 5:.*?(?=## Scene 6:)", "")
        self.assertEqual(self.problems(), ["images.md: 9 scenes, script.md has 10", "video.md: 9 scenes, script.md has 10"])

    def test_script_scenes_must_count_up_from_one(self):
        for name in ("script.md", "images.md", "video.md"):
            self.edit(f"ep01/{name}", r"## Scene 5:.*?(?=## Scene 6:)", "")
        self.assertEqual(self.problems(), ["script.md: scenes must be numbered 1, 2, 3 and so on, found 1, 2, 3, 4, 6, 7, 8, 9, 10"])

    def test_script_without_scenes(self):
        for name in ("script.md", "images.md", "video.md"):
            self.edit(f"ep01/{name}", r"## Scene 1:.*", "")
        self.assertEqual(self.problems(), ["script.md: no scenes found, start each one with '## Scene 1: title'"])

    def test_short_episode(self):
        for name in ("script.md", "images.md", "video.md"):
            self.edit(f"ep01/{name}", r"## Scene 2:.*", "")
        self.assertEqual(check_episode(self.episode), ([], 7))

    def test_long_episode(self):
        for name in ("script.md", "images.md", "video.md"):
            path = self.episode / name
            text = path.read_text(encoding="utf-8")
            scene = text[text.index("## Scene 10:"):]
            extra = scene.replace("Scene 10:", "Scene 11:").replace("EP01_S10", "EP01_S11").replace('"scene": 10', '"scene": 11')
            path.write_text(f"{text}\n{extra}", encoding="utf-8")
        self.assertEqual(check_episode(self.episode), ([], 65))

    def test_video_scenes_out_of_order(self):
        self.assertIn("video 2: scene is 3, it must be 2", self.problems_after("video.md", '"scene": 2,', '"scene": 3,'))

    def test_script_scene_without_a_length(self):
        self.edit("ep01/script.md", r"\*\*Length:\*\* 4 seconds\n", "")
        self.assertEqual(self.problems(), ["script.md, scene 9: write **Length:** and the seconds"])

    def test_picture_ids_from_another_episode(self):
        self.edit("ep01/images.md", r'"EP01_S01"', '"EP07_S01"')
        self.assertEqual(self.problems(), ["image 1: scene_id is EP07_S01, it must be EP01_S01"])

    def test_folder_name(self):
        renamed = self.episode.rename(self.series / "first")
        self.assertEqual(check_episode(renamed)[0], ["the episode folder must be named like ep01, not first"])

    def test_length_differs_from_the_script(self):
        self.edit("ep01/video.md", r'"duration_seconds": 5', '"duration_seconds": 6')
        self.assertIn("video 2: duration_seconds is 6, script.md says 5", self.problems())

    def test_changed_look_in_image(self):
        self.assertIn("image 1: look must be the picture look from series.md",
                      self.problems_after("images.md", "High-end 3D animated film", "Flat 2D cartoon"))

    def test_changed_look_in_video(self):
        self.assertIn("video 1: prompt must start with the clip look from series.md",
                      self.problems_after("video.md", "High-end cinematic 3D animation", "Flat 2D cartoon"))

    def test_series_without_a_look(self):
        self.edit("series.md", r"\*\*Clips:\*\*", "Clips:")
        self.assertEqual(self.problems(), ["series.md: write the look for **Pictures:** and **Clips:**"])

    def test_too_many_words_for_the_length(self):
        self.assertIn("video 1: 14 words don't fit in 5 seconds",
                      self.problems_after("video.md", '"duration_seconds": 7', '"duration_seconds": 5'))

    def test_clip_too_long(self):
        self.assertIn("video 1: duration must be 4 to 10 seconds",
                      self.problems_after("video.md", '"duration_seconds": 7', '"duration_seconds": 12'))

    def test_slow_action(self):
        self.assertIn("'slowly' can turn", self.problems_after("video.md", "throws his arms", "slowly throws his arms"))

    def test_slow_motion_check_skips_locked_words_and_light(self):
        for name in ("cast.md", "ep01/images.md", "ep01/video.md"):
            self.edit(name, "a white chin", "a slow white chin")
        self.edit("ep01/video.md", "A modern office\\.", "A modern office in soft light.")
        self.assertEqual(self.problems(), [])

    def test_slow_camera_is_allowed(self):
        self.assertEqual("", self.problems_after("video.md", "medium shot of Bruno hugging", "slow shot of Bruno hugging"))

    def test_too_many_shots(self):
        self.assertIn("video 1: 4 shots, use 1 to 3",
                      self.problems_after("video.md", '"cut to a close-up of Gus', '"wide shot",\n      "cut to a close-up of Gus'))

    def test_music_rule_missing(self):
        self.assertIn("No background music", self.problems_after("video.md", " No background music,", " No"))

    def test_image_without_outfits(self):
        self.assertIn("image 1: missing outfits", self.problems_after("images.md", '"outfits"', '"clothes"'))

    def test_empty_field(self):
        self.edit("ep01/images.md", r'"place": "A modern company office[^"]*"', '"place": ""')
        self.assertEqual(self.problems(), ["image 1: place is empty", "image 2: place is empty"])

    def test_wrong_kind_of_value(self):
        self.edit("ep01/video.md", r'"duration_seconds": 7', '"duration_seconds": "7"')
        self.assertEqual(self.problems()[0], "video 1: duration_seconds must be a whole number")

    def test_camera_as_text(self):
        self.edit("ep01/video.md", r'("scene": 9,.*?)"camera": \{.*?\}', r'\1"camera": "wide shot"')
        self.assertEqual(self.problems(), ["video 9: camera must be a block { }"])

    def test_shots_as_text(self):
        self.edit("ep01/video.md", r'("scene": 9,.*?)"shots": \[.*?\]', r'\1"shots": "pan"')
        self.assertEqual(self.problems(), ["video 9: camera: shots must be a list [ ]"])

    def test_dialogue_without_emotion(self):
        self.edit("ep01/video.md", r'"emotion": "deep male voice, 35, warm and strong, [^"]*tired"', '"mood": "tired"')
        self.assertEqual(self.problems(), ["video 2: line 1: missing emotion"])

    def test_block_that_is_a_list(self):
        self.edit("ep01/images.md", r"```json\n.*?\n```", "```json\\n[]\\n```")
        self.assertIn("images.md, block 1: must be one { } block", self.problems())

    def test_wrong_shape(self):
        self.assertIn("image 1: aspect_ratio must be 9:16",
                      self.problems_after("images.md", '"aspect_ratio": "9:16"', '"aspect_ratio": "16:9"'))

    def test_too_many_cats(self):
        cat = '    "MOCHI: a big, fluffy cream Persian cat with a flat face and copper eyes",\n'
        self.assertIn("image 1: 4 cats, use 1 to 3",
                      self.problems_after("images.md", '    "GUS: a very round', cat + '    "GUS: a very round'))

    def test_speaker_without_a_voice(self):
        self.edit("cast.md", r"- \*\*Voice:\*\* young female[^\n]*\n", "")
        self.assertIn("video 3: Peaches speaks but has no voice in cast.md", self.problems())

    def test_speaker_who_is_not_in_the_cast(self):
        self.edit("ep01/video.md", '"character": "Peaches"', '"character": "Rosie"')
        self.assertIn("video 3: Rosie speaks but isn't in cast.md", self.problems())

    def test_missing_key(self):
        self.assertIn("video 1: missing lighting", self.problems_after("video.md", '"lighting"', '"light"'))

    def test_scenes_out_of_step(self):
        self.assertIn("image 3: scene_id is EP01_S09, it must be EP01_S03",
                      self.problems_after("images.md", 'EP01_S03"', 'EP01_S09"'))

    def test_cat_missing_from_the_picture(self):
        self.assertIn("video 1: Gus is in the clip but not in the picture", self.problems_after(
            "images.md", '    "GUS: a very round grey', '    "XGUS: a very round grey'))

    def test_cat_named_off_screen(self):
        self.edit("ep01/video.md", "dark and empty\\.", "with a photo of Peaches on the wall.")
        self.assertEqual(self.problems(), ["video 2: Peaches is named but isn't in the picture. "
                                           "Leave the name out, or add the cat to both prompts"])

    def test_cat_named_in_capitals(self):
        self.edit("ep01/video.md", "Peaches, a chubby calico cat with an orange patch over her left eye and yellow eyes, in a white blouse with rolled-up sleeves and a dark pencil skirt, hugs", "PEACHES hugs")
        self.assertEqual(self.problems(), ["video 1: Peaches is named without the locked words from cast.md"])

    def test_sheet_of_the_wrong_cat(self):
        self.edit("ep01/images.md", r"Attach: `sheets/bruno.jpg`, `sheets/gus.jpg`", "Attach: `sheets/bruno.jpg`, `sheets/mochi.jpg`")
        self.assertEqual(self.problems(), ["image 1: sheets/mochi.jpg is attached, but Mochi isn't in the picture",
                                           "image 1: attach the sheet of Gus"])

    def test_sheet_missing_from_the_clip(self):
        self.edit("ep01/video.md", r"(Attach: `EP01_S02.jpg`), `sheets/bruno.jpg`", r"\1")
        self.assertEqual(self.problems(), ["video 2: attach the sheet of Bruno"])

    def test_sheet_of_nobody(self):
        self.edit("ep01/video.md", r"(Attach: `EP01_S02.jpg`, `sheets/bruno.jpg`)", r"\1, `sheets/rosie.jpg`")
        self.assertEqual(self.problems(), ["video 2: sheets/rosie.jpg belongs to nobody in cast.md"])

    def test_sheet_of_a_cat_whose_name_starts_like_another(self):
        self.edit("cast.md", "\\Z", "\n## GUS JUNIOR\n\n```text\nGUS JUNIOR: a small cat\n```\n")
        self.edit("ep01/video.md", r"`EP01_S01.jpg`, `sheets/bruno.jpg`, `sheets/gus.jpg`", "`EP01_S01.jpg`, `sheets/bruno.jpg`, `sheets/gus-junior.jpg`")
        self.assertEqual(self.problems(), ["video 1: sheets/gus-junior.jpg is attached, but Gus Junior isn't in the picture",
                                           "video 1: attach the sheet of Gus"])

    def test_clip_from_another_scenes_picture(self):
        self.edit("ep01/video.md", r"Attach: `EP01_S02.jpg`", "Attach: `EP01_S03.jpg`")
        self.assertEqual(self.problems(), ["video 2: the first attached file must be this scene's picture, EP01_S02"])

    def test_room_without_its_picture(self):
        self.edit("ep01/images.md", r"Attach: `EP01_S01.jpg`, ", "Attach: ")
        self.assertEqual(self.problems(), ["image 2: it has a room, so the first attached file must be the picture of that room"])

    def test_room_picture_without_room(self):
        self.edit("ep01/images.md", r'  "room": "The first attached picture is scene 1\.[^\n]*\n', "")
        self.assertEqual(self.problems(), ["image 2: EP01_S01.jpg is attached, so write room"])

    def test_no_attach_line(self):
        self.edit("ep01/video.md", r"Attach: `EP01_S02[^\n]*\n", "")
        self.assertEqual(self.problems(), ["video 2: write an Attach line above the block"])

    def test_two_clips_with_the_same_name(self):
        self.edit("ep01/video.md", r"Save as: `EP01_S03.mp4`", "Save as: `EP01_S02.mp4`")
        self.assertEqual(self.problems(), ["video 3: save it as EP01_S03"])

    def test_script_line_without_quotes(self):
        self.edit("ep01/script.md", r"(Why:\*\* No words[^\n]*\n)", r"\1\nBRUNO (surprised): Bless you.\n")
        self.assertEqual(self.problems(), ['script.md, scene 9: write the line as NAME (mood): "words", found BRUNO (surprised): Bless you.'])

    def test_script_line_with_a_bold_name(self):
        self.edit("ep01/script.md", r"(Why:\*\* No words[^\n]*\n)", r'\1\n**Bruno** (surprised): "Bless you."\n')
        self.assertEqual(self.problems(), ['script.md, scene 9: write the line as NAME (mood): "words", found **Bruno** (surprised): "Bless you."'])

    def test_length_that_is_not_a_whole_number(self):
        self.edit("ep01/script.md", r"\*\*Length:\*\* 4 seconds", "**Length:** 4.9 seconds")
        self.assertEqual(self.problems(), ["script.md, scene 9: write **Length:** and the seconds"])

    def test_gentle_action(self):
        self.assertIn("'gentle' can turn", self.problems_after("video.md", "hugs him back", "gives him a gentle hug"))

    def test_broken_json(self):
        self.assertIn("not valid JSON", self.problems_after("images.md", '"scene_id": ', '"scene_id" '))

    def test_missing_files(self):
        (self.series / "cast.md").unlink()
        self.assertIn("missing file", check_episode(self.episode)[0][0])


if __name__ == "__main__":
    unittest.main()
