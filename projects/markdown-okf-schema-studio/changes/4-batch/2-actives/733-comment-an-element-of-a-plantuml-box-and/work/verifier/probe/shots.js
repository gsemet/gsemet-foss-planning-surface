// Before/after pictures. argv[2] root, argv[3] "after" or "before" (run "after" first: it writes the commented document).
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const c = require('./common.js');
const d = require('./docs.js');
const phase = process.argv[3];
const out = path.join(__dirname, '..', 'evidence');
const saved = path.join(__dirname, 'saved-shots.md');
const uml = (...body) => d.lines('```plantuml', '@startuml', ...body, '@enduml', '```');
const set = {
  order: uml('actor Visitor', 'participant Shop', 'database Orders', 'Visitor -> Shop : place order', 'Shop -> Orders : store', 'Orders --> Shop : order number'),
  parts: uml('component "Web app" as web', 'cloud "Hosting" {', '  [Queue]', '  [Worker]', '}', 'web ..> Queue : publishes', 'Queue -> Worker : pulls'),
};
const clip = async (page, frame, rank, name) => {
  const f = await (await frame.frameElement()).boundingBox();
  const b = await frame.evaluate((at) => { const r = document.querySelectorAll('.myst-diagram')[at].getBoundingClientRect(); return { x: r.x, y: r.y, width: r.width, height: r.height }; }, rank);
  const view = page.viewportSize();
  const x = Math.max(0, f.x + b.x - 10), y = Math.max(0, f.y + b.y - 30);
  await page.screenshot({ path: path.join(out, name), clip: { x, y, width: Math.min(view.width - x, 760), height: Math.min(view.height - y, b.height + 110) } });
};
const find = async (frame, rank, test) => {
  const list = await c.partsNow(frame, rank);
  const index = list.findIndex(test);
  if (index < 0) throw new Error(`no part in ${rank}: ${list.map((p) => p.name)}`);
  return c.part(frame, rank, index);
};
const message = (p) => p.cls === 'message' && /place order/.test(p.name);
const queue = (p) => p.cls === 'entity' && /Queue$/.test(p.name);
const pick = async (theme, rank, test, label) => {
  const s = await c.open(d.documentOf(set).replace('# Review', '# Diagrams'), 2, theme);
  const { page, frame } = s;
  const p = await find(frame, rank, test);
  await c.clickAt(page, frame, p);
  console.log(phase, label, theme, 'outline', await c.count(frame, c.PICKED), 'button', await c.count(frame, c.COMMENT));
  await clip(page, frame, rank, `${phase}-${label}-${theme}.png`);
  await s.browser.close();
};
const comment = async () => {
  const s = await c.open(d.documentOf(set).replace('# Review', '# Diagrams'), 2, 'light');
  const { page, frame } = s;
  let n = 0;
  for (const [rank, test] of [[0, message], [1, queue]]) {
    await c.clickAt(page, frame, await find(frame, rank, test));
    await frame.click(c.COMMENT);
    await frame.fill(`${c.BOX} textarea`, rank ? 'Which broker?' : 'Is this idempotent?');
    await frame.press(`${c.BOX} textarea`, 'Control+Enter');
    n += 1;
    await page.waitForFunction((k) => window.__app.changes.length >= k, n);
    await frame.waitForSelector(c.BOX, { state: 'detached' });
    await frame.waitForSelector(c.HIGHLIGHT);
    await c.closeAll(frame);
  }
  fs.writeFileSync(saved, await page.evaluate(() => window.__app.changes[window.__app.changes.length - 1]));
  await s.browser.close();
};
const commented = async () => {
  for (const theme of ['light', 'dark']) {
    for (const rank of [0, 1]) {
      const s = await c.open(fs.readFileSync(saved, 'utf8'), 2, theme);
      const { page, frame } = s;
      await frame.evaluate((at) => document.querySelectorAll('.myst-diagram')[at].scrollIntoView({ block: 'center' }), rank);
      await page.waitForTimeout(600);
      console.log(phase, 'commented', rank, theme, 'highlights', await c.count(frame, c.HIGHLIGHT), 'badges', await c.count(frame, c.BADGE));
      await clip(page, frame, rank, `${phase}-commented-${rank ? 'component' : 'sequence'}-${theme}.png`);
      await s.browser.close();
    }
  }
};
(async () => {
  if (phase === 'after') await comment();
  for (const theme of ['light', 'dark']) {
    await pick(theme, 0, message, 'pick-message');
    await pick(theme, 1, queue, 'pick-box');
  }
  await commented();
  process.exit(0);
})().catch((e) => { console.error(String(e.stack || e).slice(0, 2000)); process.exit(1); });
