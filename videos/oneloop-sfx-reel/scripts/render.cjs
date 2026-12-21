// Render web/index.html frame by frame (deterministic renderFrame(t)) into PNGs streamed to ffmpeg.
// node scripts/render.cjs <scale 1|2> <out.mp4> [from] [to] [fps]     (run from videos/oneloop-sfx-reel)
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const [scale = '2', out = 'out/video_4k.mp4', from = '0', to = '', fpsArg = '30'] = process.argv.slice(2);
(async () => {
  const fps = +fpsArg;
  const browser = await chromium.launch({ args: ['--disable-gpu-vsync', '--force-color-profile=srgb'] });
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  await page.goto('file://' + path.resolve('web/index.html') + '?s=' + scale);
  await page.evaluate(() => window.ready);
  const total = await page.evaluate(() => window.REEL.total);
  const t0 = +from, t1 = to ? +to : total, n = Math.round((t1 - t0) * fps);
  const crf = scale === '2' ? '12' : '16';
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'png', '-i', '-',
    '-c:v', 'libx264', '-preset', scale === '2' ? 'slow' : 'veryfast', '-crf', crf, '-pix_fmt', 'yuv420p',
    '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const started = Date.now();
  for (let k = 0; k < n; k++) {
    const t = t0 + k / fps;
    const b64 = await page.evaluate(tt => { window.renderFrame(tt); return document.getElementById('c').toDataURL('image/png').slice(22); }, t);
    if (!ff.stdin.write(Buffer.from(b64, 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
    if (k % 30 === 0) console.log(`frame ${k}/${n}  ${((Date.now() - started) / 1000).toFixed(0)} s`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await browser.close(); console.log('wrote', out);
})();
