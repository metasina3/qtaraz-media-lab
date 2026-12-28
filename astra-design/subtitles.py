"""Rebuild sidecar captions from the same cues used by frames.js."""
from pathlib import Path
import json

def stamp(t):
    s, ms = divmod(round(t * 1000), 1000)
    return f"00:00:{s:02d},{ms:03d}"

for number, duration in [(7, 20), (8, 24)]:
    folder = next((Path(__file__).resolve().parents[1] / 'concepts').glob(f'0{number}-*/output'))
    plan = json.loads((folder / 'timing-v01.json').read_text(encoding="utf-8"))
    times = [c[0] for c in plan] + [duration]
    assert times[0] == 0 and all(a < b for a,b in zip(times, times[1:]))
    captions = []
    for j, (t, line) in enumerate(plan):
        captions.append(f"{j+1}\n{stamp(t)} --> {stamp(times[j+1])}\n" + line.replace('|','\n') + '\n\n')
    (folder / 'subtitles-v01.srt').write_text(''.join(captions), encoding="utf-8")
