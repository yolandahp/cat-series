#!/usr/bin/env python3
"""Check one episode's image and video prompts before any clip is made.

Usage: python3 check_prompts.py <series folder>/epNN
Reads series.md and cast.md in the series folder, and script.md, images.md and video.md in the episode folder.
"""
import json
import re
import sys
from pathlib import Path, PurePosixPath

SECONDS = range(4, 11)
MAX_WORDS_PER_SECOND = 2.5
MAX_CATS = 3
MAX_SHOTS = 3
# Only words for how a cat moves. "Soft light" is fine, and so is a slow camera.
SLOW_MOTION_WORDS = re.compile(r"\b(slow|slowly|gentle|gently|softly|dreamy)\b", re.I)

KINDS = {str: "text", int: "a whole number", list: "a list [ ]", dict: "a block { }"}
IMAGE_FIELDS = {"scene_id": str, "task": str, "aspect_ratio": str, "look": str, "shot": str, "characters": list,
                "outfits": list, "first_moment": str, "place": str, "lighting": str, "avoid": str}
VIDEO_FIELDS = {"scene": int, "title": str, "prompt": str, "dialogue": list, "camera": dict, "lighting": str,
                "duration_seconds": int, "consistency": str, "sound": str}
CAMERA_FIELDS = {"shots": list, "motion": str}
LINE_FIELDS = {"character": str, "line": str, "emotion": str}
SCRIPT_LINE = re.compile(r'^([^*:(\n]+?) *(?:\([^\n]*?\))?: *["“](.+)["”] *$', re.M)


def load_looks(text):
    """Return the look for pictures and the look for clips from series.md, or None."""
    looks = [re.search(rf"\*\*{name}:\*\* *(\S.*)", text) for name in ("Pictures", "Clips")]
    return [look.group(1).strip() for look in looks] if all(looks) else None


def load_cast(text):
    """Return {name: (locked words, voice or None)} from cast.md."""
    cast = {}
    for section in re.split(r"^## ", text, flags=re.M)[1:]:
        locked = re.search(r"^```text\n([^:\n]+): (.+?)\n```", section, re.S | re.M)
        if locked:
            voice = re.search(r"^- \*\*Voice:\*\* *(.+)$", section, re.M)
            cast[locked.group(1)] = (locked.group(2).strip(), voice and voice.group(1).strip())
    return cast


def find_unread_lines(body, cast):
    """Return the lines that start like dialogue but aren't written as NAME (mood): "words"."""
    unread = []
    for line in body.splitlines():
        start = re.match(r"[\s*_>-]*([^*_:(]+?)[\s*_]*(?:\([^)]*\))?[\s*_]*:", line)
        looks_like_a_cat = start and (start.group(1).isupper() or start.group(1).upper() in cast)
        if looks_like_a_cat and not SCRIPT_LINE.match(line):
            unread.append(line.strip())
    return unread


def load_script(text, cast, errors):
    """Return [(seconds, [(NAME, line), ...]), ...], one item per scene."""
    parts = re.split(r"^## Scene (\d+)", text, flags=re.M)
    numbers = [int(number) for number in parts[1::2]]
    if numbers != list(range(1, len(numbers) + 1)):
        errors.append(f"script.md: scenes must be numbered 1, 2, 3 and so on, found {', '.join(map(str, numbers))}")
    if not numbers:
        errors.append("script.md: no scenes found, start each one with '## Scene 1: title'")
    script = []
    for number, body in zip(numbers, parts[2::2]):
        length = re.search(r"^\*\*Length:\*\* *(\d+)\b(?!\.\d)", body, re.M)
        if not length:
            errors.append(f"script.md, scene {number}: write **Length:** and the seconds")
        for line in find_unread_lines(body, cast):
            errors.append(f'script.md, scene {number}: write the line as NAME (mood): "words", found {line}')
        script.append((length and int(length.group(1)), [(name.upper(), line) for name, line in SCRIPT_LINE.findall(body)]))
    return script


def load_scenes(text, filename, errors):
    """Return [(scene, attached files, file to save), ...]. The files stand above each block."""
    scenes = []
    end = 0
    for number, block in enumerate(re.finditer(r"^```json\n(.*?)^```", text, re.S | re.M), 1):
        above = text[end:block.start()]
        end = block.end()
        attached, saved = ([PurePosixPath(name) for line in re.findall(rf"^{label}:(.*)$", above, re.M)
                            for name in re.findall(r"`([^`]+)`", line)] for label in ("Attach", "Save as"))
        try:
            scene = json.loads(block.group(1))
        except json.JSONDecodeError as error:
            errors.append(f"{filename}, block {number}: not valid JSON ({error})")
            continue
        if isinstance(scene, dict):
            scenes.append((scene, attached, saved))
        else:
            errors.append(f"{filename}, block {number}: must be one {{ }} block")
    return scenes


def has_fields(block, fields, label, errors):
    """Report missing, empty and wrong kinds of values. Only the dialogue may be empty."""
    found = []
    missing = fields.keys() - block.keys()
    if missing:
        found.append(f"{label}: missing {', '.join(sorted(missing))}")
    for name, kind in fields.items():
        if name in missing:
            continue
        if type(block[name]) is not kind:
            found.append(f"{label}: {name} must be {KINDS[kind]}")
        elif not block[name] and name != "dialogue":
            found.append(f"{label}: {name} is empty")
    errors += found
    return not found


def check_files(attached, saved, scene_id, pictured, cast, label, errors):
    if [path.stem for path in saved] != [scene_id]:
        errors.append(f"{label}: save it as {scene_id}")
    if not attached:
        errors.append(f"{label}: write an Attach line above the block")
        return
    missing = [name for name in cast if name in pictured]
    for path in attached:
        if path.parent.name != "sheets":
            continue
        # A cat can have more than one sheet, like kitten.jpg and kitten-orange.jpg. The longest name that fits owns it.
        owners = [name for name in cast if f"{path.stem.lower()}-".startswith(f"{name.lower().replace(' ', '-')}-")]
        owner = max(owners, key=len, default=None)
        if not owner:
            errors.append(f"{label}: {path} belongs to nobody in cast.md")
        elif owner not in pictured:
            errors.append(f"{label}: {path} is attached, but {owner.title()} isn't in the picture")
        elif owner in missing:
            missing.remove(owner)
    errors += [f"{label}: attach the sheet of {name.title()}" for name in missing]


def check_room(scene, attached, label, errors):
    if not attached:
        return
    starts_with_picture = attached[0].parent.name != "sheets"
    if "room" in scene and not starts_with_picture:
        errors.append(f"{label}: it has a room, so the first attached file must be the picture of that room")
    if starts_with_picture and "room" not in scene:
        errors.append(f"{label}: {attached[0]} is attached, so write room")


def check_image(scene, scene_id, cast, look, label, errors):
    if not has_fields(scene, IMAGE_FIELDS, label, errors):
        return
    if scene["scene_id"] != scene_id:
        errors.append(f"{label}: scene_id is {scene['scene_id']}, it must be {scene_id}")
    if scene["aspect_ratio"] != "9:16":
        errors.append(f"{label}: aspect_ratio must be 9:16")
    if scene["look"] != look:
        errors.append(f"{label}: look must be the picture look from series.md")
    if len(scene["characters"]) > MAX_CATS:
        errors.append(f"{label}: {len(scene['characters'])} cats, use 1 to {MAX_CATS}")
    locked = {f"{name}: {words}" for name, (words, _) in cast.items()}
    for line in scene["characters"]:
        if line not in locked:
            errors.append(f"{label}: not a locked line from cast.md: {str(line)[:50]}")


def check_dialogue(scene, cast, script_lines, label, errors):
    lines = scene["dialogue"]
    for number, line in enumerate(lines, 1):
        if not isinstance(line, dict):
            errors.append(f"{label}: line {number}: must be {KINDS[dict]}")
            return
    if not all([has_fields(line, LINE_FIELDS, f"{label}: line {number}", errors) for number, line in enumerate(lines, 1)]):
        return

    if len(lines) != len(script_lines):
        errors.append(f"{label}: lines of dialogue: {len(script_lines)} in script.md, {len(lines)} here")
    for number, (line, (name, words)) in enumerate(zip(lines, script_lines), 1):
        if (line["character"].upper(), line["line"]) != (name, words):
            errors.append(f"{label}: line {number} is {line['character']}: {line['line']} "
                          f"The script has {name.title()}: {words}")

    for line in lines:
        who = line["character"]
        if who.upper() not in cast:
            errors.append(f"{label}: {who} speaks but isn't in cast.md")
            continue
        voice = cast[who.upper()][1]
        if not voice:
            errors.append(f"{label}: {who} speaks but has no voice in cast.md")
        elif not line["emotion"].startswith(voice):
            errors.append(f"{label}: {who}'s emotion must start with the voice from cast.md: {voice}")
    count = sum(len(line["line"].split()) for line in lines)
    if count > scene["duration_seconds"] * MAX_WORDS_PER_SECOND:
        errors.append(f"{label}: {count} words don't fit in {scene['duration_seconds']} seconds")


def is_named(name, prompt):
    # A capital first letter, so a cat called Boss isn't found in "her boss".
    return any(found[0].isupper() for found in re.findall(rf"\b{re.escape(name)}\b", prompt, re.I))


def check_video(scene, number, cast, look, pictured, script_scene, label, errors):
    if not has_fields(scene, VIDEO_FIELDS, label, errors):
        return
    if not has_fields(scene["camera"], CAMERA_FIELDS, f"{label}: camera", errors):
        return
    seconds, script_lines = script_scene
    prompt = scene["prompt"]
    if scene["scene"] != number:
        errors.append(f"{label}: scene is {scene['scene']}, it must be {number}")
    if scene["duration_seconds"] not in SECONDS:
        errors.append(f"{label}: duration must be {SECONDS[0]} to {SECONDS[-1]} seconds")
    if scene["duration_seconds"] != seconds:
        errors.append(f"{label}: duration_seconds is {scene['duration_seconds']}, script.md says {seconds}")
    if len(scene["camera"]["shots"]) > MAX_SHOTS:
        errors.append(f"{label}: {len(scene['camera']['shots'])} shots, use 1 to {MAX_SHOTS}")
    if "no background music" not in scene["sound"].lower():
        errors.append(f"{label}: sound must say 'No background music'")
    if not prompt.startswith(look):
        errors.append(f"{label}: prompt must start with the clip look from series.md")

    own_words = prompt.removeprefix(look)
    for name, (words, _) in cast.items():
        own_words = own_words.replace(words, "")
        if words in prompt and name not in pictured:
            errors.append(f"{label}: {name.title()} is in the clip but not in the picture")
        elif is_named(name, prompt) and name not in pictured:
            errors.append(f"{label}: {name.title()} is named but isn't in the picture. "
                          "Leave the name out, or add the cat to both prompts")
        elif is_named(name, prompt) and words not in prompt:
            errors.append(f"{label}: {name.title()} is named without the locked words from cast.md")
    found = SLOW_MOTION_WORDS.search(own_words)
    if found:
        errors.append(f"{label}: '{found.group()}' can turn into slow motion")
    check_dialogue(scene, cast, script_lines, label, errors)


def check_episode(folder):
    """Return the problems found and the length of the episode in seconds."""
    folder = Path(folder).resolve()
    if not re.fullmatch(r"ep\d\d", folder.name):
        return [f"the episode folder must be named like ep01, not {folder.name}"], 0
    paths = [folder.parent / "series.md", folder.parent / "cast.md"]
    paths += [folder / name for name in ("script.md", "images.md", "video.md")]
    missing = [str(path) for path in paths if not path.is_file()]
    if missing:
        return [f"missing file: {path}" for path in missing], 0
    series_text, cast_text, script_text, images_text, video_text = (path.read_text(encoding="utf-8") for path in paths)

    errors = []
    looks = load_looks(series_text)
    if not looks:
        errors.append("series.md: write the look for **Pictures:** and **Clips:**")
    cast = load_cast(cast_text)
    script = load_script(script_text, cast, errors)
    images = load_scenes(images_text, "images.md", errors)
    videos = load_scenes(video_text, "video.md", errors)
    if not errors:
        for filename, scenes in (("images.md", images), ("video.md", videos)):
            if len(scenes) != len(script):
                errors.append(f"{filename}: {len(scenes)} scenes, script.md has {len(script)}")
    if errors:
        return errors, 0  # Without matching scenes, every check below would only repeat the same problem.

    picture_look, clip_look = looks
    for number, (image_block, video_block, script_scene) in enumerate(zip(images, videos, script), 1):
        image, *image_files = image_block
        video, *video_files = video_block
        scene_id = f"{folder.name.upper()}_S{number:02}"
        characters = image.get("characters")
        pictured = {str(line).split(":")[0] for line in characters} if isinstance(characters, list) else set()
        check_image(image, scene_id, cast, picture_look, f"image {number}", errors)
        check_files(*image_files, scene_id, pictured, cast, f"image {number}", errors)
        check_room(image, image_files[0], f"image {number}", errors)
        check_files(*video_files, scene_id, pictured, cast, f"video {number}", errors)
        if video_files[0] and video_files[0][0].stem != scene_id:
            errors.append(f"video {number}: the first attached file must be this scene's picture, {scene_id}")
        check_video(video, number, cast, clip_look, pictured, script_scene, f"video {number}", errors)
    return errors, sum(seconds for seconds, _ in script)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    errors, seconds = check_episode(sys.argv[1])
    for error in errors:
        print(f"- {error}")
    if errors:
        sys.exit(f"{len(errors)} problem(s) found")
    print(f"OK: every check passed, {seconds} seconds in total")


if __name__ == "__main__":
    main()
