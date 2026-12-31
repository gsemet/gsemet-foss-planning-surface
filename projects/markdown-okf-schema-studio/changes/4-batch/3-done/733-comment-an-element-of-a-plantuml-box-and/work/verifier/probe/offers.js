// What each drawn part offers: argv[2] root, argv[3] "six" or "extra", argv[4] "offers" or "count".
'use strict';
const c = require('./common.js');
const d = require('./docs.js');

(async () => {
  const set = d[process.argv[3] || 'six'];
  const names = Object.keys(set);
  const text = d.documentOf(set);
  const s = await c.open(text, names.length, 'light', d[(process.argv[3] || 'six') + 'Files'] || {});
  const { page, frame } = s;
  const totals = {};
  for (const [rank, name] of names.entries()) {
    const list = await c.partsNow(frame, rank);
    console.log(`=== ${name}: ${list.length} drawn parts`);
    totals[name] = { parts: list.length, outlined: 0, button: 0 };
    for (let index = 0; index < list.length; index += 1) {
      const p = await c.part(frame, rank, index);
      await c.at(page, frame, p);
      const n = await c.count(frame, c.HOVER);
      const kind = n ? await frame.getAttribute(c.HOVER, 'data-okf-comment-pick-outline') : '-';
      await c.clickAt(page, frame, p);
      const button = await c.count(frame, c.COMMENT);
      let quote = '';
      if (button === 1) {
        await frame.click(c.COMMENT);
        await frame.waitForSelector(c.BOX, { timeout: 15000 });
        quote = (await frame.innerText(c.BOX)).split('\n').map((l) => l.trim()).filter(Boolean).slice(0, 2).join(' | ');
      }
      if (n) totals[name].outlined += 1;
      if (button) totals[name].button += 1;
      console.log(`${p.cls} [${p.name}] L${p.line} -> ${n ? `${kind} x${n}` : 'no outline'}; button ${button}${quote ? `; box: ${quote}` : ''}`);
      await c.closeAll(frame);
      await page.mouse.move(2, 2);
    }
  }
  console.log('TOTALS', JSON.stringify(totals));
  await s.browser.close();
  process.exit(0);
})().catch((e) => { console.error(String(e.stack || e).slice(0, 2000)); process.exit(1); });
