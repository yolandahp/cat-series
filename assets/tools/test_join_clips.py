import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from join_clips import find_problems, join


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "needs ffmpeg")
class JoinClipsTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.output = self.folder / "episode.mp4"

    def clip(self, name, colour, size="90x160", sound=True):
        path = self.folder / name
        command = ["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i", f"color={colour}:size={size}:rate=24:duration=1"]
        if sound:
            command += ["-f", "lavfi", "-i", "sine=duration=1.3"]
        subprocess.run(command + ["-pix_fmt", "yuv420p", str(path)], check=True)
        return path

    def colour_at(self, second):
        pixel = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(second), "-i", str(self.output), "-frames:v", "1",
                                "-vf", "scale=1:1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True)
        red, green, blue = pixel.stdout
        return "red" if red > blue else "blue"

    def test_keeps_order_and_length(self):
        clips = [self.clip("1.mp4", "red"), self.clip("2.mp4", "blue")]
        self.assertEqual(find_problems(self.output, clips), [])
        self.assertAlmostEqual(join(self.output, clips), 2, delta=0.1)
        self.assertEqual([self.colour_at(0.5), self.colour_at(1.5)], ["red", "blue"])

    def test_same_video_twice(self):
        first = self.clip("1.mp4", "red")
        second = Path(shutil.copy(first, self.folder / "2.mp4"))
        self.assertEqual(find_problems(self.output, [first, second]), ["2.mp4 is the same video as 1.mp4"])

    def test_different_sizes(self):
        clips = [self.clip("1.mp4", "red"), self.clip("2.mp4", "blue", size="180x320")]
        self.assertIn("same width and height", find_problems(self.output, clips)[0])

    def test_clip_without_sound(self):
        clips = [self.clip("1.mp4", "red"), self.clip("2.mp4", "blue", sound=False)]
        self.assertEqual(find_problems(self.output, clips), ["2.mp4 has no sound"])

    def test_missing_clip(self):
        self.assertIn("missing file", find_problems(self.output, [self.folder / "nope.mp4"])[0])

    def test_output_exists(self):
        clips = [self.clip("1.mp4", "red"), self.clip("2.mp4", "blue")]
        self.output.write_text("an older episode")
        self.assertEqual(find_problems(self.output, clips), [f"already there, move it or pick another name: {self.output}"])

    def test_output_folder_missing(self):
        clips = [self.clip("1.mp4", "red"), self.clip("2.mp4", "blue")]
        self.assertEqual(find_problems(self.folder / "nope" / "episode.mp4", clips), [f"no such folder: {self.folder / 'nope'}"])

    def test_output_is_not_mp4(self):
        clips = [self.clip("1.mp4", "red"), self.clip("2.mp4", "blue")]
        self.assertEqual(find_problems(self.folder / "episode", clips), ["the output name must end in .mp4: episode"])

    def test_broken_clip(self):
        broken = self.folder / "2.mp4"
        broken.touch()
        self.assertEqual(find_problems(self.output, [self.clip("1.mp4", "red"), broken]), ["2.mp4 is not a video that ffmpeg can read"])

    def test_clip_without_a_known_length(self):
        clips = [self.clip("1.mp4", "red"), self.clip("2.mkv", "blue")]
        self.assertEqual(find_problems(self.output, clips), ["2.mkv doesn't say how long it is, save it as .mp4"])

    def test_ffmpeg_missing(self):
        clips = [self.clip("1.mp4", "red"), self.clip("2.mp4", "blue")]
        with mock.patch.dict("os.environ", PATH=""):
            self.assertEqual(find_problems(self.output, clips), ["ffmpeg is not installed: https://ffmpeg.org/download.html"])

    def test_failed_join_leaves_no_episode(self):
        clips = [self.clip("1.mp4", "red"), self.clip("2.mp4", "blue")]
        with mock.patch("join_clips.MAX_DRIFT_SECONDS", -1), self.assertRaisesRegex(SystemExit, "add up to 2.0 seconds"):
            join(self.output, clips)
        self.assertFalse(self.output.exists())


if __name__ == "__main__":
    unittest.main()
