// node scripts/stills.mjs OUTDIR t1 t2 ...  (seconds) -> one bundle, many stills
import { bundle } from '@remotion/bundler';
import { renderStill, selectComposition } from '@remotion/renderer';
import path from 'node:path';
import fs from 'node:fs';
const [out, ...ts] = process.argv.slice(2);
fs.mkdirSync(out, { recursive: true });
const browserExecutable = '/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell';
const exe = browserExecutable;
const serveUrl = await bundle({ entryPoint: path.resolve('src/index.ts'), publicDir: path.resolve('public') });
const composition = await selectComposition({ serveUrl, id: 'Reel3Anim', browserExecutable: exe, chromiumOptions: { gl: 'angle' } });
for (const t of ts) {
  const frame = Math.round(Number(t) * 30);
  const t0 = Date.now();
  await renderStill({ serveUrl, composition, frame, output: path.join(out, `f${String(frame).padStart(4, '0')}.jpg`), imageFormat: 'jpeg', jpegQuality: 85, browserExecutable: exe, chromiumOptions: { gl: 'angle' }, scale: Number(process.env.SCALE ?? 0.5) });
  console.log('frame', frame, 't', t, ((Date.now() - t0) / 1000).toFixed(1) + 's');
}
fs.rmSync(serveUrl, { recursive: true, force: true });   // the bundle copies public/ (all clips): never leave it in /tmp
