// node cast/shot.js <in.html> <out.png> [width] [scale]
const { chromium } = require('playwright');
(async () => {
  const [,, file, out, w, scale] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +w || 1400, height: 800 }, deviceScaleFactor: +scale || 1 });
  await p.goto('file://' + require('path').resolve(file));
  await p.waitForTimeout(250);
  await p.screenshot({ path: out, fullPage: true });
  await b.close();
})();
