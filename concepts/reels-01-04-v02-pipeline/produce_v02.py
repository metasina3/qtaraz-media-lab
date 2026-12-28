#!/usr/bin/env python3
"""Generate and mix separately versioned Persian narration for QTaraz reels 01–04.

Dependencies: ffmpeg, ffprobe, numpy, edge-tts.
Default layout (staging):
  <root>/concepts/<concept>/output/                 original v01 files (read-only)
  <root>/batch2/reels-01-04-v02/<concept>/output/   new v02 files

Usage:
  python produce_v02.py
  python produce_v02.py --concept 01-sales-vs-profit
  python produce_v02.py --source-root /path/to/repo --offline

The script never writes into the source concepts directory.
"""
import argparse
import asyncio
import hashlib
import importlib.metadata
import json
import re
import struct
import subprocess
import tempfile
import wave
from pathlib import Path

import numpy as np

SR = 48000
STAGE = Path(__file__).resolve().parent.parent
EDITABLE = Path(__file__).resolve().parent
VOICES = {
    "01-sales-vs-profit": "fa-IR-FaridNeural",
    "02-inventory-mismatch": "fa-IR-FaridNeural",
    "03-mobile-retail-concept": "fa-IR-DilaraNeural",
    "04-voucher-questions": "fa-IR-DilaraNeural",
}
RATES = [0, 5, 10, 15, 20, 25, 30, 35]
LEAD = 0.08
TAIL = 0.08


def run(cmd, data=None):
    p = subprocess.run([str(c) for c in cmd], input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode:
        raise RuntimeError(f"Command failed: {cmd}\n{p.stderr.decode(errors='replace')}")
    return p


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def probe(path):
    return json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path]).stdout)


def decode(path, channels=1):
    p = run(["ffmpeg", "-v", "error", "-i", path, "-map", "0:a:0", "-f", "f32le",
             "-acodec", "pcm_f32le", "-ac", channels, "-ar", SR, "-"])
    x = np.frombuffer(p.stdout, dtype="<f4").copy()
    return x if channels == 1 else x.reshape(-1, channels)


def raw_filter(x, channels, filters):
    p = run(["ffmpeg", "-hide_banner", "-nostats", "-f", "f32le", "-ar", SR, "-ac", channels,
             "-i", "-", "-af", filters, "-f", "f32le", "-ar", SR, "-ac", channels, "-"],
            np.asarray(x, dtype="<f4").tobytes())
    y = np.frombuffer(p.stdout, dtype="<f4").copy()
    return y if channels == 1 else y.reshape(-1, channels)


def loudness(x, channels=1):
    p = run(["ffmpeg", "-hide_banner", "-nostats", "-f", "f32le", "-ar", SR, "-ac", channels,
             "-i", "-", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
            np.asarray(x, dtype="<f4").tobytes())
    text = p.stderr.decode(errors="replace")
    d = json.loads(text[text.rfind("{"):text.rfind("}") + 1])
    return {"lufs": float(d["input_i"]), "true_peak_dbtp": float(d["input_tp"]),
            "lra": float(d["input_lra"])}


def file_loudness(path):
    p = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-map", "0:a:0",
             "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"])
    text = p.stderr.decode(errors="replace")
    d = json.loads(text[text.rfind("{"):text.rfind("}") + 1])
    return {"lufs": float(d["input_i"]), "true_peak_dbtp": float(d["input_tp"]),
            "lra": float(d["input_lra"])}


def db(v):
    return float(20 * np.log10(max(float(v), 1e-12)))


def gain(x, amount):
    return x * (10 ** (amount / 20))


def parse_srt(path):
    cues = []
    def seconds(s):
        h, m, rest = s.strip().replace(",", ".").split(":")
        return int(h) * 3600 + int(m) * 60 + float(rest)
    for block in re.split(r"\n\s*\n", path.read_text(encoding="utf-8-sig").strip()):
        lines = block.splitlines()
        a, b = lines[1].split("-->")
        cues.append({"index": int(lines[0]), "start": seconds(a), "end": seconds(b),
                     "subtitle": "\n".join(lines[2:])})
    return cues


def spoken_text(subtitle):
    """Preserve the subtitle wording; only adapt punctuation and spoken ordinals."""
    lines = [line.strip() for line in subtitle.splitlines() if line.strip()]
    ordinals = {"سؤال ۱": "سؤال اول", "سؤال ۲": "سؤال دوم", "سؤال ۳": "سؤال سوم"}
    lines[0] = ordinals.get(lines[0], lines[0])
    if len(lines) == 1:
        return lines[0]
    # A semicolon keeps a natural but shorter pause between the two displayed lines.
    return "؛ ".join(line.rstrip(".") for line in lines[:-1]) + "؛ " + lines[-1]


def activity(x):
    hop = SR // 100  # 10 ms
    padded = np.pad(x, (0, (-len(x)) % hop))
    frames = padded.reshape(-1, hop)
    rms = np.sqrt(np.mean(frames.astype(np.float64) ** 2, axis=1))
    levels = 20 * np.log10(rms + 1e-12)
    if levels.max() < -60:
        raise RuntimeError("Silent or nearly silent narration")
    threshold = max(-55.0, float(levels.max()) - 45.0)
    active = np.flatnonzero(levels > threshold)
    return int(active[0] * hop), int(min(len(x), (active[-1] + 1) * hop))


def trim(x):
    a, b = activity(x)
    a = max(0, a - int(0.03 * SR))
    b = min(len(x), b + int(0.08 * SR))
    y = x[a:b].copy()
    # Very short fades affect only the retained low-level margins.
    n = int(0.005 * SR)
    y[:n] *= np.linspace(0, 1, n)
    y[-n:] *= np.linspace(1, 0, n)
    return y, a / SR, (len(x) - b) / SR


class Synth:
    def __init__(self, offline=False):
        self.offline = offline
        self.errors = []

    async def get(self, concept, index, text, voice, rate):
        key = hashlib.sha256(json.dumps([text, voice, rate], ensure_ascii=False).encode()).hexdigest()[:12]
        folder = EDITABLE / "tts" / concept
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / f"cue-{index:02d}-{rate:+d}-{key}.mp3"
        if not path.exists():
            if self.offline:
                raise RuntimeError(f"Missing cached narration: {path}")
            import edge_tts
            for attempt in range(1, 4):
                try:
                    tmp = path.with_suffix(".part")
                    await edge_tts.Communicate(text, voice, rate=f"{rate:+d}%", pitch="+0Hz").save(str(tmp))
                    if tmp.stat().st_size == 0:
                        raise RuntimeError("Empty TTS response")
                    tmp.replace(path)
                    break
                except Exception as e:
                    msg = f"{concept} cue {index}, rate {rate:+d}%, attempt {attempt}: {type(e).__name__}: {e}"
                    self.errors.append(msg)
                    print(msg, flush=True)
                    if attempt == 3:
                        raise
                    await asyncio.sleep(attempt * 2)
        return path


def fit_length(x, n):
    if len(x) >= n:
        return x[:n].copy()
    pad = [(0, n - len(x))] + [(0, 0)] * (x.ndim - 1)
    return np.pad(x, pad)


def write_wav(path, x):
    if np.max(np.abs(x)) >= 1:
        raise RuntimeError(f"Clipping prevented: {path}")
    pcm = np.round(x * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1 if x.ndim == 1 else x.shape[1])
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def mp4_atoms(path):
    atoms = []
    size = path.stat().st_size
    with open(path, "rb") as f:
        pos = 0
        while pos + 8 <= size:
            f.seek(pos)
            n, kind = struct.unpack(">I4s", f.read(8))
            if n == 1:
                n = struct.unpack(">Q", f.read(8))[0]
            elif n == 0:
                n = size - pos
            if n < 8:
                raise RuntimeError("Invalid MP4 atom")
            atoms.append(kind.decode("ascii", errors="replace"))
            pos += n
    return atoms


def video_hash(path):
    return run(["ffmpeg", "-v", "error", "-i", path, "-map", "0:v:0", "-c", "copy",
                "-f", "hash", "-hash", "sha256", "-"]).stdout.decode().strip()


def normalize_voice(x, target=-16.0):
    # Gentle compression controls peaks while preserving natural dynamics.
    y = raw_filter(x, 1, "highpass=f=70,acompressor=threshold=0.125:ratio=2:attack=8:release=120:makeup=1")
    y = fit_length(y, len(x))
    for _ in range(5):
        m = loudness(y, 1)
        y = gain(y, target - m["lufs"])
        m2 = loudness(y, 1)
        if m2["true_peak_dbtp"] > -2.0:
            y = fit_length(raw_filter(y, 1, "alimiter=limit=0.75:attack=5:release=60:level=false:latency=true"), len(x))
            continue
        if abs(m2["lufs"] - target) <= 0.1:
            break
    return y


async def produce(concept, source_root, synth):
    src = source_root / "concepts" / concept / "output"
    dst = STAGE / concept / "output"
    dst.mkdir(parents=True, exist_ok=True)
    if src.resolve() == dst.resolve():
        raise RuntimeError("Refusing to write into the original output directory")
    before = {p.name: sha(p) for p in sorted(src.iterdir()) if p.is_file()}
    video = src / "video-v01.mp4"
    info = probe(video)
    vs = next(s for s in info["streams"] if s["codec_type"] == "video")
    duration = float(vs["duration"])
    n = round(duration * SR)
    cues = parse_srt(src / "subtitles-v01.srt")
    voice = VOICES[concept]
    track = np.zeros(n, dtype=np.float32)
    records = []
    used = set()

    for q in cues:
        text = spoken_text(q["subtitle"])
        window = q["end"] - q["start"]
        attempts = []
        chosen = None
        for rate in RATES:
            path = await synth.get(concept, q["index"], text, voice, rate)
            x = decode(path, 1)
            y, lead_removed, tail_removed = trim(x)
            length = len(y) / SR
            attempts.append({"rate_percent": rate, "trimmed_duration": round(length, 3)})
            if length <= window - LEAD - TAIL:
                chosen = (rate, path, y, lead_removed, tail_removed, LEAD)
                break
            if length <= window - 0.06:
                chosen = (rate, path, y, lead_removed, tail_removed, 0.03)
                break
        if chosen is None:
            raise RuntimeError(f"{concept} cue {q['index']} does not fit; refusing to cut speech. {attempts}")
        rate, path, y, lead_removed, tail_removed, lead = chosen
        used.add(path)
        # Balance individual lines before assembling the full track.
        line_l = loudness(y, 1)["lufs"]
        y = gain(y, -18.0 - line_l)
        start = round((q["start"] + lead) * SR)
        end = start + len(y)
        if start < round(q["start"] * SR) or end > round(q["end"] * SR) or end > n:
            raise RuntimeError("Cue placement outside its window")
        if np.any(track[start:end]):
            raise RuntimeError("Overlapping narration")
        track[start:end] = y
        records.append({
            **q, "spoken_text": text, "rate_percent": rate,
            "placed_start": round(start / SR, 4), "placed_end": round(end / SR, 4),
            "remaining_in_window": round(q["end"] - end / SR, 4),
            "leading_silence_removed": round(lead_removed, 3),
            "trailing_silence_removed": round(tail_removed, 3),
            "tts_file": str(path.relative_to(STAGE)),
            "attempts": attempts,
        })
        print(f"{concept} cue {q['index']}: {start/SR:.3f}-{end/SR:.3f}, rate {rate:+d}%", flush=True)

    vo = normalize_voice(track)
    # Remove any compressor/filter residue outside the placed speech segments.
    mask = np.zeros(n, dtype=bool)
    for r in records:
        mask[round(r["placed_start"] * SR):round(r["placed_end"] * SR)] = True
    vo[~mask] = 0
    for _ in range(3):
        m = loudness(vo, 1)
        if abs(m["lufs"] + 16) < 0.05:
            break
        vo = gain(vo, -16 - m["lufs"])
    wav = dst / "voiceover-v02.wav"
    write_wav(wav, vo)
    vo = decode(wav, 1)

    ambient = fit_length(decode(video, 2), n)
    original_ambient = loudness(ambient, 2)

    # Smooth additional ducking under speech; ambience rises slightly in pauses.
    envelope = np.zeros(n, dtype=np.float32)
    for r in records:
        a = round(r["placed_start"] * SR)
        b = round(r["placed_end"] * SR)
        envelope[a:b] = 1
    # 150 ms moving average via cumulative sum.
    k = int(0.15 * SR)
    padded = np.pad(envelope, (k // 2, k - k // 2))
    cs = np.concatenate([[0.0], np.cumsum(padded, dtype=np.float64)])
    envelope = ((cs[k:k+n] - cs[:n]) / k).astype(np.float32)
    bed = ambient * (10 ** (-3.0 * envelope / 20))[:, None]
    bed_l = loudness(bed, 2)
    bed = gain(bed, -29.0 - bed_l["lufs"])

    # Duplicate narration equally to both stereo channels. Compensate by -3.01 dB
    # so the stereo narration retains the same integrated loudness as the mono WAV.
    # Adding continuous ambience changes loudness gating. Normalize the complete mix
    # with a constant gain, and compensate the ambient bed beforehand so its final
    # integrated level remains -29 LUFS. The standalone WAV stays at -16 LUFS.
    base_vo = np.repeat((vo / np.sqrt(2))[:, None], 2, axis=1)
    base_bed = bed.copy()
    master_db = 0.0
    candidates = []
    for _ in range(6):
        stereo_vo = gain(base_vo, master_db)
        bed = base_bed.copy()
        mix = stereo_vo + bed
        mix_l = loudness(mix, 2)
        candidates.append((abs(mix_l["lufs"] + 16.0), master_db, stereo_vo, mix, mix_l))
        delta = -16.0 - mix_l["lufs"]
        if abs(delta) <= 0.1:
            break
        master_db += delta
    # Search a small range if gating causes the measurement to jump.
    if min(c[0] for c in candidates) > 0.3:
        for g in np.arange(-1.0, 3.01, 0.25):
            stereo_vo = gain(base_vo, float(g))
            mix = stereo_vo + base_bed
            mix_l = loudness(mix, 2)
            candidates.append((abs(mix_l["lufs"] + 16.0), float(g), stereo_vo, mix, mix_l))
            if candidates[-1][0] <= 0.1:
                break
    _, mix_voice_gain, stereo_vo, mix, mix_l = min(candidates, key=lambda c: c[0])
    bed = base_bed
    if mix_l["true_peak_dbtp"] > -1.5:
        mix = fit_length(raw_filter(mix, 2, "alimiter=limit=0.8:attack=5:release=60:level=false:latency=true"), n)
        mix_l = loudness(mix, 2)
    if abs(mix_l["lufs"] + 16.0) > 0.7 or mix_l["true_peak_dbtp"] > -1.0:
        raise RuntimeError(f"Unexpected mix loudness: {mix_l}")

    out = dst / "video-v02.mp4"
    with tempfile.TemporaryDirectory(prefix="qtaraz-v02-") as td:
        raw = Path(td) / "mix.f32"
        raw.write_bytes(np.asarray(mix, dtype="<f4").tobytes())
        run(["ffmpeg", "-v", "error", "-y", "-i", video,
             "-f", "f32le", "-ar", SR, "-ac", 2, "-i", raw,
             "-map", "0:v:0", "-map", "1:a:0", "-map_metadata", "0",
             "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", SR, "-ac", 2,
             "-metadata:s:a:0", "language=fas",
             "-t", f"{duration:.6f}", "-movflags", "+faststart", out])

    after = {p.name: sha(p) for p in sorted(src.iterdir()) if p.is_file()}
    if before != after:
        raise RuntimeError("Original files changed during production")

    report = {
        "concept": concept, "voice": voice, "duration": duration,
        "edge_tts_version": importlib.metadata.version("edge-tts"),
        "ffmpeg_version": run(["ffmpeg", "-version"]).stdout.decode().splitlines()[0],
        "subtitles": "subtitles-v01.srt",
        "source_sha256": before,
        "cues": records,
        "loudness": {
            "original_ambient": original_ambient,
            "ambient_in_mix": loudness(bed, 2),
            "voiceover_wav": file_loudness(wav),
            "voiceover_in_stereo_mix": loudness(stereo_vo, 2),
             "final_mix": file_loudness(out),
            "mix_voice_gain_db": round(mix_voice_gain, 3),
        },
        "generation_errors": list(synth.errors),
    }
    (EDITABLE / f"{concept}-production.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Remove only unused TTS attempts created by this script for this concept.
    for p in (EDITABLE / "tts" / concept).glob("cue-*.mp3"):
        if p not in used:
            p.unlink()
    for p in (EDITABLE / "tts" / concept).glob("*.part"):
        p.unlink()
    return report


async def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--source-root", type=Path, default=STAGE.parent.parent)
    ap.add_argument("--concept", choices=list(VOICES), action="append")
    ap.add_argument("--offline", action="store_true", help="Reuse saved TTS clips without network access")
    args = ap.parse_args()
    concepts = args.concept or list(VOICES)
    sem = asyncio.Semaphore(4)

    async def one(c):
        async with sem:
            await produce(c, args.source_root.resolve(), Synth(args.offline))
    await asyncio.gather(*(one(c) for c in concepts))


if __name__ == "__main__":
    asyncio.run(main())
