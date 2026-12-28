#!/usr/bin/env python3
"""
Generate natural Persian voiceover for Concept 08 (08-connected-retail-motion)
using Microsoft Edge Neural TTS (fa-IR-FaridNeural).
Outputs:
  - work/vo_segments/*.mp3 + *.json (word timings)
  - output/voiceover-v01.wav (48kHz mono 16-bit PCM, exact 24.000s, -16 LUFS)
  - output/subtitles-v01.srt (exact Persian RTL subtitles synced to narration)
"""
import asyncio
import json
import os
import subprocess
from pathlib import Path
import edge_tts

BASE = Path("/workspace/qtaraz-media-lab/batch2/08-connected-retail-motion")
SEG_DIR = BASE / "work" / "vo_segments"
OUT_DIR = BASE / "output"
SEG_DIR.mkdir(parents=True, exist_ok=True)
OUT_DIR.mkdir(parents=True, exist_ok=True)

VOICE = "fa-IR-FaridNeural"
RATE = "-6%"
PITCH = "+0Hz"

SEGMENTS = [
    {
        "id": "seg1",
        "start": 2.60,
        "text": "کالا، موجودی، فروش و گزارش؛ هر کدوم بخشی از مدیریت روزانه فروشگاهه.",
        "srt_lines": [
            "کالا، موجودی، فروش و گزارش؛",
            "هر کدوم بخشی از مدیریت روزانه فروشگاهه."
        ]
    },
    {
        "id": "seg2",
        "start": 10.20,
        "text": "وقتی اطلاعات منظم و هماهنگ باشه، دید بهتری از کسب‌وکار پیدا می‌کنیم.",
        "srt_lines": [
            "وقتی اطلاعات منظم و هماهنگ باشه،",
            "دید بهتری از کسب‌وکار پیدا می‌کنیم."
        ]
    },
    {
        "id": "seg3",
        "start": 18.20,
        "text": "اولویت شما کدوم بخشه؟",
        "srt_lines": [
            "اولویت شما کدوم بخشه؟"
        ]
    },
]

def ffprobe_duration(path: Path) -> float:
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(path)
    ], text=True).strip()
    return float(out)

async def synth_all():
    meta = []
    for seg in SEGMENTS:
        mp3_path = SEG_DIR / f"{seg['id']}.mp3"
        wav_path = SEG_DIR / f"{seg['id']}.wav"
        comm = edge_tts.Communicate(seg["text"], VOICE, rate=RATE, pitch=PITCH)
        boundaries = []
        with open(mp3_path, "wb") as f:
            async for chunk in comm.stream():
                if chunk["type"] == "audio":
                    f.write(chunk["data"])
                elif chunk["type"] == "WordBoundary":
                    boundaries.append({
                        "text": chunk["text"],
                        "offset_s": chunk["offset"] / 1e7,
                        "duration_s": chunk["duration"] / 1e7,
                    })
        # Convert to trimmed 48kHz mono WAV (trim leading/trailing silence gently)
        subprocess.check_call([
            "ffmpeg", "-y", "-i", str(mp3_path),
            "-af", "silenceremove=start_periods=1:start_silence=0.04:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_silence=0.06:start_threshold=-45dB,areverse",
            "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le",
            str(wav_path)
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        dur = ffprobe_duration(wav_path)
        meta.append({
            "id": seg["id"],
            "start": seg["start"],
            "end": round(seg["start"] + dur, 3),
            "duration": round(dur, 3),
            "text": seg["text"],
            "srt_lines": seg["srt_lines"],
            "wav": str(wav_path),
            "boundaries": boundaries,
        })
        print(f"{seg['id']}: start={seg['start']:.2f}s dur={dur:.3f}s end={seg['start']+dur:.3f}s | {seg['text']}")
    return meta

def fmt_srt_time(t: float) -> str:
    ms = int(round(t * 1000))
    h = ms // 3600000
    ms %= 3600000
    m = ms // 60000
    ms %= 60000
    s = ms // 1000
    ms %= 1000
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def build_timeline(meta):
    # Mix all segments onto a 24.000s silent 48kHz mono bed, then normalize speech cleanly to -16 LUFS
    raw_mix = SEG_DIR / "vo_raw_24s.wav"
    out_wav = OUT_DIR / "voiceover-v01.wav"

    inputs = ["-f", "lavfi", "-t", "24.0", "-i", "anullsrc=r=48000:cl=mono"]
    filter_parts = []
    mix_labels = ["[0:a]"]
    for idx, m in enumerate(meta, start=1):
        inputs += ["-i", m["wav"]]
        delay_ms = int(round(m["start"] * 1000))
        lbl = f"[s{idx}]"
        filter_parts.append(f"[{idx}:a]adelay={delay_ms}:all=1,apad=whole_dur=24.0{lbl}")
        mix_labels.append(lbl)

    filter_parts.append(
        f"{''.join(mix_labels)}amix=inputs={len(mix_labels)}:duration=first:normalize=0,alimiter=limit=0.95[out]"
    )
    subprocess.check_call([
        "ffmpeg", "-y", *inputs,
        "-filter_complex", ";".join(filter_parts),
        "-map", "[out]", "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le",
        "-t", "24.0", str(raw_mix)
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # Measure integrated loudness of active speech (and full track) and normalize active speech cleanly
    # Using two-pass loudnorm targeting -16 LUFS integrated on the 24s voiceover track
    p1 = subprocess.run([
        "ffmpeg", "-i", str(raw_mix),
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
        "-f", "null", "-"
    ], capture_output=True, text=True)
    # Parse loudnorm json from stderr
    stderr = p1.stderr
    j_start = stderr.rfind("{")
    j_end = stderr.rfind("}") + 1
    stats = json.loads(stderr[j_start:j_end])
    print("VO raw stats:", stats["input_i"], "LUFS, TP:", stats["input_tp"])

    subprocess.check_call([
        "ffmpeg", "-y", "-i", str(raw_mix),
        "-af", (
            f"highpass=f=75,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=120,"
            f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={stats['input_i']}:measured_TP={stats['input_tp']}:"
            f"measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}:offset={stats['target_offset']}:linear=true"
        ),
        "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le",
        "-t", "24.0", str(out_wav)
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # Write SRT (split long cues cleanly for readability on 9:16 Reels)
    srt_cues = []
    # Cue 1 & 2 from seg1
    s1 = meta[0]
    s1_mid = round(s1["start"] + s1["duration"] * 0.44, 3)
    srt_cues.append((s1["start"], s1_mid, "کالا، موجودی، فروش و گزارش؛"))
    srt_cues.append((s1_mid, s1["end"], "هر کدوم بخشی از مدیریت روزانه فروشگاهه."))

    # Cue 3 & 4 from seg2
    s2 = meta[1]
    s2_mid = round(s2["start"] + s2["duration"] * 0.50, 3)
    srt_cues.append((s2["start"], s2_mid, "وقتی اطلاعات منظم و هماهنگ باشه،"))
    srt_cues.append((s2_mid, s2["end"], "دید بهتری از کسب‌وکار پیدا می‌کنیم."))

    # Cue 5 from seg3
    s3 = meta[2]
    srt_cues.append((s3["start"], s3["end"], "اولویت شما کدوم بخشه؟"))

    srt_text = []
    for i, (st, en, txt) in enumerate(srt_cues, start=1):
        srt_text.append(f"{i}\n{fmt_srt_time(st)} --> {fmt_srt_time(en)}\n{txt}\n")
    (OUT_DIR / "subtitles-v01.srt").write_text("\n".join(srt_text), encoding="utf-8")

    # Save timing JSON for 3D scene & subtitle overlay sync
    timing_json = {
        "voice": VOICE,
        "rate": RATE,
        "duration": 24.0,
        "segments": meta,
        "subtitles": [{"start": st, "end": en, "text": txt} for st, en, txt in srt_cues],
    }
    (BASE / "work" / "vo_timing.json").write_text(json.dumps(timing_json, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {out_wav} ({out_wav.stat().st_size / 1024 / 1024:.2f} MB)")

if __name__ == "__main__":
    meta = asyncio.run(synth_all())
    build_timeline(meta)
