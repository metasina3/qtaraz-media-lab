#!/usr/bin/env python3
"""
QTaraz Concept 07 — از بارکد تا رسید
Audio pipeline:
  1. Persian neural voiceover via edge-tts (fa-IR-FaridNeural)
  2. Original non-musical procedural SFX (scanner beep, vector whooshes, basket pops, receipt ticks)
  3. Separate stems (output/voiceover-v01.wav & editable/sfx-v01.wav) + clean final mix (editable/master-audio-v01.wav)
  4. Synced Persian SRT (output/subtitles-v01.srt)
"""
import math
import os
import subprocess
import wave
import numpy as np

SR = 48000
DURATION = 20.0
N_SAMPLES = int(SR * DURATION)

BASE_DIR = "/workspace/qtaraz-media-lab/batch2/07-barcode-to-receipt-motion"
OUT_DIR = os.path.join(BASE_DIR, "output")
EDIT_DIR = os.path.join(BASE_DIR, "editable")
TMP_DIR = "/tmp/qtaraz07_tts/segs"

os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(EDIT_DIR, exist_ok=True)
os.makedirs(TMP_DIR, exist_ok=True)

SEGMENTS = [
    ("s1", 0.15, "یک خرید ساده از چند مرحله تشکیل می‌شه:"),
    ("s2", 3.70, "شناسایی کالا،"),
    ("s3", 7.45, "ثبت اقلام،"),
    ("s4", 11.35, "و صدور رسید."),
    ("s5", 13.10, "وقتی این مراحل منظم باشن، پیگیری خرید هم ساده‌تر می‌شه."),
    ("s6", 17.25, "شما کدوم مرحله رو مهم‌تر می‌دونید؟"),
]

def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)

def read_wav_mono(path):
    with wave.open(path, "rb") as w:
        assert w.getframerate() == SR
        assert w.getnchannels() == 1
        assert w.getsampwidth() == 2
        data = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)
        return data.astype(np.float64) / 32768.0

def write_wav_mono(path, arr):
    arr = np.clip(arr, -0.98, 0.98)
    pcm = (arr * 32767.0).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())

def fmt_srt_time(t):
    ms = int(round(t * 1000))
    h = ms // 3600000
    ms %= 3600000
    m = ms // 60000
    ms %= 60000
    s = ms // 1000
    ms %= 1000
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def build_voiceover():
    vo = np.zeros(N_SAMPLES, dtype=np.float64)
    srt_entries = []

    for idx, (seg_id, start_t, text) in enumerate(SEGMENTS, start=1):
        mp3_path = os.path.join(TMP_DIR, f"{seg_id}.mp3")
        wav_path = os.path.join(TMP_DIR, f"{seg_id}_trim.wav")
        if not os.path.exists(mp3_path):
            run([
                "uvx", "--from", "edge-tts", "edge-tts",
                "--voice", "fa-IR-FaridNeural",
                "--rate=-4%",
                "--text", text,
                "--write-media", mp3_path,
            ])
        if not os.path.exists(wav_path):
            run([
                "ffmpeg", "-y", "-v", "error", "-i", mp3_path,
                "-af", "silenceremove=start_periods=1:start_silence=0.05:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_silence=0.05:start_threshold=-45dB,areverse",
                "-ar", str(SR), "-ac", "1", wav_path,
            ])
        clip = read_wav_mono(wav_path)
        # Apply gentle 12ms fade in/out to avoid any click
        fade = int(0.012 * SR)
        if len(clip) > 2 * fade:
            clip[:fade] *= np.linspace(0.0, 1.0, fade)
            clip[-fade:] *= np.linspace(1.0, 0.0, fade)
        start_idx = int(round(start_t * SR))
        end_idx = min(N_SAMPLES, start_idx + len(clip))
        vo[start_idx:end_idx] += clip[:end_idx - start_idx]
        end_t = min(DURATION - 0.05, start_t + len(clip) / SR)
        srt_entries.append((idx, start_t, end_t, text))

    raw_vo_path = os.path.join(TMP_DIR, "vo_raw.wav")
    write_wav_mono(raw_vo_path, vo)

    # Normalize VO cleanly to -16 LUFS, true peak -1.5 dBTP, with gentle HPF at 75Hz
    final_vo_path = os.path.join(OUT_DIR, "voiceover-v01.wav")
    run([
        "ffmpeg", "-y", "-v", "error", "-i", raw_vo_path,
        "-af", "highpass=f=75,loudnorm=I=-16:TP=-1.5:LRA=9:linear=true",
        "-ar", str(SR), "-ac", "1", "-c:a", "pcm_s16le",
        final_vo_path,
    ])

    # Write SRT
    srt_path = os.path.join(OUT_DIR, "subtitles-v01.srt")
    with open(srt_path, "w", encoding="utf-8") as f:
        for idx, st, et, txt in srt_entries:
            f.write(f"{idx}\n{fmt_srt_time(st)} --> {fmt_srt_time(et)}\n{txt}\n\n")

    print("Built VO:", final_vo_path)
    print("Built SRT:", srt_path)
    return final_vo_path

# --- Procedural non-musical SFX helpers ---
def add_at(buf, start_t, sig, gain=1.0):
    i0 = int(round(start_t * SR))
    i1 = min(len(buf), i0 + len(sig))
    if i0 < len(buf) and i1 > i0:
        buf[i0:i1] += sig[:i1 - i0] * gain

def make_whoosh(dur=0.34, f_start=260.0, f_end=920.0):
    rng = np.random.default_rng(42)
    n = int(dur * SR)
    t = np.linspace(0, dur, n, endpoint=False)
    noise = rng.standard_normal(n)
    # Simple moving-average smooth + modulated sine carrier for airy vector whoosh
    env = np.sin(np.pi * t / dur) ** 1.6
    # Low-pass the noise by simple convolution
    k = np.hanning(35)
    k /= k.sum()
    smooth_n = np.convolve(noise, k, mode="same")
    # Subtract wider average for bandpass feel
    k2 = np.hanning(180)
    k2 /= k2.sum()
    bp = smooth_n - np.convolve(noise, k2, mode="same")
    # Subtle swept airy resonance
    phase = 2 * np.pi * (f_start * t + 0.5 * (f_end - f_start) * (t ** 2) / dur)
    tone = 0.08 * np.sin(phase)
    sig = (bp * 2.2 + tone) * env
    sig /= (np.max(np.abs(sig)) + 1e-9)
    return sig

def make_scanner_beep(dur=0.095, freq=2420.0):
    n = int(dur * SR)
    t = np.linspace(0, dur, n, endpoint=False)
    env = np.ones(n)
    atk = int(0.006 * SR)
    rel = int(0.018 * SR)
    env[:atk] = np.linspace(0, 1, atk)
    env[-rel:] = np.linspace(1, 0, rel)
    sig = (0.85 * np.sin(2 * np.pi * freq * t) + 0.15 * np.sin(2 * np.pi * freq * 2 * t)) * env
    return sig

def make_soft_pop(dur=0.075, f0=420.0, f1=190.0):
    n = int(dur * SR)
    t = np.linspace(0, dur, n, endpoint=False)
    env = np.exp(-t * 48.0) * (1.0 - np.exp(-t * 450.0))
    phase = 2 * np.pi * (f0 * t + (f1 - f0) * (t ** 2) / (2 * dur))
    sig = np.sin(phase) * env
    sig /= (np.max(np.abs(sig)) + 1e-9)
    return sig

def make_print_tick(dur=0.028, seed=1):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.linspace(0, dur, n, endpoint=False)
    noise = rng.standard_normal(n)
    k = np.hanning(11)
    k /= k.sum()
    filt = np.convolve(noise, k, mode="same")
    env = np.exp(-t * 160.0)
    click = (0.6 * filt + 0.4 * np.sin(2 * np.pi * 1350 * t)) * env
    click /= (np.max(np.abs(click)) + 1e-9)
    return click

def build_sfx():
    sfx = np.zeros(N_SAMPLES, dtype=np.float64)

    # Scene 1: Box drop + barcode tag slide
    add_at(sfx, 0.28, make_soft_pop(0.09, 260, 110), gain=0.40)
    add_at(sfx, 1.55, make_whoosh(0.24, 300, 780), gain=0.22)

    # Scene 2: Transition + barcode scanner beep + second sweep micro-tick + data pulse whoosh
    add_at(sfx, 2.95, make_whoosh(0.32, 240, 860), gain=0.28)
    add_at(sfx, 3.48, make_scanner_beep(0.095, 2420.0), gain=0.38)
    add_at(sfx, 5.15, make_print_tick(0.032, seed=11), gain=0.22)
    add_at(sfx, 5.55, make_whoosh(0.40, 320, 1050), gain=0.22)

    # Scene 3: Transition + 3 item tiles landing in basket
    add_at(sfx, 6.95, make_whoosh(0.32, 260, 880), gain=0.28)
    add_at(sfx, 7.60, make_soft_pop(0.075, 420, 210), gain=0.36)
    add_at(sfx, 8.35, make_soft_pop(0.075, 480, 240), gain=0.36)
    add_at(sfx, 9.10, make_soft_pop(0.075, 540, 270), gain=0.36)

    # Scene 4: Transition + thermal receipt print ticks + completion pop
    add_at(sfx, 10.95, make_whoosh(0.32, 260, 840), gain=0.28)
    for k, pt in enumerate([11.45, 11.72, 11.99, 12.26, 12.53, 12.80, 13.07]):
        add_at(sfx, pt, make_print_tick(0.026, seed=100 + k), gain=0.24)
    add_at(sfx, 13.85, make_soft_pop(0.09, 620, 340), gain=0.34)

    # Scene 5: Unified retail flow assembly swoosh + subtle flow pulse ticks
    add_at(sfx, 14.95, make_whoosh(0.42, 220, 960), gain=0.30)
    add_at(sfx, 16.35, make_soft_pop(0.06, 520, 290), gain=0.18)
    add_at(sfx, 17.15, make_soft_pop(0.06, 580, 320), gain=0.18)

    raw_sfx_path = os.path.join(TMP_DIR, "sfx_raw.wav")
    write_wav_mono(raw_sfx_path, sfx)

    # Keep SFX subtle around -28 LUFS so narration is crystal clear
    final_sfx_path = os.path.join(EDIT_DIR, "sfx-v01.wav")
    run([
        "ffmpeg", "-y", "-v", "error", "-i", raw_sfx_path,
        "-af", "loudnorm=I=-29:TP=-6:LRA=11:linear=true",
        "-ar", str(SR), "-ac", "1", "-c:a", "pcm_s16le",
        final_sfx_path,
    ])
    print("Built SFX:", final_sfx_path)
    return final_sfx_path

def mix_master(vo_path, sfx_path):
    master_path = os.path.join(EDIT_DIR, "master-audio-v01.wav")
    # Mix VO at full 0dB (-16 LUFS) + SFX at -1dB (~-30 LUFS) with amix normalize=0 and gentle limiter
    run([
        "ffmpeg", "-y", "-v", "error",
        "-i", vo_path, "-i", sfx_path,
        "-filter_complex", "[0:a]volume=1.0[vo];[1:a]volume=0.9[sfx];[vo][sfx]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89:attack=5:release=50[out]",
        "-map", "[out]", "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le",
        master_path,
    ])
    print("Built Master Audio:", master_path)
    return master_path

if __name__ == "__main__":
    vo_p = build_voiceover()
    sfx_p = build_sfx()
    mix_master(vo_p, sfx_p)
