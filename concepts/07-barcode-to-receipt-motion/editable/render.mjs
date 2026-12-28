#!/usr/bin/env node
/**
 * QTaraz Concept 07 — از بارکد تا رسید
 * Deterministic frame-by-frame 1080x1920 @ 30fps renderer via playwright-core + Chrome + FFmpeg pipe.
 */
import { chromium } from 'playwright-core';
import { spawn } from 'child_process';
import path from 'path';

const BASE = '/workspace/qtaraz-media-lab/batch2/07-barcode-to-receipt-motion';
const HTML_URL = 'file://' + path.join(BASE, 'editable/animation.html');
const AUDIO_WAV = path.join(BASE, 'editable/master-audio-v01.wav');
const OUT_MP4 = path.join(BASE, 'output/video-v01.mp4');
const OUT_COVER = path.join(BASE, 'output/cover-v01.png');

const FPS = 30;
const DURATION = 20.0;
const TOTAL_FRAMES = Math.round(FPS * DURATION); // 600 frames

async function main() {
  const browser = await chromium.launch({
    executablePath: '/usr/bin/google-chrome',
    headless: true,
    args: [
      '--no-sandbox',
      '--disable-setuid-sandbox',
      '--disable-dev-shm-usage',
      '--font-render-hinting=none',
      '--force-color-profile=srgb',
    ],
  });

  const page = await browser.newPage({
    viewport: { width: 1080, height: 1920 },
    deviceScaleFactor: 1,
  });

  await page.goto(HTML_URL, { waitUntil: 'load' });
  await page.evaluate(async () => {
    await document.fonts.ready;
  });

  // 1. Render Cover PNG
  await page.evaluate(() => window.renderCover());
  await page.screenshot({ path: OUT_COVER, type: 'png' });
  console.log('Rendered cover:', OUT_COVER);

  // Reload clean state for video timeline
  await page.goto(HTML_URL, { waitUntil: 'load' });
  await page.evaluate(async () => {
    await document.fonts.ready;
  });

  // 2. Spawn FFmpeg accepting PNG stream on stdin + muxing master audio WAV
  const ffmpeg = spawn('ffmpeg', [
    '-y',
    '-f', 'image2pipe',
    '-vcodec', 'png',
    '-r', String(FPS),
    '-i', '-',
    '-i', AUDIO_WAV,
    '-map', '0:v:0',
    '-map', '1:a:0',
    '-c:v', 'libx264',
    '-profile:v', 'high',
    '-level:v', '4.1',
    '-pix_fmt', 'yuv420p',
    '-crf', '18',
    '-preset', 'medium',
    '-c:a', 'aac',
    '-b:a', '192k',
    '-ar', '48000',
    '-movflags', '+faststart',
    '-t', String(DURATION),
    OUT_MP4,
  ], { stdio: ['pipe', 'ignore', 'pipe'] });

  let ffmpegErr = '';
  ffmpeg.stderr.on('data', (d) => { ffmpegErr += d.toString(); });

  const t0 = Date.now();
  for (let frame = 0; frame < TOTAL_FRAMES; frame++) {
    const t = frame / FPS;
    await page.evaluate((time) => window.renderFrame(time), t);
    const pngBuf = await page.screenshot({ type: 'png' });
    const ok = ffmpeg.stdin.write(pngBuf);
    if (!ok) {
      await new Promise((resolve) => ffmpeg.stdin.once('drain', resolve));
    }
    if ((frame + 1) % 100 === 0 || frame === TOTAL_FRAMES - 1) {
      const elapsed = ((Date.now() - t0) / 1000).toFixed(1);
      console.log(`Rendered frame ${frame + 1}/${TOTAL_FRAMES} (${elapsed}s)`);
    }
  }

  ffmpeg.stdin.end();
  const exitCode = await new Promise((resolve) => ffmpeg.on('close', resolve));
  await browser.close();

  if (exitCode !== 0) {
    console.error('FFmpeg failed with code', exitCode);
    console.error(ffmpegErr);
    process.exit(1);
  }
  console.log('Successfully rendered:', OUT_MP4);
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
