// Saves a comment on every drawn part that offers one; checks the stored target, the highlight and the diagram bytes.
// argv[2] root, argv[3] the set of docs.js.
'use strict';
const c = require('./common.js');
const d = require('./docs.js');

/** The source of a diagram block as the panel shows it: the fence body, without directive options. */
function sourceOf(block) {
  const all = block.split('\n');
  let body = all.slice(1, -1);
  if (all[0].includes('{')) {
    let i = 0;
    while (i < body.length && /^:\w[\w-]*:/.test(body[i])) i += 1;
    body = body.slice(i);
    while (body.length && body[0].trim() === '') body = body.slice(1);
  }
  return body;
}

(async () => {
  const key = process.argv[3] || 'six';
  const set = d[key];
  const names = Object.keys(set);
  const text = d.documentOf(set);
  const s = await c.open(text, names.length, 'light', d[`${key}Files`] || {});
  const { page, frame } = s;
  let changes = 0;
  let current = text;
  const known = new Set();
  let saved = 0, wrong = 0;
  for (const [rank, name] of names.entries()) {
    const list = await c.partsNow(frame, rank);
    console.log(`=== ${name}`);
    for (let index = 0; index < list.length; index += 1) {
      const p = await c.part(frame, rank, index);
      await c.clickAt(page, frame, p);
      if (await c.count(frame, c.COMMENT) !== 1) {
        const popover = await c.count(frame, c.POPOVER) ? (await frame.innerText(c.POPOVER)).replace(/\s+/g, ' ').slice(0, 60) : '';
        console.log(`${p.cls} [${p.name}] -> nothing new${popover ? `; opens thread: ${popover}` : ''}`);
        await c.closeAll(frame);
        continue;
      }
      if (/message|link/.test(p.cls)) await frame.press('body', 'Control+Alt+m');
      else await frame.click(c.COMMENT);
      await frame.waitForSelector(c.BOX, { timeout: 15000 });
      await frame.fill(`${c.BOX} textarea`, `Note ${changes + 1}`);
      await frame.press(`${c.BOX} textarea`, 'Control+Enter');
      changes += 1;
      await page.waitForFunction((n) => window.__app.changes.length >= n, changes, { timeout: 15000 });
      current = await page.evaluate(() => window.__app.changes[window.__app.changes.length - 1]);
      await frame.waitForSelector(c.BOX, { state: 'detached', timeout: 15000 });
      const targets = [...current.matchAll(/<target kind="diagram"([^>]*)>\n([\s\S]*?)\n<\/target>/g)];
      const added = targets.filter((t) => !known.has(t[0]));
      added.forEach((t) => known.add(t[0]));
      const id = [...current.matchAll(/<!-- COMMENT:(t_\w+):start -->/g)].map((m) => m[1]).find((x) => !known.has(x));
      known.add(id);
      await frame.waitForSelector(`${c.HIGHLIGHT}[data-okf-comment-thread="${id}"]`, { timeout: 15000 });
      const highlights = await c.count(frame, `${c.HIGHLIGHT}[data-okf-comment-thread="${id}"]`);
      saved += 1;
      for (const t of added) {
        const attr = Object.fromEntries([...t[1].matchAll(/([\w-]+)="([^"]*)"/g)].map((m) => [m[1], m[2]]));
        const src = sourceOf(set[name]);
        const [l1, c1] = attr.start.split(':').map(Number);
        const [l2, c2] = attr.end.split(':').map(Number);
        const slice = l1 === l2 ? src[l1 - 1].slice(c1 - 1, c2) : [src[l1 - 1].slice(c1 - 1), ...src.slice(l1, l2 - 1), src[l2 - 1].slice(0, c2)].join('\n');
        const okSlice = slice === t[2].replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
        const okRank = Number(attr.diagram) === rank + 1;
        if (!okSlice || !okRank) wrong += 1;
        console.log(`${p.cls} [${p.name}] -> diagram=${attr.diagram} ${attr.element} ${attr.id !== undefined ? `id="${attr.id}"` : `from="${attr.from}" to="${attr.to}"`} ${attr.start}-${attr.end} <${t[2]}> highlight x${highlights}${okSlice ? '' : ` SLICE MISMATCH <${slice}>`}${okRank ? '' : ' RANK MISMATCH'}`);
      }
      await c.closeAll(frame);
      await page.mouse.move(2, 2);
    }
  }
  const untouched = Object.values(set).every((block) => current.includes(block));
  const lost = await c.count(frame, c.BADGE);
  console.log(`SAVED ${saved}; wrong ${wrong}; every diagram block byte-identical: ${untouched}; badges: ${lost}; highlights: ${await c.count(frame, c.HIGHLIGHT)}`);
  require('node:fs').writeFileSync(require('node:path').join(__dirname, `saved-${key}.md`), current);
  await s.browser.close();
  process.exit(0);
})().catch((e) => { console.error(String(e.stack || e).slice(0, 2000)); process.exit(1); });
