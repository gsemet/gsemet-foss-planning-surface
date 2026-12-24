// Verifier's own probe of CR-677: the same actions on the base (2ad92058) and on the head (a5db4e55),
// in headless Chromium, on pages built by test/page/chromiumPage.ts. Run from the worktree:
//   node --import ./scripts/register-myst-patches.mjs --test <this file>
// The base is out/verifier-base (base src, compiled), the head is out/ (compiled head).
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { test } = require("node:test");

const W = process.cwd();
const EVIDENCE = path.join(__dirname, "evidence");
const sides = {
  base: require(path.join(W, "out/verifier-base/out/test/page/chromiumPage.js")),
  head: require(path.join(W, "out/test/page/chromiumPage.js")),
};
const runtimes = {
  base: require(path.join(W, "out/verifier-base/out/test/page/runtimeHarness.js")),
  head: require(path.join(W, "out/test/page/runtimeHarness.js")),
};
const { chromium } = require(path.join(W, "node_modules/playwright-core"));

// ---- page instrumentation ------------------------------------------------------------------------
function instrument() {
  const pending = new Set();
  const raf = window.requestAnimationFrame.bind(window);
  window.requestAnimationFrame = (callback) => {
    const settling = /stabilizeLayout/u.test(new Error().stack || "");
    const id = raf((time) => { if (settling) pending.delete(id); callback(time); });
    if (settling) pending.add(id);
    return id;
  };
  window.__raw = raf;
  window.__pending = pending;
}

const rest = (page) => page.evaluate(() => new Promise((resolve, reject) => {
  const started = performance.now();
  let last = window.scrollY;
  let still = 0;
  const frame = () => {
    still = window.scrollY === last ? still + 1 : 0;
    last = window.scrollY;
    if (still >= 15) resolve(last);
    else if (performance.now() - started > 30000) reject(new Error("not at rest"));
    else requestAnimationFrame(frame);
  };
  requestAnimationFrame(frame);
}));
const y = (page) => page.evaluate(() => Math.round(window.scrollY));
const postedCount = (page) => page.evaluate(() => window.__posted.length);
async function reportsAfter(page, from, at) {
  const deadline = Date.now() + 2500;
  for (;;) {
    const all = await page.evaluate((start) => window.__posted.slice(start)
      .filter((m) => (m.type === "previewScroll" || m.type === "previewState") && m.scrollTop !== undefined)
      .map((m) => Math.round(m.scrollTop)), from);
    const found = all.some((top) => Math.abs(top - at) <= 1);
    if (found || Date.now() > deadline) return { found, all };
    await page.waitForTimeout(100);
  }
}
async function scrollTo(page, top) {
  const from = await postedCount(page);
  await page.evaluate((to) => window.scrollTo({ top: to, behavior: "instant" }), top);
  const at = await rest(page);
  await reportsAfter(page, from, at);
  await rest(page);
}

// The action, made in the page: a synthetic key on the focused element or on a selector, or a click.
const perform = (spec) => {
  const target = spec.selector ? document.querySelectorAll(spec.selector)[spec.nth || 0] : document.activeElement;
  if (spec.click) target.click();
  else {
    target.dispatchEvent(new KeyboardEvent("keydown",
      { key: spec.key, code: spec.key, shiftKey: Boolean(spec.shift), bubbles: true, cancelable: true }));
  }
};

/** The action with no other height change, or inside the frame that lays a height change out. */
async function act(page, spec, change, candidates) {
  const postedBefore = await postedCount(page);
  if (!change) {
    await page.evaluate(perform, spec);
    return { postedBefore, lost: 0, pending: null };
  }
  return page.evaluate(([made, hideable, start]) => new Promise((resolve) => {
    const content = document.querySelector("#sphinx-myst-preview-content");
    const all = Array.from(content.querySelectorAll(hideable))
      .filter((e) => !e.closest(".myst-tab-set, .okf-comment, pre"));
    const target = all.filter((e) => e.getBoundingClientRect().bottom < 0).pop();
    const before = document.documentElement.scrollHeight;
    const observer = new ResizeObserver(() => {
      observer.disconnect();
      const pending = window.__pending.size;
      const lost = before - document.documentElement.scrollHeight;
      window.__perform(made);
      resolve({ postedBefore: start, lost, pending });
    });
    observer.observe(content);
    window.__raw(() => { if (target) target.hidden = true; });
  }), [spec, candidates || "p", postedBefore]);
}

const focused = (page) => page.evaluate(() => {
  const element = document.activeElement;
  const box = element.getBoundingClientRect();
  return {
    what: `${element.tagName.toLowerCase()}${typeof element.className === "string" && element.className ? "." + element.className.split(/\s+/u)[0] : ""}`,
    top: Math.round(box.top), bottom: Math.round(box.bottom),
    inWindow: box.height > 0 && box.bottom > 0 && box.top < innerHeight,
    whole: box.height > 0 && box.top >= 0 && box.bottom <= innerHeight,
  };
});

// ---- documents -----------------------------------------------------------------------------------
const paras = (from, to) => Array.from({ length: to - from + 1 }, (_, i) => `Paragraph ${from + i} of the text.`).join("\n\n");
const FIND = `# Title\n\n${paras(1, 6)}\n\n\`\`\`text\nthe block that has the focus\n\`\`\`\n\n${paras(7, 46)}\n\nThe word quagga is far from the block.\n\n${paras(47, 76)}\n`;
const RADIOS = `# Title\n\n${paras(1, 6)}\n\n${Array.from({ length: 40 }, (_, i) => `- (${i === 0 ? "x" : " "}) Option number ${i + 1}`).join("\n")}\n\n${paras(7, 46)}\n`;
const TABS = `# Title\n\n${paras(1, 20)}\n\n\`\`\`\`{tab-set}\n\`\`\`{tab-item} First\n${paras(100, 130)}\n\`\`\`\n\`\`\`{tab-item} Second\nThe second panel.\n\n${paras(200, 230)}\n\`\`\`\n\`\`\`\`\n\n${paras(21, 60)}\n`;
const CODE = `# Title\n\n${paras(1, 20)}\n\n\`\`\`text\n${Array.from({ length: 60 }, (_, i) => `line ${i + 1} of the block`).join("\n")}\n\`\`\`\n\n${paras(21, 60)}\n`;
const THREAD = `# Title\n\n${paras(1, 20)}\n\nA passage with a thread.\n\n<!-- THREAD\nAda (2026-10-21 10:00):\n  Why?\n-->\n\n${paras(21, 60)}\n`;
const field = (name, value) => ({ name, value, valueKind: Array.isArray(value) ? "list" : "scalar", nullable: false,
  fieldType: "unknown", doc: null, enums: null, issues: [], known: true });
const PROPERTIES = { present: true, fields: [
  field("summary", Array.from({ length: 30 }, () => "A long summary that wraps.").join(" ")),
  field("tags", Array.from({ length: 40 }, (_, i) => `tag-${i + 1}`)),
], orderMode: "yaml", schemaFound: false, missingRequiredFields: [], info: [], summary: { errors: 0, warnings: 0, infos: 0 } };
const LIST = `# Title\n\n${paras(1, 40)}\n`;

// ---- harness -------------------------------------------------------------------------------------
const lines = [];
const log = (line) => { lines.push(line); console.log(line); };

async function open(browser, side, markdown, properties) {
  const helpers = sides[side];
  const pagePath = await helpers.buildPage(markdown, properties);
  const page = await helpers.openPage(browser, pagePath, async (tab) => {
    await tab.addInitScript(instrument);
    await tab.addInitScript(`window.__perform = ${perform.toString()};`);
  });
  await rest(page);
  return page;
}

async function measure(page, side, name, spec, change, extra = {}) {
  const before = await y(page);
  const made = await act(page, spec, change, extra.candidates);
  await rest(page);
  await page.waitForTimeout(150);
  const after = await y(page);
  const at = await focused(page);
  const report = await reportsAfter(page, made.postedBefore, after);
  const more = extra.more ? await extra.more(page) : "";
  log(`| ${name} | ${change ? `height change (lost ${made.lost} px, ${made.pending} settling pending)` : "no other change"} | ${side} | ${before} -> ${after} | ${at.what} ${at.top}..${at.bottom} ${at.whole ? "in window" : at.inWindow ? "partly" : "OUT"} | ${report.found ? "reported" : `not reported [${report.all.join(",")}]`} |${more}`);
}

// ---- scenarios -----------------------------------------------------------------------------------
async function focusBlock(page) {
  await page.click("pre", { position: { x: 20, y: 10 } });
  await rest(page);
  await page.evaluate(() => { window.__block = document.activeElement; });
}
async function findFromBlock(page) {
  await focusBlock(page);
  await page.keyboard.press("ControlOrMeta+f");
  await page.keyboard.insertText("quagga");
  const at = await rest(page);
  await reportsAfter(page, 0, at);
  await rest(page);
}
const findState = (page) => page.evaluate(() => {
  const match = Array.from(document.querySelectorAll("p")).find((p) => p.textContent.includes("quagga")).getBoundingClientRect();
  return ` bar ${document.querySelector("[data-sphinx-preview-find]").hidden ? "closed" : "OPEN"}; block has focus: ${document.activeElement === window.__block}; match ${Math.round(match.top)}..${Math.round(match.bottom)} ${match.top >= 0 && match.bottom <= innerHeight ? "in window" : "OUT"} |`;
});

const scenarios = {
  async find(browser, side) {
    for (const change of [false, true]) {
      for (const how of ["Escape", "Close button"]) {
        const page = await open(browser, side, FIND);
        await findFromBlock(page);
        const spec = how === "Escape" ? { selector: "[data-find-input]", key: "Escape" } : { selector: "[data-find-close]", click: true };
        if (!change) {
          const before = await y(page);
          const from = await postedCount(page);
          if (how === "Escape") await page.keyboard.press("Escape");
          else await page.click("[data-find-close]");
          await rest(page);
          const after = await y(page);
          const at = await focused(page);
          const extra = await findState(page);
          log(`| find bar, real ${how} | no other change | ${side} | ${before} -> ${after} | ${at.what} ${at.top}..${at.bottom} ${at.inWindow ? "" : "OUT"} | posted after: ${await postedCount(page) - from} |${extra}`);
          if (how === "Escape") await page.screenshot({ path: path.join(EVIDENCE, `find-escape-${side}.png`) });
        } else {
          await measure(page, side, `find bar, ${how}`, spec, true, { more: findState });
        }
        await page.close();
      }
    }
    // The reader scrolls somewhere else after the search, then closes.
    const page = await open(browser, side, FIND);
    await findFromBlock(page);
    await scrollTo(page, 800);
    const before = await y(page);
    await page.keyboard.press("Escape");
    await rest(page);
    log(`| find bar, reader scrolled to 800 then Escape | no other change | ${side} | ${before} -> ${await y(page)} | ${(await focused(page)).what} | |${await findState(page)}`);
    await page.close();
  },

  async dialog(browser, side) {
    const send = (page, id) => page.evaluate((confirmId) => {
      const ready = window.__posted.find((m) => m.type === "previewReady");
      window.dispatchEvent(new MessageEvent("message", { data: { documentId: ready.documentId, revision: ready.revision,
        requestId: ready.requestId, type: "previewConfirm", confirmId, message: "Delete it?", confirmLabel: "Delete" } }));
    }, id);
    for (const how of ["Cancel", "Escape", "answer Delete", "replaced by another, then Cancel"]) {
      const page = await open(browser, side, FIND);
      await focusBlock(page);
      await scrollTo(page, 1500);
      await send(page, "c1");
      await page.waitForSelector("[data-studio-dialog]");
      await rest(page);
      const before = await y(page);
      const elementBefore = await page.evaluate(() => Math.round(window.__block.getBoundingClientRect().bottom));
      if (how === "Escape") await page.keyboard.press("Escape");
      else if (how === "Cancel") await page.click("[data-studio-dialog-buttons] button >> nth=0");
      else if (how === "answer Delete") await page.click("[data-studio-dialog-buttons] button >> text=Delete");
      else {
        await send(page, "c2");
        await rest(page);
        await page.click("[data-studio-dialog-buttons] button >> nth=0");
      }
      await rest(page);
      const after = await y(page);
      const state = await page.evaluate(() => ({ dialogs: document.querySelectorAll("[data-studio-dialog]").length, back: document.activeElement === window.__block }));
      log(`| previewConfirm, ${how} | focused block bottom ${elementBefore} (out of window) | ${side} | ${before} -> ${after} | focus back: ${state.back} | dialogs left ${state.dialogs} |`);
      if (how === "Cancel") await page.screenshot({ path: path.join(EVIDENCE, `dialog-cancel-${side}.png`) });
      await page.close();
    }
  },

  async radio(browser, side) {
    for (const change of [false, true]) {
      for (const [key, start] of [["ArrowDown", 0], ["End", 0]]) {
        const page = await open(browser, side, RADIOS);
        const at = await page.evaluate((index) => {
          const options = Array.from(document.querySelectorAll(".myst-radio"));
          options[index].focus({ preventScroll: true });
          return window.scrollY + options[10].getBoundingClientRect().top;
        }, start);
        await scrollTo(page, at);
        await measure(page, side, `radio group (40, taller than window), ${key}`, { key }, change);
        if (change && key === "ArrowDown") await page.screenshot({ path: path.join(EVIDENCE, `radio-arrow-height-change-${side}.png`) });
        await page.close();
      }
    }
    // C4: the next option is already in view.
    for (const change of [false, true]) {
      const page = await open(browser, side, RADIOS);
      const at = await page.evaluate(() => {
        const options = Array.from(document.querySelectorAll(".myst-radio"));
        options[10].setAttribute("tabindex", "0");
        options[10].focus({ preventScroll: true });
        return window.scrollY + options[8].getBoundingClientRect().top - 100;
      });
      await scrollTo(page, at);
      const onScreen = () => page.evaluate(() => Math.round(document.querySelectorAll(".myst-radio")[20].getBoundingClientRect().top));
      const first = await onScreen();
      await measure(page, side, "radio, next option already in view, ArrowDown", { key: "ArrowDown" }, change,
        { more: async () => ` option 21 on screen ${first} -> ${await onScreen()} |` });
      await page.close();
    }
  },

  async list(browser, side) {
    for (const change of [false, true]) {
      for (const how of ["Enter in item 5", "Add item button"]) {
        const page = await open(browser, side, LIST, PROPERTIES);
        await page.keyboard.press("e");
        await rest(page);
        await page.click('tr[data-okf-field="tags"] [data-okf-edit-cell="value"]', { position: { x: 8, y: 8 } });
        await rest(page);
        if (how.startsWith("Enter")) await page.focus(".okf-list-editor-item:nth-of-type(5) [data-okf-list-item-input]");
        else await page.evaluate(() => document.querySelector(".okf-list-editor-add").focus({ preventScroll: true }));
        await rest(page);
        await scrollTo(page, how.startsWith("Enter") ? 1500 : 2300);
        const spec = how.startsWith("Enter") ? { key: "Enter" } : { selector: ".okf-list-editor-add", click: true };
        await measure(page, side, `list field (40 items, taller than window), ${how}`, spec, change, {
          candidates: 'tr[data-okf-field="summary"]',
          more: async (tab) => ` items ${await tab.locator(".okf-list-editor-item").count()} |`,
        });
        if (change && how.startsWith("Enter")) await page.screenshot({ path: path.join(EVIDENCE, `list-enter-height-change-${side}.png`) });
        await page.close();
      }
    }
  },

  async tabs(browser, side) {
    for (const change of [false, true]) {
      const page = await open(browser, side, TABS);
      const at = await page.evaluate(() => {
        const tab = document.querySelector(".myst-tab-set button.myst-tab, .myst-tab-set [role=tab]");
        tab.focus({ preventScroll: true });
        return window.scrollY + tab.getBoundingClientRect().top + 300;
      });
      await scrollTo(page, at);
      await measure(page, side, "tab set, ArrowRight with the tab bar above the window", { key: "ArrowRight" }, change);
      await page.close();
    }
  },

  async codecopy(browser, side) {
    for (const change of [false, true]) {
      const page = await open(browser, side, CODE);
      const top = await page.evaluate(() => window.scrollY + document.querySelector("pre").getBoundingClientRect().top);
      await scrollTo(page, top - 100);
      await page.evaluate(() => document.querySelector("pre code, pre").closest("pre").querySelector("code")?.focus({ preventScroll: true }) ?? document.querySelector("pre").focus({ preventScroll: true }));
      await page.evaluate(() => { window.__block = document.activeElement; });
      await rest(page);
      await page.keyboard.press("Tab");
      await rest(page);
      await scrollTo(page, top + 700);
      const onButton = await page.evaluate(() => document.activeElement.hasAttribute("data-sphinx-preview-code-copy"));
      await measure(page, side, `Shift+Tab from the Copy button (focus was on button: ${onButton})`, { key: "Tab", shift: true }, change, {
        more: async (tab) => ` block has focus: ${await tab.evaluate(() => document.activeElement === window.__block)} |`,
      });
      await page.close();
    }
  },

  async reply(browser, side) {
    for (const change of [false, true]) {
      const page = await open(browser, side, THREAD);
      await page.click(".okf-chip");
      await page.waitForSelector("[data-okf-thread-reply]");
      await rest(page);
      const at = await page.evaluate(() => window.scrollY + document.querySelector("[data-okf-thread-reply]").getBoundingClientRect().top - 2);
      await scrollTo(page, at);
      await measure(page, side, "Reply pressed with an empty field", { selector: "[data-okf-thread-reply]", click: true }, change);
      await page.close();
    }
  },
};


scenarios.inview = async (browser, side) => {
  for (const change of [false, true]) {
    const list = await open(browser, side, LIST, PROPERTIES);
    await list.keyboard.press("e");
    await rest(list);
    await list.click('tr[data-okf-field="tags"] [data-okf-edit-cell="value"]', { position: { x: 8, y: 8 } });
    await rest(list);
    await list.focus(".okf-list-editor-item:nth-of-type(20) [data-okf-list-item-input]");
    await rest(list);
    const at = await list.evaluate(() => window.scrollY + document.activeElement.getBoundingClientRect().top - 200);
    await scrollTo(list, at);
    const cell = () => list.evaluate(() => Math.round(document.activeElement.closest("ul, ol, div").querySelector("input").getBoundingClientRect().top));
    const first = await cell();
    await measure(list, side, "list, new item already in view, Enter in item 20", { key: "Enter" }, change,
      { candidates: 'tr[data-okf-field="summary"]', more: async () => ` first item on screen ${first} -> ${await cell()} |` });
    await list.close();

    const tabs = await open(browser, side, TABS);
    const top = await tabs.evaluate(() => {
      const tab = document.querySelector(".myst-tab-set button.myst-tab");
      tab.focus({ preventScroll: true });
      return window.scrollY + tab.getBoundingClientRect().top - 200;
    });
    await scrollTo(tabs, top);
    await measure(tabs, side, "tab set, tab bar in view, ArrowRight", { key: "ArrowRight" }, change);
    await tabs.close();

    const short = await open(browser, side, `# Title\n\n${paras(1, 20)}\n\n\`\`\`\`{tab-set}\n\`\`\`{tab-item} First\nThe first panel.\n\`\`\`\n\`\`\`{tab-item} Second\nThe second panel.\n\nWith a second paragraph.\n\`\`\`\n\`\`\`\`\n\n${paras(21, 60)}\n`);
    const below = await short.evaluate(() => {
      const tab = document.querySelector(".myst-tab-set button.myst-tab");
      tab.focus({ preventScroll: true });
      return window.scrollY + tab.getBoundingClientRect().top + 500;
    });
    await scrollTo(short, below);
    await measure(short, side, "tab set with short panels, tab bar far above, ArrowRight", { key: "ArrowRight" }, change);
    await short.close();
  }
};

for (const [name, run] of Object.entries(scenarios)) {
  test(name, { timeout: 600000 }, async () => {
    const browser = await chromium.launch({ args: ["--disable-smooth-scrolling"] });
    try {
      log(`## ${name} (Chromium ${browser.version()})`);
      for (const side of ["base", "head"]) {
        try { await run(browser, side); } catch (error) { log(`| ${name} | ERROR | ${side} | ${String(error.message).split("\n")[0]} |`); throw error; }
      }
    } finally {
      await browser.close();
    }
  });
}

test("the two bundles differ as the sources do", () => {
  const assert = require("node:assert/strict");
  assert.ok(runtimes.head.pageRuntimeScript().includes("focusKeepingScroll"), "head bundle");
  assert.ok(!runtimes.base.pageRuntimeScript().includes("focusKeepingScroll"), "base bundle");
});

process.on("exit", () => fs.writeFileSync(path.join(__dirname, `probe-${process.env.PROBE_TAG || "all"}.md`), lines.join("\n") + "\n"));
