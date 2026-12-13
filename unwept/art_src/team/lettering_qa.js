// node team/lettering_qa.js <book_dir> <out.json> [chapters e.g. 2,3,4]
// Loads each chapter page at desktop (800) and phone (390) width, lets the page's layout script place the
// lettering, then records every panel that still has text over text / eyes / a face, or text off the panel.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const [, , dir, out, list] = process.argv;
  const chs = list ? list.split(',').map(Number) : Array.from({ length: 41 }, (_, i) => i + 1);
  const b = await chromium.launch();
  const res = {};
  for (const w of [800, 390]) {
    const p = await b.newPage({ viewport: { width: w, height: 900 } });
    for (const ch of chs) {
      const f = path.resolve(dir, `ch${String(ch).padStart(2, '0')}.html`);
      if (!fs.existsSync(f)) continue;
      await p.goto('file://' + f, { timeout: 120000 });
      await p.evaluate(() => document.fonts.ready);
      await p.evaluate(() => window.unweptLayoutAll());
      const qa = await p.evaluate(() => window.unweptQA());
      for (const q of qa) {
        const k = `${ch}:${q.id.split('p').pop()}`;
        res[k] = res[k] || { ch, panel: +q.id.split('p').pop(), issues: {} };
        for (const i of q.issues) res[k].issues[i] = (res[k].issues[i] || []).concat(w);
      }
      process.stdout.write(`w${w} ch${ch}: ${qa.length} panels flagged\n`);
    }
    await p.close();
  }
  await b.close();
  fs.writeFileSync(out, JSON.stringify(Object.values(res), null, 1));
})();
