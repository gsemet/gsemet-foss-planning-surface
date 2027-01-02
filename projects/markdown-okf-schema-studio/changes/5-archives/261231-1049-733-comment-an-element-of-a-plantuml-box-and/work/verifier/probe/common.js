// Verifier probe (CR-733): the real session and page of the web host with the built-in engine, at the root given as argv[2].
'use strict';
const path = require('node:path');
const root = path.resolve(process.argv[2]);
const req = (p) => require(path.join(root, p));
const { chromium } = req('node_modules/playwright-core');
const host = req('out/test/host-web/hostPage.js');

const HOVER = '[data-okf-comment-pick-outline][data-okf-comment-pick-state="hover"]';
const PICKED = '[data-okf-comment-pick-outline][data-okf-comment-pick-state="picked"]';
const COMMENT = 'button[data-okf-comment-create="element"]';
const BOX = '[data-okf-comment-compose]';
const POPOVER = '[data-okf-comment-popover]';
const BADGE = 'button[data-okf-comment-badge-after]';
const HIGHLIGHT = '[data-okf-comment-element]';

const settle = (frame) => frame.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(() => setTimeout(r, 60)))));

async function open(text, diagrams, theme = 'light', files = {}) {
  const browser = await chromium.launch();
  const { context, page } = await host.openHostPage(browser);
  const frame = await host.startStudio(page, { text, mode: 'readwrite', theme, files: { 'doc.md': text, ...files } });
  if (theme === 'dark') {
    // The preview keeps its own palette mode: cycle the toolbar button to the dark one.
    for (let i = 0; i < 4 && await frame.evaluate(() => document.documentElement.getAttribute('data-sphinx-preview-theme-mode')) !== 'dark'; i += 1) {
      await frame.evaluate(() => document.querySelector('[data-sphinx-preview-theme-toggle]').click());
      await frame.waitForTimeout(600);
    }
    console.log('preview theme mode:', await frame.evaluate(() => document.documentElement.getAttribute('data-sphinx-preview-theme-mode')));
  }
  await frame.waitForFunction((n) => Array.from(document.querySelectorAll('.myst-diagram img'))
    .filter((i) => i.complete && i.naturalWidth > 0).length === n, diagrams, { timeout: 60000 }).catch(async (e) => {
    console.log('drawings:', await frame.evaluate(() => Array.from(document.querySelectorAll('.myst-diagram'), (d) => d.getAttribute('data-render-state'))));
    throw e;
  });
  let last = '', same = 0;
  for (let i = 0; i < 100 && same < 4; i += 1) {
    await frame.waitForTimeout(100);
    const now = await frame.evaluate(() => JSON.stringify(Array.from(document.querySelectorAll('.myst-diagram img'), (e) => e.getBoundingClientRect())));
    same = now === last ? same + 1 : 0;
    last = now;
  }
  return { browser, context, page, frame };
}

/** The drawn parts of diagram `rank`, each with a point of the window that is on it. */
const partsNow = (frame, rank) => frame.evaluate((at) => {
  const image = document.querySelectorAll('.myst-diagram img')[at];
  const source = decodeURIComponent(image.src.slice(image.src.indexOf(',') + 1));
  const parsed = new DOMParser().parseFromString(source, 'image/svg+xml').documentElement;
  const svg = document.importNode(parsed, true);
  for (const s of Array.from(svg.querySelectorAll('style, script'))) s.remove();
  for (const s of [svg, ...Array.from(svg.querySelectorAll('[style]'))]) s.removeAttribute('style');
  svg.style.setProperty('white-space', 'pre');
  const box = image.getBoundingClientRect();
  const holder = document.body.appendChild(document.createElement('div'));
  holder.style.cssText = 'position:fixed';
  holder.style.left = `${box.left}px`;
  holder.style.top = `${box.top}px`;
  svg.setAttribute('width', String(box.width));
  svg.setAttribute('height', String(box.height));
  holder.attachShadow({ mode: 'open' }).appendChild(svg);
  const chosen = [...svg.querySelectorAll('g.entity, g.cluster, g.link, g.message, g.participant-head, g.participant-tail, g.start_entity, g.end_entity')];
  const rectOf = (one) => one.getBoundingClientRect();
  const nodes = chosen.filter((c) => !c.matches('g.link, g.message'));
  const out = [];
  for (const one of chosen) {
    const r = rectOf(one);
    if (r.width === 0 && r.height === 0) continue;
    const cls = one.getAttribute('class');
    let point, name;
    if (one.matches('g.link, g.message')) {
      const line = one.querySelector('path[fill="none"], line');
      if (!line) continue;
      const half = line.getPointAtLength(line.getTotalLength() / 2).matrixTransform(line.getScreenCTM());
      point = { x: half.x, y: half.y };
      name = `${one.getAttribute('data-entity-1')}>${one.getAttribute('data-entity-2')} ${[...one.querySelectorAll('text')].map((t) => t.textContent).join(' ')}`;
    } else {
      const holds = nodes.some((other) => { if (other === one) return false; const o = rectOf(other);
        return o.width > 0 && o.left > r.left && o.top > r.top && o.right < r.right && o.bottom < r.bottom; });
      point = cls === 'cluster' || holds ? { x: r.left + 4, y: r.top + 4 } : { x: r.left + r.width / 2, y: r.top + r.height / 2 };
      name = one.getAttribute('data-qualified-name') || [...one.querySelectorAll('text')].map((t) => t.textContent).join(' ');
    }
    out.push({ cls, name, line: one.getAttribute('data-source-line'), x: point.x, y: point.y });
  }
  // The frames of sequence `box`es carry no class: every bare rectangle that is big enough, at its corner.
  if (svg.querySelector('g.participant-head')) {
    for (const rect of svg.querySelectorAll('g > rect')) {
      if (rect.closest('g.participant-head, g.participant-tail, g.message, g.entity')) continue;
      const r = rectOf(rect);
      if (r.height < box.height * 0.6 || r.width < 40) continue;
      const next = rect.nextElementSibling;
      out.push({ cls: 'rect', name: next && next.localName === 'text' ? next.textContent : '(no title)', line: null, x: r.left + 4, y: r.top + 4 });
    }
  }
  holder.remove();
  return out;
}, rank);

/** The part of index `index` of diagram `rank`, brought into the window. */
async function part(frame, rank, index) {
  await frame.evaluate((at) => document.querySelectorAll('.myst-diagram img')[at].scrollIntoView({ block: 'center' }), rank);
  await settle(frame);
  let one = (await partsNow(frame, rank))[index];
  const outside = await frame.evaluate((y) => y < 90 || y > window.innerHeight - 60, one.y);
  if (outside) {
    await frame.evaluate((y) => window.scrollBy(0, y - window.innerHeight / 2), one.y);
    await settle(frame);
    one = (await partsNow(frame, rank))[index];
  }
  return one;
}

async function at(page, frame, p) {
  const f = await (await frame.frameElement()).boundingBox();
  await page.mouse.move(f.x + p.x, f.y + p.y);
  await settle(frame);
}

async function clickAt(page, frame, p) {
  await at(page, frame, p);
  await page.mouse.down();
  await page.mouse.up();
  await settle(frame);
}

const count = (frame, selector) => frame.locator(selector).count();

async function closeAll(frame) {
  for (let i = 0; i < 3 && await count(frame, `${BOX}, ${POPOVER}, ${PICKED}, ${COMMENT}`) > 0; i += 1) {
    await frame.press('body', 'Escape');
    await settle(frame);
  }
}

module.exports = { root, host, open, part, partsNow, at, clickAt, count, settle, closeAll, HOVER, PICKED, COMMENT, BOX, POPOVER, BADGE, HIGHLIGHT };
