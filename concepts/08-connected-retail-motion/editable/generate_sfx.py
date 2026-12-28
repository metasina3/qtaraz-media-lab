#!/usr/bin/env python3
"""
Synthesize subtle, original, strictly non-musical sound effects for Concept 08
(08-connected-retail-motion), and mix with voiceover-v01.wav into work/audio_master.wav.
No melodies, no musical tones, no chords — only filtered noise whooshes, tactile
mechanical placement ticks, and clean studio room air.
"""
import json
import subprocess
from pathlib import Path
import numpy as np

BASE = Path("/workspace/qtaraz-media-lab/batch2/08-connected-retail-motion")
WORK = BASE / "work"
OUT = BASE / "output"

SR = 48000
DUR = 24.0
N = int(SR * DUR)

rng = np.random.default_rng(20261228)

def one_pole_lp(x, fc):
    rc = 1.0 / (2.0 * np.pi * fc)
    dt = 1.0 / SR
    alpha = dt / (rc + dt)
    y = np.zeros_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc += alpha * (x[i] - acc)
        y[i] = acc
    return y

def fft_bandpass(x, f_lo, f_hi):
    freqs = np.fft.rfftfreq(len(x), 1.0 / SR)
    spec = np.fft.rfft(x)
    # Smooth cosine rolloff
    mask = np.ones_like(freqs)
    if f_lo > 0:
        w_lo = np.clip((freqs - f_lo * 0.6) / (f_lo * 0.4 + 1e-6), 0.0, 1.0)
        mask *= 0.5 - 0.5 * np.cos(np.pi * w_lo)
    if f_hi < SR / 2:
        w_hi = np.clip((f_hi * 1.4 - freqs) / (f_hi * 0.4 + 1e-6), 0.0, 1.0)
        mask *= 0.5 - 0.5 * np.cos(np.pi * w_hi)
    return np.fft.irfft(spec * mask, n=len(x))

def add_event(buf, t_sec, sig, gain=1.0):
    i0 = int(round(t_sec * SR))
    if i0 >= len(buf) or i0 + len(sig) <= 0:
        return
    src_start = max(0, -i0)
    dst_start = max(0, i0)
    length = min(len(sig) - src_start, len(buf) - dst_start)
    if length > 0:
        buf[dst_start:dst_start + length] += sig[src_start:src_start + length] * gain

def make_whoosh(dur_s=0.85, f_start=180.0, f_peak=1400.0, f_end=240.0):
    n = int(SR * dur_s)
    noise = rng.standard_normal(n)
    # Time-varying smoothed spectral envelope via 3-band crossfade
    low = fft_bandpass(noise, 80, 420)
    mid = fft_bandpass(noise, 320, 1200)
    high = fft_bandpass(noise, 900, 2800)
    t = np.linspace(0.0, 1.0, n)
    env = np.sin(np.pi * t) ** 1.7
    w_high = np.sin(np.pi * np.clip((t - 0.15) / 0.7, 0.0, 1.0)) ** 2
    w_mid = np.sin(np.pi * t)
    w_low = 1.0 - 0.4 * w_high
    sig = (0.45 * w_low * low + 0.65 * w_mid * mid + 0.40 * w_high * high) * env
    peak = np.max(np.abs(sig)) + 1e-9
    return sig / peak

def make_tactile_tick(dur_s=0.055, f_lo=900.0, f_hi=3400.0):
    n = int(SR * dur_s)
    noise = rng.standard_normal(n)
    t = np.linspace(0.0, dur_s, n)
    env = np.exp(-t / 0.009) * (1.0 - np.exp(-t / 0.0012))
    sig = fft_bandpass(noise, f_lo, f_hi) * env
    # Add tiny low-end thud (non-tonal damped impulse)
    thud = fft_bandpass(rng.standard_normal(n), 70, 210) * np.exp(-t / 0.016)
    sig = sig * 0.8 + thud * 0.55
    peak = np.max(np.abs(sig)) + 1e-9
    return sig / peak

def make_conduit_zip(dur_s=0.38):
    n = int(SR * dur_s)
    noise = rng.standard_normal(n)
    t = np.linspace(0.0, 1.0, n)
    env = (t ** 0.7) * ((1.0 - t) ** 1.8)
    sig = fft_bandpass(noise, 1400, 4800) * env
    peak = np.max(np.abs(sig)) + 1e-9
    return sig / peak

def main():
    sfx = np.zeros(N, dtype=np.float64)

    # 1. Clean studio air bed (very soft pink-ish filtered noise)
    air = fft_bandpass(rng.standard_normal(N), 60, 420)
    air /= (np.max(np.abs(air)) + 1e-9)
    fade = np.ones(N)
    f_in = int(SR * 0.6)
    f_out = int(SR * 0.8)
    fade[:f_in] = np.linspace(0, 1, f_in)
    fade[-f_out:] = np.linspace(1, 0, f_out)
    sfx += air * fade * 0.012

    # 2. Opening miniature shop rise (0-3s)
    add_event(sfx, 0.12, make_whoosh(0.95), gain=0.14)
    add_event(sfx, 1.15, make_tactile_tick(0.06, 800, 2800), gain=0.12)
    add_event(sfx, 1.65, make_tactile_tick(0.05, 1100, 3200), gain=0.10)

    # 3. Unfold into 4 distinct platforms (3-9s)
    add_event(sfx, 3.05, make_whoosh(1.05), gain=0.15)
    for idx, t_tick in enumerate([3.65, 4.15, 4.65, 5.15]):
        add_event(sfx, t_tick, make_tactile_tick(0.055, 950 + idx * 180, 3000 + idx * 250), gain=0.12)

    # Thin conduit connections drawing
    for t_zip in [5.95, 6.55, 7.15, 7.75]:
        add_event(sfx, t_zip, make_conduit_zip(0.42), gain=0.09)

    # 4. Coordinated layout camera glide + 4 labels (9-16s)
    add_event(sfx, 9.20, make_whoosh(1.15), gain=0.13)
    for idx, t_lbl in enumerate([10.35, 11.40, 12.45, 13.50]):
        add_event(sfx, t_lbl, make_tactile_tick(0.045, 1300 + idx * 150, 3800), gain=0.09)
        add_event(sfx, t_lbl + 0.06, make_conduit_zip(0.28), gain=0.06)

    # 5. Reassemble into cohesive isometric shop + CTA (16-24s)
    add_event(sfx, 16.05, make_whoosh(1.25), gain=0.15)
    add_event(sfx, 17.55, make_tactile_tick(0.07, 700, 2400), gain=0.14)
    add_event(sfx, 18.10, make_conduit_zip(0.45), gain=0.07)

    # Soft clip safety & write 16-bit PCM WAV
    sfx = np.tanh(sfx * 1.1) / 1.1
    pcm = np.int16(np.clip(sfx, -1.0, 1.0) * 32767)
    sfx_raw = WORK / "sfx_raw.wav"
    sfx_norm = WORK / "sfx_bed.wav"
    import wave
    with wave.open(str(sfx_raw), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())

    # Normalize SFX bed gently to -30 LUFS so it sits well underneath -16 LUFS VO
    subprocess.check_call([
        "ffmpeg", "-y", "-i", str(sfx_raw),
        "-af", "loudnorm=I=-30:TP=-6:LRA=11",
        "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le",
        "-t", "24.0", str(sfx_norm)
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # Mix VO (-16 LUFS) + SFX (-30 LUFS) into stereo master (subtle center-panned VO + clean SFX)
    master = WORK / "audio_master.wav"
    subprocess.check_call([
        "ffmpeg", "-y",
        "-i", str(OUT / "voiceover-v01.wav"),
        "-i", str(sfx_norm),
        "-filter_complex", "[0:a][1:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95,pan=stereo|c0=0.707*c0|c1=0.707*c0[out]",
        "-map", "[out]", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le",
        "-t", "24.0", str(master)
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # Measure loudness of VO, SFX, and Master
    for label, path in [("VO", OUT / "voiceover-v01.wav"), ("SFX", sfx_norm), ("MASTER", master)]:
        p = subprocess.run([
            "ffmpeg", "-i", str(path), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
            "-f", "null", "-"
        ], capture_output=True, text=True)
        j = json.loads(p.stderr[p.stderr.rfind("{"):p.stderr.rfind("}")+1])
        print(f"{label:6s}: I={j['input_i']} LUFS, TP={j['input_tp']} dBTP, LRA={j['input_lra']} LU")

if __name__ == "__main__":
    main()
