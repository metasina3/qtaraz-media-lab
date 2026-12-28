#!/usr/bin/env python3
"""Turn generated still plates into a moving 1080x1920 shot.

One plate gives a 2.5D camera move, with parallax from an estimated depth map.
Several plates of the same framing are keyframes: RIFE synthesises the motion
between them, so a drawer closes or a head turns inside the camera move.

  tools/shot.py --plate a.jpg --plate b.jpg@0.9 --hold 0.4 --duration 3 \
      --zoom 1.02 1.08 --pan 0 0.6 --parallax 0.03 --out shot.mp4

"b.jpg@0.9" means the action takes 0.9 s to arrive at that plate; --hold is the
time on the first plate before it starts, and the last plate holds to the end.
Pan, tilt and handheld are in percent of frame size.
"""
import argparse
import hashlib
import os
import subprocess
from pathlib import Path

import cv2
import numpy as np
import onnxruntime as ort

W, H = 1080, 1920
PLATE_W, PLATE_H = 1440, 2560
CACHE = Path(os.environ.get("QTARAZ_CACHE", Path.home() / ".cache/qtaraz-reels"))
_sessions = {}


def model(name):
    if name not in _sessions:
        opts = ort.SessionOptions()
        opts.log_severity_level = 3
        _sessions[name] = ort.InferenceSession(
            str(CACHE / "models" / name), opts, providers=["CPUExecutionProvider"]
        )
    return _sessions[name]


def upscale4(img):
    """Real-ESRGAN x4 in overlapping 128 px tiles, feathered so no seam shows."""
    net = model("realesrgan/model.onnx")
    name = net.get_inputs()[0].name
    tile, overlap = 128, 16
    step = tile - overlap
    h, w = img.shape[:2]
    pad_h = (-(h - tile)) % step if h > tile else tile - h
    pad_w = (-(w - tile)) % step if w > tile else tile - w
    src = cv2.copyMakeBorder(img, 0, pad_h, 0, pad_w, cv2.BORDER_REFLECT_101)
    ramp = np.minimum(np.arange(tile * 4) + 1, tile * 4 - np.arange(tile * 4))
    ramp = np.clip(ramp / (overlap * 4), 0, 1).astype(np.float32)
    weight = np.outer(ramp, ramp)[..., None]
    out = np.zeros((src.shape[0] * 4, src.shape[1] * 4, 3), np.float32)
    total = np.zeros(out.shape[:2] + (1,), np.float32)
    for y in range(0, src.shape[0] - tile + 1, step):
        for x in range(0, src.shape[1] - tile + 1, step):
            t = src[y : y + tile, x : x + tile].transpose(2, 0, 1)[None]
            r = net.run(None, {name: t})[0][0].transpose(1, 2, 0)
            ys, xs = slice(y * 4, (y + tile) * 4), slice(x * 4, (x + tile) * 4)
            out[ys, xs] += r * weight
            total[ys, xs] += weight
    return np.clip(out / total, 0, 1)[: h * 4, : w * 4]


def load_plate(path):
    """RGB float plate at 1440x2560, cropped to 9:16 and upscaled once, then cached."""
    raw = Path(path).read_bytes()
    cached = CACHE / "plates" / (hashlib.sha256(raw).hexdigest()[:20] + ".png")
    if cached.exists():
        img = cv2.imread(str(cached))
    else:
        img = cv2.imdecode(np.frombuffer(raw, np.uint8), cv2.IMREAD_COLOR)
        if img is None:
            raise SystemExit(f"Not an image: {path}")
        h, w = img.shape[:2]
        cw, ch = min(w, round(h * 9 / 16)), min(h, round(w * 16 / 9))
        img = img[(h - ch) // 2 : (h + ch) // 2, (w - cw) // 2 : (w + cw) // 2]
        if img.shape[1] < PLATE_W:
            rgb = img[..., ::-1].astype(np.float32) / 255
            img = (upscale4(rgb)[..., ::-1] * 255).round().astype(np.uint8)
        img = cv2.resize(img, (PLATE_W, PLATE_H), interpolation=cv2.INTER_AREA)
        cached.parent.mkdir(parents=True, exist_ok=True)
        cv2.imwrite(str(cached), img)
    return img[..., ::-1].astype(np.float32) / 255


def depth_of(rgb):
    """Relative depth at output size: 0 is far, 1 is near."""
    small = cv2.resize(rgb, (518, 924), interpolation=cv2.INTER_AREA)
    x = (small - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]
    net = model("depth_anything_v2_small.onnx")
    d = net.run(None, {net.get_inputs()[0].name: x.transpose(2, 0, 1)[None].astype(np.float32)})[0]
    d = d.squeeze().astype(np.float32)
    lo, hi = np.percentile(d, [1, 99])
    d = np.clip((d - lo) / (hi - lo), 0, 1)
    # Grow the foreground slightly: stretching lands on background, not on faces and hands.
    d = cv2.dilate(d, np.ones((5, 5), np.uint8))
    return cv2.GaussianBlur(cv2.resize(d, (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 4)


def lock(prev, nxt):
    """Make an edited plate match the previous one everywhere except where the action is.

    Image editing shifts exposure and framing by a hair. That reads as flicker, so align,
    match colour, and keep only the parts that really changed. Returns the plate and the
    action boxes for RIFE.
    """
    small = lambda i: cv2.resize(cv2.cvtColor(i, cv2.COLOR_RGB2GRAY), (PLATE_W // 4, PLATE_H // 4), interpolation=cv2.INTER_AREA)
    warp = np.eye(2, 3, dtype=np.float32)
    try:
        stop = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 80, 1e-6)
        _, warp = cv2.findTransformECC(small(prev), small(nxt), warp, cv2.MOTION_AFFINE, stop, None, 5)
        warp[:, 2] *= 4
        nxt = cv2.warpAffine(nxt, warp, (PLATE_W, PLATE_H), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP,
                             borderMode=cv2.BORDER_REPLICATE)
    except cv2.error:
        print("warning: plates could not be aligned; check the shot for drift")
    still = np.abs(prev - nxt).mean(2) < 0.06
    for c in range(3):
        gain, bias = np.polyfit(nxt[..., c][still][::97], prev[..., c][still][::97], 1)
        nxt[..., c] = nxt[..., c] * gain + bias

    # Relative to brightness, or movement in the shadows is missed and leaves a ghost.
    diff = np.abs(prev - nxt).mean(2) / (0.25 + np.maximum(prev, nxt).mean(2))
    diff = cv2.GaussianBlur(diff, (0, 0), 6)
    moved = cv2.morphologyEx((diff > 0.085).astype(np.uint8), cv2.MORPH_OPEN, np.ones((15, 15), np.uint8))
    moved = cv2.dilate(moved, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (71, 71)))
    count, labels, stats, _ = cv2.connectedComponentsWithStats(moved)
    boxes, keep = [], np.zeros_like(moved)
    for n in range(1, count):
        x, y, w, h, area = stats[n]
        if area < 12000:
            continue
        keep[labels == n] = 1
        box = []
        for lo, length, size in ((y, h, PLATE_H), (x, w, PLATE_W)):
            span = min(-(-(length + 96) // 64) * 64, size // 64 * 64)
            start = int(np.clip(lo + length // 2 - span // 2, 0, size - span))
            box.append(slice(start, start + span))
        boxes.append(tuple(box))
    mask = cv2.GaussianBlur(keep.astype(np.float32), (0, 0), 12)[..., None]
    return np.clip(prev * (1 - mask) + nxt * mask, 0, 1), boxes


def between(a, b, t, boxes):
    """The frame at time t (0..1) between two locked plates."""
    out = a * (1 - t) + b * t
    net = model("rife_v425lite.onnx")
    for ys, xs in boxes:
        blob = lambda i: i[ys, xs].transpose(2, 0, 1)[None]
        r = net.run(None, {"img0": blob(a), "img1": blob(b), "timestep": np.full((1, 1, 1, 1), t, np.float32)})
        out[ys, xs] = r[0][0].transpose(1, 2, 0)
    return out


def smooth(t):
    return t * t * (3 - 2 * t)


def camera(img, depth, zoom, pan, tilt, parallax):
    """Backward-warp the plate through a virtual camera; near pixels move more."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dx, dy = pan / 100 * W, tilt / 100 * H
    sx, sy = xx, yy
    for _ in range(4):
        d = cv2.remap(depth, sx.astype(np.float32), sy.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        z = zoom * (1 + parallax * (zoom - 1) * 10 * (d - 0.5))
        k = 1 + parallax * 20 * (d - 0.5)
        sx = (xx - W / 2) / z + W / 2 + dx * k
        sy = (yy - H / 2) / z + H / 2 + dy * k
    s = PLATE_W / W
    return cv2.remap(img, (sx * s).astype(np.float32), (sy * s).astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101)


def encoder(path, fps):
    """ffmpeg process that takes raw RGB frames; near-lossless, for editing."""
    return subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(fps), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264",
         "-preset", "medium", "-crf", "10", "-pix_fmt", "yuv420p", "-colorspace", "bt709",
         "-color_primaries", "bt709", "-color_trc", "bt709", str(path)],
        stdin=subprocess.PIPE,
    )


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--plate", action="append", required=True, metavar="IMG[@SECONDS]")
    p.add_argument("--hold", type=float, default=0.0)
    p.add_argument("--duration", type=float, required=True)
    p.add_argument("--fps", type=int, default=30)
    p.add_argument("--zoom", type=float, nargs=2, default=[1.03, 1.08], metavar=("FROM", "TO"))
    p.add_argument("--pan", type=float, nargs=2, default=[0, 0], metavar=("FROM", "TO"))
    p.add_argument("--tilt", type=float, nargs=2, default=[0, 0], metavar=("FROM", "TO"))
    p.add_argument("--parallax", type=float, default=0.03)
    p.add_argument("--handheld", type=float, default=0.0)
    p.add_argument("--linear", action="store_true", help="constant-speed move, for cutting mid-motion")
    p.add_argument("--grain", type=float, default=0.012)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--out", required=True)
    a = p.parse_args()

    plates, arrive = [], []
    clock = a.hold
    for i, spec in enumerate(a.plate):
        path, _, secs = spec.rpartition("@") if "@" in spec else (spec, "", "0")
        if i:
            if float(secs) <= 0:
                p.error(f"plate {i + 1} needs @SECONDS")
            clock += float(secs)
        plates.append(load_plate(path))
        arrive.append(clock)
    if clock > a.duration:
        p.error("the plates' timing is longer than --duration")
    actions = []
    for i in range(1, len(plates)):
        plates[i], boxes = lock(plates[i - 1], plates[i])
        actions.append(boxes)
        print(f"plate {i + 1}: action in", [(b[1].start, b[0].start, b[1].stop, b[0].stop) for b in boxes])
    depths = [depth_of(x) for x in plates]

    rng = np.random.default_rng(a.seed)
    phase = rng.uniform(0, 6.28, 6)
    frames = round(a.duration * a.fps)
    enc = encoder(a.out, a.fps)
    for f in range(frames):
        t = f / a.fps
        i = max(0, sum(t >= x for x in arrive) - 1)
        if i + 1 < len(plates) and t > arrive[i]:
            m = smooth((t - arrive[i]) / (arrive[i + 1] - arrive[i]))
            img = between(plates[i], plates[i + 1], m, actions[i])
            depth = depths[i] * (1 - m) + depths[i + 1] * m
        else:
            img, depth = plates[i], depths[i]
        u = f / max(1, frames - 1)
        u = u if a.linear else smooth(u)
        mix = lambda r: r[0] + (r[1] - r[0]) * u
        sway = [np.sin(t * w * 6.28 + phase[j]) for j, w in enumerate((0.31, 0.73, 1.3, 0.27, 0.81, 1.1))]
        hx = a.handheld * (sway[0] + 0.4 * sway[1] + 0.15 * sway[2])
        hy = a.handheld * 0.6 * (sway[3] + 0.4 * sway[4] + 0.15 * sway[5])
        frame = camera(img, depth, mix(a.zoom), mix(a.pan) + hx, mix(a.tilt) + hy, a.parallax)
        if a.grain:
            noise = rng.standard_normal((H, W, 1), dtype=np.float32)
            frame = frame + cv2.GaussianBlur(noise, (0, 0), 0.7)[..., None] * a.grain * 1.8
        enc.stdin.write((np.clip(frame, 0, 1) * 255).round().astype(np.uint8).tobytes())
    enc.stdin.close()
    if enc.wait():
        raise SystemExit("ffmpeg failed")
    print(f"{a.out}: {frames} frames at {a.fps} fps")


if __name__ == "__main__":
    main()
