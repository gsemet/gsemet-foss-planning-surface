// C7 forms in dark theme, an object diagram, a dead preprocessor branch, then lost and doubled threads (badges). argv[2] root.
'use strict';
const c = require('./common.js');
const d = require('./docs.js');
const uml = (...body) => d.lines('```plantuml', '@startuml', ...body, '@enduml', '```');
const set = {
  newpage: uml('Ann -> Bo : one', 'newpage', 'Bo -> Cy : two'),
  twoblocks: d.lines('```plantuml', '@startuml', 'class First', '@enduml', '@startuml', 'class Second', '@enduml', '```'),
  themed: uml('!theme plain', 'scale 1.5', 'title Themed', 'skinparam shadowing false', "' a comment", "/' block", "   comment '/", 'component Api', 'component Db', 'Api --> Db : reads'),
  object: uml('object Thing', 'class Other', 'Thing --> Other'),
  deadbranch: uml('!ifdef DEBUG', 'class Foo', '!endif', 'class Bar', 'class Foo', 'Foo --> Bar'),
};
const run = async (name, text, count, theme, then) => {
  const s = await c.open(text, count, theme);
  try { await then(s); } finally { await s.browser.close(); }
};
(async () => {
  const names = Object.keys(set);
  await run('c7', d.documentOf(set), names.length, 'dark', async ({ page, frame }) => {
    for (const [rank, name] of names.entries()) {
      const list = await c.partsNow(frame, rank);
      console.log(`=== ${name} (dark): ${list.length} drawn parts`);
      for (let index = 0; index < list.length; index += 1) {
        const p = await c.part(frame, rank, index);
        await c.clickAt(page, frame, p);
        const button = await c.count(frame, c.COMMENT);
        let quote = '';
        if (button === 1) {
          await frame.click(c.COMMENT);
          await frame.waitForSelector(c.BOX, { timeout: 15000 });
          quote = (await frame.innerText(c.BOX)).split('\n').map((l) => l.trim()).filter(Boolean).slice(0, 2).join(' | ');
        }
        console.log(`${p.cls} [${p.name}] L${p.line} -> button ${button}${quote ? `; box: ${quote}` : ''}`);
        await c.closeAll(frame);
        await page.mouse.move(2, 2);
      }
    }
  });
  const thread = (id, attrs, quote) => [`<!-- COMMENT:${id}:thread`, `<target kind="diagram" diagram="1" ${attrs}>`, quote, '</target>',
    `<comment id="c_${id.slice(2)}" name="Anonymous" date="2026-12-29T10:00:00.000Z">`, `Note ${id}`, '</comment>', '-->'].join('\n');
  const ids = ['t_00000001', 't_00000002', 't_00000003'];
  const doc = d.lines('# Lost', '', ...ids.map((i) => `<!-- COMMENT:${i}:start -->`), uml('class Alpha', 'class Beta', 'Alpha --> Beta'),
    ...ids.slice().reverse().map((i) => `<!-- COMMENT:${i}:end -->`), '',
    thread(ids[0], 'element="box" id="Alpha" start="2:7" end="2:11"', 'Alpha'), '',
    thread(ids[1], 'element="box" id="Alpha" start="2:7" end="2:11"', 'Alpha'), '',
    thread(ids[2], 'element="box" id="Gone" start="3:7" end="3:10"', 'Gone'), '');
  await run('lost', doc, 1, 'light', async ({ page, frame }) => {
    const badges = await frame.locator(c.BADGE).all();
    console.log('=== lost and doubled: badges', badges.length, 'highlights', await c.count(frame, c.HIGHLIGHT),
      'threads highlighted', await frame.locator(c.HIGHLIGHT).evaluateAll((all) => all.map((e) => e.getAttribute('data-okf-comment-thread'))));
    for (const badge of badges) {
      console.log('badge:', (await badge.getAttribute('aria-label')) || (await badge.innerText()));
      await badge.click();
      await c.settle(frame);
      if (await c.count(frame, c.POPOVER)) console.log('popover:', (await frame.innerText(c.POPOVER)).replace(/\s+/g, ' ').slice(0, 200));
      await c.closeAll(frame);
    }
    console.log('document changes written:', await page.evaluate(() => window.__app.changes.length));
  });
  process.exit(0);
})().catch((e) => { console.error(String(e.stack || e).slice(0, 2000)); process.exit(1); });
