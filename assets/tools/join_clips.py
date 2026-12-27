#!/usr/bin/env python3
"""Join an episode's clips into one video, in the order given. Needs ffmpeg.

Usage: python3 join_clips.py <output.mp4> <clip1.mp4> <clip2.mp4> ...
"""
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

MAX_DRIFT_SECONDS = 0.2


def probe(path, stream, entry):
    """Return the value, or an empty string when the file or the stream can't be read."""
    result = subprocess.run(["ffprobe", "-v", "error", "-select_streams", stream, "-show_entries", f"stream={entry}",
                             "-of", "csv=p=0", str(path)], capture_output=True, text=True)
    return result.stdout.strip()


def find_problems(output, clips):
    if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
        return ["ffmpeg is not installed: https://ffmpeg.org/download.html"]
    problems = [f"missing file: {clip}" for clip in clips if not clip.is_file()]
    if output.suffix != ".mp4":
        problems.append(f"the output name must end in .mp4: {output.name}")
    if not output.parent.is_dir():
        problems.append(f"no such folder: {output.parent}")
    if output.exists():
        problems.append(f"already there, move it or pick another name: {output}")
    if problems:
        return problems

    sizes = {clip: probe(clip, "v:0", "width,height") for clip in clips}
    problems = [f"{clip.name} is not a video that ffmpeg can read" for clip in clips if not sizes[clip]]
    if problems:
        return problems
    seen = {}
    for clip in clips:
        digest = hashlib.sha256(clip.read_bytes()).hexdigest()
        if digest in seen:
            problems.append(f"{clip.name} is the same video as {seen[digest]}")
        seen[digest] = clip.name
    if len(set(sizes.values())) > 1:
        problems.append("the clips don't all have the same width and height")
    for clip in clips:
        if not probe(clip, "a:0", "codec_name"):
            problems.append(f"{clip.name} has no sound")
        if probe(clip, "v:0", "duration") in ("", "N/A"):
            problems.append(f"{clip.name} doesn't say how long it is, save it as .mp4")
    return problems


def join(output, clips):
    """Join the clips and return the length in seconds."""
    lengths = [float(probe(clip, "v:0", "duration")) for clip in clips]
    # The output gets its real name only after the length check, so a bad join never looks finished.
    unchecked = output.with_name(f"{output.stem}.unchecked.mp4")
    command, prepared, streams = ["ffmpeg", "-nostdin", "-v", "error", "-y"], "", ""
    for number, (clip, length) in enumerate(zip(clips, lengths)):
        command += ["-i", str(clip)]
        # Sound is often a few frames longer than the picture. Cut it to fit, or the voices drift.
        prepared += (f"[{number}:v]setsar=1,format=yuv420p[v{number}];"
                     f"[{number}:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{length}[a{number}];")
        streams += f"[v{number}][a{number}]"
    graph = f"{prepared}{streams}concat=n={len(clips)}:v=1:a=1[v][a]"
    result = subprocess.run(command + ["-filter_complex", graph, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "16",
                                       "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(unchecked)],
                            capture_output=True, text=True)
    if result.returncode:
        sys.exit(f"ffmpeg could not join the clips:\n{result.stderr.strip()}")
    joined = float(probe(unchecked, "v:0", "duration"))
    if abs(joined - sum(lengths)) > MAX_DRIFT_SECONDS:
        sys.exit(f"the clips add up to {sum(lengths):.1f} seconds but the video has {joined:.1f}, look at {unchecked}")
    unchecked.rename(output)
    return joined


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    output, *clips = map(Path, sys.argv[1:])
    problems = find_problems(output, clips)
    if problems:
        sys.exit("\n".join(problems))
    print(f"OK: {len(clips)} clips, {join(output, clips):.1f} seconds, {output}")


if __name__ == "__main__":
    main()
