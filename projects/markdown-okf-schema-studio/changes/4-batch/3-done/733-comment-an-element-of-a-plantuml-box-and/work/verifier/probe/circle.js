// The interface circle: what a hover and a click give at points across it.
'use strict';
const c = require('./common.js');
const d = require('./docs.js');

(async () => {
  const text = d.documentOf({ twocircles: d.outer.twocircles });
  const s = await c.open(text, 1);
  const { page, frame } = s;
  const list = await c.partsNow(frame, 0);
  const index = list.findIndex((p) => /lol/.test(p.name));
  const p = await c.part(frame, 0, index);
  for (const [dx, dy] of [[0, 0], [0, -4], [0, 4], [-4, 0], [4, 0], [0, -7], [0, 7], [-7, 0], [7, 0]]) {
    const q = { x: p.x + dx, y: p.y + dy };
    await c.at(page, frame, { x: q.x + 1, y: q.y });
    await c.at(page, frame, q);
    await frame.waitForTimeout(250);
    const n = await c.count(frame, c.HOVER);
    const hoverKind = n ? await frame.getAttribute(c.HOVER, 'data-okf-comment-pick-outline') : '-';
    await c.clickAt(page, frame, q);
    const b = await c.count(frame, c.COMMENT);
    const picked = await c.count(frame, c.PICKED) ? await frame.getAttribute(c.PICKED, 'data-okf-comment-pick-outline') : '-';
    console.log(`offset ${dx},${dy}: hover ${hoverKind}; click picked ${picked}, button ${b}`);
    await c.closeAll(frame);
    await page.mouse.move(2, 2);
    await c.settle(frame);
  }
  await s.browser.close();
  process.exit(0);
})().catch((e) => { console.error(String(e.stack || e).slice(0, 2000)); process.exit(1); });
