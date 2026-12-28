#!/usr/bin/env python3
"""Verify the rendered v02 files and write editable/qa-v02.json."""
import json
import re
import wave
import numpy as np
from produce_v02 import *

def volume(path):
    p = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-map", "0:a:0",
             "-af", "volumedetect", "-f", "null", "-"])
    t = p.stderr.decode()
    return {k: float(re.search(k + r":\s*(-?[\d.]+)", t).group(1))
            for k in ("mean_volume", "max_volume")}

def envelope(x):
    hop = 480
    x = x[:len(x)//hop*hop]
    return np.sqrt(np.mean(x.reshape(-1, hop).astype(np.float64)**2, axis=1))

def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--source-root", type=Path, default=STAGE.parent.parent)
    args = ap.parse_args()
    results = {}
    for c in VOICES:
        src = args.source_root / "concepts" / c / "output"
        dst = STAGE / c / "output"
        prod = json.loads((EDITABLE / f"{c}-production.json").read_text())
        v1, v2, wav = src / "video-v01.mp4", dst / "video-v02.mp4", dst / "voiceover-v02.wav"
        p1, p2, pw = probe(v1), probe(v2), probe(wav)
        video = next(s for s in p2["streams"] if s["codec_type"] == "video")
        audio = next(s for s in p2["streams"] if s["codec_type"] == "audio")
        with wave.open(str(wav)) as w:
            fmt = dict(channels=w.getnchannels(), sample_rate=w.getframerate(),
                       bits=w.getsampwidth()*8, frames=w.getnframes())
            pcm = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2")
        x = pcm.astype(np.float32) / 32768
        mix = decode(v2, 2)
        ambient = decode(v1, 2)
        duration = float(p1["format"]["duration"])
        assert float(p2["format"]["duration"]) == duration
        assert float(video["duration"]) == duration
        assert float(audio["duration"]) == duration, audio
        assert fmt == dict(channels=1, sample_rate=48000, bits=16, frames=round(duration*48000)), fmt
        assert (video["codec_name"], video["width"], video["height"]) == ("h264", 1080, 1920)
        assert (audio["codec_name"], audio["sample_rate"], audio["channels"]) == ("aac", "48000", 2)
        assert v2.stat().st_size < 14_000_000
        assert wav.stat().st_size < 3_500_000
        atoms = mp4_atoms(v2)
        assert atoms.index("moov") < atoms.index("mdat")
        h1, h2 = video_hash(v1), video_hash(v2)
        assert h1 == h2
        for p in (v2, wav):
            dec = run(["ffmpeg", "-v", "error", "-i", p, "-f", "null", "-"])
            assert not dec.stderr, dec.stderr
        clipped = int(np.sum(np.abs(pcm.astype(np.int32)) >= 32767))
        assert clipped == 0

        outside = np.ones(len(x), dtype=bool)
        cues = []
        previous_end = 0
        for q in prod["cues"]:
            a, b = round(q["start"]*SR), round(q["end"]*SR)
            pa, pb = round(q["placed_start"]*SR), round(q["placed_end"]*SR)
            assert a <= pa < pb <= b <= len(x)
            assert pa >= previous_end
            previous_end = pb
            outside[pa:pb] = False
            seg = x[a:b]
            active_a, active_b = activity(seg)
            # Compare the delivered segment with the complete saved TTS source.
            original, _, _ = trim(decode(STAGE / q["tts_file"], 1))
            placed = x[pa:pb]
            assert len(original) == len(placed)
            corr = float(np.corrcoef(envelope(original), envelope(placed))[0, 1])
            # Check the final 150 ms of the source speech is retained.
            tail_n = min(len(original), int(.3*SR))
            tail_corr = float(np.corrcoef(envelope(original[-tail_n:]), envelope(placed[-tail_n:]))[0, 1])
            mono_mix = mix[pa:pb].mean(axis=1)
            mix_corr = float(np.corrcoef(placed, mono_mix)[0, 1])
            rms = db(np.sqrt(np.mean(placed**2)))
            assert rms > -35 and corr > .93 and tail_corr > .95 and mix_corr > .9, (c,q["index"],rms,corr,tail_corr,mix_corr)
            cues.append(dict(index=q["index"], window=[q["start"],q["end"]],
                             detected_speech=[round(q["start"]+active_a/SR,3),round(q["start"]+active_b/SR,3)],
                             rate_percent=q["rate_percent"], rms_dbfs=round(rms,2),
                             source_correlation=round(corr,5), ending_correlation=round(tail_corr,5),
                             mix_correlation=round(mix_corr,5)))
        assert not np.any(x[outside]), "Voiceover outside placed cues"
        unchanged = all(sha(src/name) == h for name,h in prod["source_sha256"].items())
        assert unchanged
        results[c] = dict(
            duration=duration,
            video=dict(path=str(v2), bytes=v2.stat().st_size, sha256=sha(v2),
                       width=video["width"],height=video["height"],fps=video["r_frame_rate"],
                       codec=video["codec_name"],audio_codec=audio["codec_name"],
                       audio_sample_rate=audio["sample_rate"],audio_channels=audio["channels"],
                       audio_duration=float(audio["duration"]),mp4_atoms=atoms,
                       video_stream_sha256=h2,video_identical_to_v01=h1==h2,
                       loudness=file_loudness(v2),volume=volume(v2)),
            voiceover=dict(path=str(wav),bytes=wav.stat().st_size,sha256=sha(wav),
                           duration=fmt["frames"]/SR,**fmt,clipped_samples=clipped,
                           loudness=file_loudness(wav),volume=volume(wav)),
            original_ambient=dict(loudness=file_loudness(v1),volume=volume(v1)),
            ambient_in_mix=prod["loudness"]["ambient_in_mix"],
            cues=cues,originals_unchanged=unchanged,full_decode="passed")
        print(c, "passed", flush=True)
    (EDITABLE/"qa-v02.json").write_text(json.dumps(results,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

if __name__ == "__main__":
    main()
