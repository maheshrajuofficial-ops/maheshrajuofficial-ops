const { chromium } = require('playwright');
(async () => {
  const [,, file, outdir] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 800, height: 1200 }, deviceScaleFactor: 1 });
  await p.goto('file://' + require('path').resolve(file));
  await p.evaluate(() => document.fonts.ready);
  await p.addStyleTag({ content: '.topbar{display:none}.pno{display:none}' });
  await p.waitForTimeout(800);
  const shot = async (name, box) => p.screenshot({ path: `${outdir}/${name}.jpg`, type: 'jpeg', quality: 86, clip: box, fullPage: true });
  const rect = async sel => p.$eval(sel, e => { const r = e.getBoundingClientRect(); return { x: r.left + scrollX, y: r.top + scrollY, width: r.width, height: r.height }; });
  await shot('00_cover', await rect('#cover'));
  const sheets = await p.$$eval('.sheet', els => els.map(e => e.id));
  for (let i = 0; i < sheets.length; i++) await shot(`01_character_${String(i + 1).padStart(2, '0')}`, await rect('#' + sheets[i]));
  // chapter strips cut at panel boundaries
  const blocks = await p.$$eval('#ch1 > *', els => els.map(e => { const r = e.getBoundingClientRect(); return { y: r.top + scrollY, h: r.height, mb: parseFloat(getComputedStyle(e).marginBottom) || 0 }; }));
  let start = blocks[0].y, cur = start, n = 1;
  const MAX = 2000;
  for (let i = 0; i < blocks.length; i++) {
    const end = blocks[i].y + blocks[i].h + blocks[i].mb;
    if (end - start > MAX && cur > start) {
      await shot(`02_ch1_${String(n++).padStart(2, '0')}`, { x: 0, y: start, width: 800, height: cur - start });
      start = cur;
    }
    cur = end;
  }
  await shot(`02_ch1_${String(n++).padStart(2, '0')}`, { x: 0, y: start, width: 800, height: cur - start });
  console.log('sheets', sheets.length, 'strips', n - 1);
  await b.close();
})();
