#!/usr/bin/env python3
"""Build the SRT and the burned-in Persian typography from one cue file.

  tools/titles.py concepts/01-x/edit/cues.json --srt out.srt --ass out.ass

cues.json holds the exact Persian copy once, so the burned text and the SRT cannot differ:

  {"theme": {"accent": "#2E7BFF"},
   "cues": [
     {"start": 0.2, "end": 2.6, "text": "...", "style": "hook"},
     {"start": 2.8, "end": 5.4, "text": "...", "style": "sub", "srt": false}]}

Styles: hook (large, upper third), sub (lower third), title (large, centred), label (small,
top). "\\n" breaks a line. Optional per cue: "pos": [x, y] and "size" on the 1080x1920 canvas,
"srt": false for a text that is not dialogue, "burn": false for one only in the SRT.
Write "*word*" to colour a word with the accent.

libass shapes the text with HarfBuzz and orders it with FriBidi, so pass normal logical-order
Persian. Never pre-shape or reverse it. Do not set letter spacing: it breaks the joins.
"""
import argparse
import json
import re
from pathlib import Path

FONTS = Path(__file__).resolve().parent.parent / "assets/fonts/vazirmatn"
RLE, PDF = "\u202b", "\u202c"

# Instagram covers roughly the top 220 px and bottom 420 px of a Reel, and 120 px on the right.
STYLES = {
    # libass sizes include the font's line height, so letters look about 40% smaller than the number.
    # font, size, outline, shadow, alignment, side margin, vertical margin
    "hook": ("Vazirmatn Black", 144, 2, 4, 8, 70, 250),
    "title": ("Vazirmatn Black", 150, 2, 4, 5, 70, 0),
    "sub": ("Vazirmatn", 84, 3, 3, 2, 120, 440),
    "label": ("Vazirmatn Medium", 58, 2, 2, 8, 120, 230),
}


def colour(value, alpha=0):
    r, g, b = (int(value.lstrip("#")[i : i + 2], 16) for i in (0, 2, 4))
    return f"&H{alpha:02X}{b:02X}{g:02X}{r:02X}"


def stamp(t, srt):
    units = round(t * (1000 if srt else 100))
    base = 1000 if srt else 100
    s, frac = divmod(units, base)
    h, m, s = s // 3600, s // 60 % 60, s % 60
    return f"{h:02}:{m:02}:{s:02},{frac:03}" if srt else f"{h}:{m:02}:{s:02}.{frac:02}"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("cues")
    p.add_argument("--srt")
    p.add_argument("--ass")
    a = p.parse_args()
    data = json.loads(Path(a.cues).read_text(encoding="utf-8"))
    theme = {"text": "#FFFFFF", "accent": "#4C9BFF", "shadow": "#06122B", **data.get("theme", {})}
    cues = sorted(data["cues"], key=lambda c: c["start"])
    for c in cues:
        if c["end"] <= c["start"]:
            p.error(f"cue ends before it starts: {c['text']}")

    if a.srt:
        spoken = [c for c in cues if c.get("srt", True)]
        for x, y in zip(spoken, spoken[1:]):
            if y["start"] < x["end"]:
                p.error(f"SRT cues overlap at {y['start']}s")
        blocks = [
            f"{i}\n{stamp(c['start'], True)} --> {stamp(c['end'], True)}\n{c['text'].replace('*', '')}\n"
            for i, c in enumerate(spoken, 1)
        ]
        Path(a.srt).write_text("\n".join(blocks), encoding="utf-8")

    if a.ass:
        styles = [
            f"Style: {n},{f},{s},{colour(theme['text'])},{colour(theme['text'])},{colour(theme['shadow'])},"
            f"{colour(theme['shadow'], 0x50)},{-1 if n == 'sub' else 0},0,0,0,100,100,0,0,1,{o},{sh},{al},{mx},{mx},{mv},-1"
            for n, (f, s, o, sh, al, mx, mv) in STYLES.items()
        ]
        events = []
        for c in cues:
            if not c.get("burn", True):
                continue
            tags = "\\blur1.2\\fad(180,160)"
            if "pos" in c:
                tags += f"\\pos({c['pos'][0]},{c['pos'][1]})"
            if "size" in c:
                tags += f"\\fs{c['size']}"
            lines = []
            for line in c["text"].split("\n"):
                line = re.sub(r"\*(.+?)\*", rf"{{\\c{colour(theme['accent'])[:2]}{colour(theme['accent'])[4:]}&}}\1{{\\c}}", line)
                lines.append(RLE + line + PDF)
            events.append(
                f"Dialogue: 0,{stamp(c['start'], False)},{stamp(c['end'], False)},{c.get('style', 'sub')},,0,0,0,,"
                f"{{{tags}}}" + "\\N".join(lines)
            )
        Path(a.ass).write_text(
            "[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 0\n"
            "ScaledBorderAndShadow: yes\nYCbCr Matrix: TV.709\n\n[V4+ Styles]\n"
            "Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,"
            "Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,"
            "MarginV,Encoding\n" + "\n".join(styles)
            + "\n\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n"
            + "\n".join(events) + "\n",
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
