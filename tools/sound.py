#!/usr/bin/env python3
"""Synthesise original shop ambience and effects. No samples, no music, no voices.

  tools/sound.py concepts/01-x/edit/sound.json --out sound.wav

  {"duration": 24, "bed": {"room": 0.5, "fridge": 0.3},
   "events": [{"t": 0.9, "sound": "drawer", "gain": 0.7, "pan": -0.2}]}

Beds: room, fridge, light. Events: drawer, paper, thud, click, beep, whoosh, page.
"""
import argparse
import json
import wave
from pathlib import Path

import numpy as np

SR = 48000
rng = np.random.default_rng(7)


def band(n, lo, hi, slope=0.0):
    """Noise limited to a band; slope tilts it in powers of frequency."""
    spec = np.fft.rfft(rng.standard_normal(n))
    f = np.fft.rfftfreq(n, 1 / SR)
    gain = 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4) * np.maximum(f, 20) ** slope
    out = np.fft.irfft(spec * gain, n)
    return out / np.abs(out).max()


def env(n, attack, decay):
    t = np.arange(n) / SR
    return np.minimum(t / attack, 1) * np.exp(-np.maximum(t - attack, 0) / decay)


def tone(n, freqs, decay):
    t = np.arange(n) / SR
    return sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, a, d in ((f, a, decay * k) for f, a, k in freqs))


def bed(kind, n):
    t = np.arange(n) / SR
    drift = 1 + 0.12 * np.sin(2 * np.pi * 0.07 * t + 1) + 0.06 * np.sin(2 * np.pi * 0.19 * t)
    if kind == "room":
        return band(n, 60, 900, -0.7) * drift * 0.10
    if kind == "fridge":
        hum = sum(a * np.sin(2 * np.pi * f * t + f) for f, a in ((50, 1), (100, 0.7), (150, 0.25), (200, 0.2)))
        return (hum * 0.018 + band(n, 90, 420, -0.4) * 0.03) * drift
    if kind == "light":
        return sum(a * np.sin(2 * np.pi * f * t) for f, a in ((100, 0.6), (200, 0.3), (1200, 0.05))) * 0.008
    raise SystemExit(f"Unknown bed: {kind}")


def effect(kind):
    s = lambda sec: int(sec * SR)
    if kind == "click":
        return band(s(0.09), 1500, 7000) * env(s(0.09), 0.001, 0.010) * 0.5
    if kind == "thud":
        n = s(0.45)
        return tone(n, ((74, 0.8, 1), (118, 0.35, 0.6)), 0.07) * 0.7 + band(n, 80, 900) * env(n, 0.002, 0.03) * 0.4
    if kind == "drawer":
        slide, hit = s(0.42), effect("thud")
        out = np.zeros(slide + len(hit))
        out[:slide] += band(slide, 250, 3200, -0.3) * np.sin(np.linspace(0, np.pi, slide)) ** 1.5 * 0.22
        out[slide - s(0.02) : slide - s(0.02) + len(hit)] += hit
        c = effect("click")
        out[slide : slide + len(c)] += c * 0.7
        return out
    if kind in ("paper", "page"):
        n = s(0.38 if kind == "paper" else 0.6)
        crackle = np.repeat(rng.random(n // 240 + 1) ** 3, 240)[:n]
        crackle = np.convolve(crackle, np.hanning(300) / 150, "same")
        return band(n, 1800, 9000) * crackle * np.sin(np.linspace(0, np.pi, n)) * 0.35
    if kind == "beep":
        n = s(0.11)
        return np.sin(2 * np.pi * 2350 * np.arange(n) / SR) * np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / 240) * 0.16
    if kind == "whoosh":
        n = s(0.7)
        shape = np.sin(np.linspace(0, np.pi, n)) ** 3
        return (band(n, 200, 1200) * shape + band(n, 1200, 4500) * shape**2 * 0.6) * 0.3
    raise SystemExit(f"Unknown sound: {kind}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("score")
    p.add_argument("--out", required=True)
    a = p.parse_args()
    score = json.loads(Path(a.score).read_text(encoding="utf-8"))
    n = int(score["duration"] * SR)
    mix = np.zeros((n, 2))
    for kind, gain in score.get("bed", {}).items():
        mix += np.stack([bed(kind, n), bed(kind, n)], 1) * gain
    for e in score.get("events", []):
        x = effect(e["sound"]) * e.get("gain", 0.6)
        at, pan = int(e["t"] * SR), e.get("pan", 0.0)
        x = x[: max(0, n - at)]
        mix[at : at + len(x), 0] += x * np.sqrt((1 - pan) / 2) * 1.41
        mix[at : at + len(x), 1] += x * np.sqrt((1 + pan) / 2) * 1.41
    fade = np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1]) / (0.25 * SR))[:, None]
    mix = np.tanh(mix * fade)
    with wave.open(a.out, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mix * 32000).astype("<i2").tobytes())


if __name__ == "__main__":
    main()
