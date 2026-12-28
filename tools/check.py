#!/usr/bin/env python3
"""Check a finished export against AGENTS.md, and make sheets for reviewing every second.

  tools/check.py concepts/01-x/output [--version v01] [--sheets /tmp/review] [--fps 4]

Checks format, length, audio, SRT timing and the cover. It cannot judge the picture:
use --sheets, look at every sheet, and watch the video before you call it reviewed.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path


def probe(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)])
    return json.loads(out)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("output")
    p.add_argument("--version", default="v01")
    p.add_argument("--sheets")
    p.add_argument("--fps", type=float, default=4)
    p.add_argument("--min", type=float, default=20)
    p.add_argument("--max", type=float, default=30)
    a = p.parse_args()
    out, bad = Path(a.output), []

    def check(ok, message):
        print(("ok    " if ok else "FAIL  ") + message)
        if not ok:
            bad.append(message)

    video = out / f"video-{a.version}.mp4"
    info = probe(video)
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    audio = [s for s in info["streams"] if s["codec_type"] == "audio"]
    length = float(info["format"]["duration"])
    check((v["width"], v["height"]) == (1080, 1920), f"size {v['width']}x{v['height']}")
    check(v["codec_name"] == "h264" and v["pix_fmt"] == "yuv420p", f"video {v['codec_name']} {v['pix_fmt']}")
    check(v["r_frame_rate"] in ("24/1", "30/1"), f"frame rate {v['r_frame_rate']}")
    check(all(s["codec_name"] == "aac" for s in audio), f"audio {[s['codec_name'] for s in audio] or 'none'}")
    check(a.min - 0.05 <= length <= a.max + 0.05, f"length {length:.2f}s (wanted {a.min:g} to {a.max:g})")
    print(f"      {int(info['format']['size']) / 1e6:.1f} MB")

    srt = (out / f"subtitles-{a.version}.srt").read_text(encoding="utf-8")
    times = [
        [int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000 for h, m, s, ms in re.findall(r"(\d+):(\d+):(\d+),(\d+)", line)]
        for line in srt.splitlines() if "-->" in line
    ]
    check(bool(times) and all(x < y for x, y in times), f"SRT has {len(times)} valid cues")
    check(all(x[1] <= y[0] for x, y in zip(times, times[1:])), "SRT cues do not overlap")
    check(not times or times[-1][1] <= length + 0.05, "SRT ends within the video")
    check(not re.search("[\u064a\u0643]", srt), "SRT uses Persian ye and kaf, not Arabic")

    cover = probe(out / f"cover-{a.version}.png")["streams"][0]
    check((cover["width"], cover["height"]) == (1080, 1920), f"cover {cover['width']}x{cover['height']}")

    if a.sheets:
        Path(a.sheets).mkdir(parents=True, exist_ok=True)
        subprocess.check_call(
            ["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-vf", f"fps={a.fps},scale=360:-2,tile=4x2",
             "-fps_mode", "vfr", f"{a.sheets}/sheet-%02d.jpg"]
        )
        print(f"      review sheets in {a.sheets}")
    sys.exit(bool(bad))


if __name__ == "__main__":
    main()
