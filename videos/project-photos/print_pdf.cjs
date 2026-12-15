const { chromium } = require('playwright');
(async () => { const [inp, out] = process.argv.slice(2); const b = await chromium.launch();
  const p = await (await b.newContext({ javaScriptEnabled: false })).newPage();
  await p.goto('file://' + inp, { waitUntil: 'networkidle' }); await p.waitForTimeout(500);
  await p.pdf({ path: out, format: 'A4', printBackground: true, margin: { top: 0, bottom: 0, left: 0, right: 0 } }); await b.close(); })();
