#!/usr/bin/env python3
"""Original sound for the reel: quiet room tone, folding panels and small material taps. No music, no voice.

  python3 edit/sound.py --out work/sound.wav

Adds wood, tin, glass, card, cloth and brass taps to the shared synthesiser in tools/sound.py.
Event times follow the animation in scene.py.
"""
import argparse
import importlib.util
import wave
from pathlib import Path

import numpy as np

spec = importlib.util.spec_from_file_location("shared", Path(__file__).resolve().parents[3] / "tools/sound.py")
sh = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sh)
SR, LENGTH = sh.SR, 20.0


def tap(modes, decay, noise, lo, hi, n=0.5):
    n = int(n * SR)
    return sh.tone(n, modes, decay) * np.minimum(1, np.arange(n) / 40) + sh.band(n, lo, hi) * sh.env(n, 0.0008, noise[0]) * noise[1]


def make(kind):
    if kind == "wood":
        return tap(((310, 0.5, 1), (742, 0.3, 0.6), (1190, 0.12, 0.4)), 0.035, (0.012, 0.35), 300, 3000)
    if kind == "tin":
        return tap(((1180, 0.22, 1), (2270, 0.16, 0.8), (3610, 0.08, 0.6)), 0.05, (0.006, 0.25), 1200, 6000)
    if kind == "glass":
        return tap(((2140, 0.22, 1), (4380, 0.10, 0.6), (5920, 0.05, 0.4)), 0.09, (0.004, 0.12), 2000, 8000)
    if kind == "brass":
        return tap(((1320, 0.16, 1), (2790, 0.13, 0.9), (4230, 0.06, 0.6)), 0.22, (0.004, 0.10), 1500, 7000, 1.0)
    if kind == "card":
        return tap(((180, 0.45, 1), (330, 0.2, 0.7)), 0.03, (0.018, 0.5), 150, 1800)
    if kind == "cloth":
        return tap(((110, 0.4, 1),), 0.05, (0.045, 0.5), 90, 900)
    if kind == "panel":  # a large light panel landing in its tray
        return tap(((92, 0.9, 1), (148, 0.5, 0.7), (265, 0.25, 0.5)), 0.10, (0.03, 0.55), 80, 1500, 0.8)
    if kind == "sweep":  # long soft air for the rising frame
        n = int(1.5 * SR)
        shape = np.sin(np.linspace(0, np.pi, n)) ** 2
        return (sh.band(n, 120, 700) * shape + sh.band(n, 700, 2600) * shape**3 * 0.35) * 0.35
    if kind == "canvas":
        n = int(0.5 * SR)
        flap = 0.6 + 0.4 * np.sin(2 * np.pi * 19 * np.arange(n) / SR)
        return sh.band(n, 200, 2600, -0.2) * np.sin(np.linspace(0, np.pi, n)) ** 1.5 * flap * 0.4
    return sh.effect(kind)


EVENTS = [
    # the goods jump out
    (0.33, "wood", 0.30, 0.2), (0.42, "glass", 0.25, 0.1), (0.50, "tin", 0.25, 0.0), (0.57, "card", 0.35, -0.2),
    (0.64, "glass", 0.22, 0.3), (0.72, "wood", 0.25, -0.1), (0.80, "tin", 0.20, 0.2), (0.55, "whoosh", 0.55, 0.0),
    # the shop folds
    (1.15, "whoosh", 0.60, 0.1), (1.72, "panel", 0.80, 0.0), (2.18, "wood", 0.55, -0.35), (2.27, "wood", 0.55, 0.35),
    (2.05, "whoosh", 0.55, 0.1), (2.61, "panel", 1.00, 0.0), (2.64, "click", 0.60, 0.0),
    # the frame stands up
    (2.75, "sweep", 1.00, 0.0), (3.82, "cloth", 0.35, 0.0),
    # goods pass the camera
    (4.30, "whoosh", 0.40, -0.3), (5.35, "sweep", 0.40, 0.3), (6.25, "whoosh", 0.40, 0.3), (6.95, "paper", 0.30, 0.2),
    (7.35, "sweep", 0.40, -0.3), (8.25, "whoosh", 0.35, 0.0),
    # everything settles
    (15.95, "canvas", 0.55, 0.0), (16.10, "panel", 0.65, 0.0), (16.45, "click", 0.35, 0.0),
]
for t in (10.75, 11.75, 12.75):
    EVENTS += [(t - 0.10, "wood", 0.70, 0.0), (t - 0.08, "click", 0.35, 0.0)]
TOP = ("tin", "glass", "card", "card", "tin", "glass")
SALE = ("brass", "wood", "paper", "paper", "paper", "glass")
STOCK = ("card", "card", "cloth", "card", "wood", "glass")
for i in range(6):
    pan = -0.35 + 0.14 * i
    EVENTS.append((11.1 + 0.13 * i - 0.05, TOP[i], 0.42, pan))
    EVENTS.append((12.1 + 0.13 * i - 0.05, SALE[i], 0.34 if SALE[i] == "paper" else 0.42, pan))
    EVENTS.append((13.1 + 0.16 * i + (1.0 if i > 3 else 0) - 0.05, STOCK[i], 0.55, (-0.5, 0.5)[i % 2] if i > 3 else pan))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--out", required=True)
    p.add_argument("--gain", type=float, default=1.35)
    a = p.parse_args()
    n = int(LENGTH * SR)
    mix = np.stack([sh.bed("room", n), sh.bed("room", n)], 1) * 0.22
    for t, kind, gain, pan in EVENTS:
        x = make(kind) * gain
        at = int(t * SR)
        x = x[: n - at]
        mix[at : at + len(x), 0] += x * np.sqrt((1 - pan) / 2) * 1.41
        mix[at : at + len(x), 1] += x * np.sqrt((1 + pan) / 2) * 1.41
        for delay, level in ((0.031, 0.10), (0.053, 0.07), (0.089, 0.04)):  # a small, dry room
            d = at + int(delay * SR)
            y = x[: max(0, n - d)] * level
            mix[d : d + len(y), 0] += y * np.sqrt((1 + pan) / 2)
            mix[d : d + len(y), 1] += y * np.sqrt((1 - pan) / 2)
    fade = np.minimum(1, np.minimum(np.arange(n) / (0.08 * SR), np.arange(n)[::-1] / (0.6 * SR)))[:, None]
    mix = np.tanh(mix * fade * a.gain) * 0.84
    with wave.open(a.out, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mix * 32767).astype("<i2").tobytes())


if __name__ == "__main__":
    main()
