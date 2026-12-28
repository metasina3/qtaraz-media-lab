#!/usr/bin/env node
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { spawn } from 'node:child_process';
import { createRequire } from 'node:module';

const BASE = '/workspace/qtaraz-media-lab/batch2/08-connected-retail-motion';
const FONTS_DIR = '/workspace/qtaraz-media-lab/fonts';
const THREE_DIR = path.join(BASE, 'work/renderer/node_modules/three/build');
const EDITABLE_DIR = path.join(BASE, 'editable');
const OUTPUT_DIR = path.join(BASE, 'output');
const WORK_DIR = path.join(BASE, 'work');

const require = createRequire(path.join(BASE, 'work/renderer/package.json'));
const { chromium } = require('playwright-core');

const mode = process.argv.includes('--preview') ? 'preview' : 'full';
const FPS = 30;
const DURATION = 24.0;
const TOTAL_FRAMES = Math.round(FPS * DURATION);

function startServer() {
  return new Promise((resolve) => {
    const server = http.createServer((req, res) => {
      const urlPath = (req.url || '/').split('?')[0];
      let filePath = null;
      let contentType = 'application/octet-stream';

      if (urlPath === '/' || urlPath === '/scene.html') {
        filePath = path.join(EDITABLE_DIR, 'scene.html');
        contentType = 'text/html; charset=utf-8';
      } else if (urlPath.startsWith('/three/')) {
        filePath = path.join(THREE_DIR, path.basename(urlPath));
        contentType = 'application/javascript; charset=utf-8';
      } else if (urlPath.startsWith('/fonts/')) {
        filePath = path.join(FONTS_DIR, path.basename(urlPath));
        contentType = 'font/ttf';
      }

      if (filePath && fs.existsSync(filePath)) {
        res.writeHead(200, { 'Content-Type': contentType });
        fs.createReadStream(filePath).pipe(res);
      } else {
        res.writeHead(404);
        res.end('Not found');
      }
    });
    server.listen(0, '127.0.0.1', () => {
      resolve({ server, port: server.address().port });
    });
  });
}

async function main() {
  const { server, port } = await startServer();
  const browser = await chromium.launch({
    executablePath: '/usr/bin/google-chrome',
    headless: true,
    args: [
      '--no-sandbox',
      '--disable-setuid-sandbox',
      '--disable-dev-shm-usage',
      '--use-gl=angle',
      '--use-angle=swiftshader',
      '--enable-webgl',
      '--enable-unsafe-swiftshader',
      '--ignore-gpu-blocklist',
      '--window-size=1080,1920',
    ],
  });

  try {
    const page = await browser.newPage({
      viewport: { width: 1080, height: 1920 },
      deviceScaleFactor: 1,
    });

    page.on('console', msg => {
      if (msg.type() === 'error') console.error('[PAGE ERR]', msg.text());
    });
    page.on('pageerror', err => console.error('[PAGE EXCEPTION]', err.message));

    await page.goto('http://127.0.0.1:' + port + '/scene.html', { waitUntil: 'networkidle' });
    await page.waitForFunction(() => window.__SCENE_READY__ === true, null, { timeout: 20000 });
    await page.evaluate(() => document.fonts.ready);

    await page.evaluate(() => window.renderFrame(11.5, { coverMode: true }));
    await page.screenshot({ path: path.join(OUTPUT_DIR, 'cover-v01.png'), type: 'png' });
    console.log('Rendered cover-v01.png');

    if (mode === 'preview') {
      const prevDir = path.join(WORK_DIR, 'preview');
      fs.mkdirSync(prevDir, { recursive: true });
      const times = [1.2, 3.8, 7.2, 11.8, 17.5, 19.2];
      for (let i = 0; i < times.length; i++) {
        const t = times[i];
        await page.evaluate((sec) => window.renderFrame(sec, { coverMode: false }), t);
        const outPath = path.join(prevDir, 'prev_' + String(i + 1).padStart(2, '0') + '_' + t.toFixed(1) + 's.png');
        await page.screenshot({ path: outPath, type: 'png' });
        console.log('Preview ' + (i + 1) + '/' + times.length + ': t=' + t + 's');
      }
    } else {
      const outMp4 = path.join(OUTPUT_DIR, 'video-v01.mp4');
      const audioMaster = path.join(WORK_DIR, 'audio_master.wav');

      const ffArgs = [
        '-y',
        '-f', 'image2pipe',
        '-vcodec', 'png',
        '-r', String(FPS),
        '-i', '-',
        '-i', audioMaster,
        '-map', '0:v:0',
        '-map', '1:a:0',
        '-c:v', 'libx264',
        '-profile:v', 'high',
        '-level', '4.2',
        '-pix_fmt', 'yuv420p',
        '-crf', '18',
        '-preset', 'medium',
        '-c:a', 'aac',
        '-b:a', '192k',
        '-ar', '48000',
        '-movflags', '+faststart',
        '-t', String(DURATION),
        outMp4,
      ];

      const ff = spawn('ffmpeg', ffArgs, { stdio: ['pipe', 'ignore', 'pipe'] });
      let ffErr = '';
      ff.stderr.on('data', d => { ffErr += d.toString(); });

      const t0 = Date.now();
      for (let f = 0; f < TOTAL_FRAMES; f++) {
        const t = f / FPS;
        await page.evaluate((sec) => window.renderFrame(sec, { coverMode: false }), t);
        const buf = await page.screenshot({ type: 'png' });
        if (!ff.stdin.write(buf)) {
          await new Promise(r => ff.stdin.once('drain', r));
        }
        if ((f + 1) % 120 === 0 || f === TOTAL_FRAMES - 1) {
          const elapsed = ((Date.now() - t0) / 1000).toFixed(1);
          console.log('Rendered frame ' + (f + 1) + '/' + TOTAL_FRAMES + ' (' + elapsed + 's elapsed)');
        }
      }
      ff.stdin.end();
      const exitCode = await new Promise(resolve => ff.on('close', resolve));
      if (exitCode !== 0) {
        console.error('FFmpeg failed:', ffErr.slice(-1500));
        process.exit(1);
      }
      const stat = fs.statSync(outMp4);
      console.log('Rendered ' + outMp4 + ' (' + (stat.size / 1024 / 1024).toFixed(2) + ' MB)');
    }
  } finally {
    await browser.close();
    server.close();
  }
}

main().catch(err => {
  console.error(err);
  process.exit(1);
});
