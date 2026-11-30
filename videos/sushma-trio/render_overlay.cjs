// overlay.html -> ProRes 4444 with alpha.  env: R (1|2), T1 (seconds), OUT, SX/SY (star position)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), http = require('http'), { spawn } = require('child_process');
const HERE = __dirname, FPS = 30;
const server = http.createServer((q, r) => { const p = path.join(HERE, decodeURIComponent(q.url.split('?')[0]));
  fs.readFile(p, (e, d) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': p.endsWith('.html') ? 'text/html' : 'font/ttf' }); r.end(d); }); });
(async () => {
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const browser = await chromium.launch(); const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto(`http://127.0.0.1:${server.address().port}/overlay.html?r=${process.env.R}${process.env.SX ? `&sx=${process.env.SX}&sy=${process.env.SY}` : ''}`);
  await page.waitForFunction(() => window.ready === true);
  if (process.argv[2] === '--stills') { for (const t of process.argv.slice(3).map(Number)) { await page.evaluate(t => seek(t), t);
      fs.writeFileSync(path.join(HERE, 'out', `ov${process.env.R}_${t}.png`), await page.locator('#c').screenshot({ omitBackground: true })); } await browser.close(); server.close(); return; }
  const n = Math.round(Number(process.env.T1) * FPS);
  const enc = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'png', '-i', '-', '-vf', 'scale=1080:1920:flags=lanczos', '-c:v', 'prores_ks', '-profile:v', '4444', '-pix_fmt', 'yuva444p10le', process.env.OUT], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let f = 0; f < n; f++) { await page.evaluate(t => seek(t), f / FPS); const b = await page.locator('#c').screenshot({ omitBackground: true }); if (!enc.stdin.write(b)) await new Promise(r => enc.stdin.once('drain', r)); }
  enc.stdin.end(); await new Promise(r => enc.on('close', r)); await browser.close(); server.close(); console.log(`overlay r${process.env.R}: ${n} frames`);
})();
