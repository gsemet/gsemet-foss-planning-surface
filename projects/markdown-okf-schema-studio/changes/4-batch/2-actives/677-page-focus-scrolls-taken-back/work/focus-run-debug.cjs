// CR-677, section 1 of the change spec: which `focus()` call of the preview page moves the page.
//
// Usage (after `npm run compile` in the checkout to measure):
//   node focus-run.cjs <checkout> <output.md> [scenario name filter]
//
// Real headless Chromium (smooth scrolling off), the built preview page of test/page/chromiumPage.ts.
// `HTMLElement.prototype.focus` is wrapped before the page script runs: each call records its source
// line, `window.scrollY` just before and just after it, and whether the element was outside the window.
// First run of a scenario: the reader's real action (key, click, drag, host message).
// Second run, for a scenario whose focus call moved the page: the same action again, once with a
// height change already settled (control) and once inside the frame that lays the change out, with
// the settling pass pending. "taken back" = the page rests elsewhere than in the control.
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const childProcess = require("node:child_process");

const checkout = path.resolve(process.argv[2]);
const output = path.resolve(process.argv[3]);
const only = process.argv[4];
const load = (relative) => require(path.join(checkout, relative));
const { buildPage, openPage, drawn } = load("out/test/page/chromiumPage.js");
const { atRest, posted, reports, BROWSER_ARGS } = load("out/test/page/scrollProbe.js");
const { chromium } = load("node_modules/playwright-core");

// ---- the instrumentation of the page -------------------------------------------------------------

function instrument() {
  const calls = [];
  const others = [];
  const settling = new Set();
  const original = window.requestAnimationFrame.bind(window);
  window.requestAnimationFrame = (callback) => {
    const mine = /stabilizeLayout/u.test(new Error().stack || "");
    const id = original((time) => { if (mine) settling.delete(id); callback(time); });
    if (mine) settling.add(id);
    return id;
  };
  let depth = 0;
  const describe = (element) => `${element.tagName.toLowerCase()}${element.className && typeof element.className === "string"
    ? `.${element.className.trim().split(/\s+/u).join(".")}` : ""}`;
  const focus = HTMLElement.prototype.focus;
  HTMLElement.prototype.focus = function wrapped(options) {
    const at = (new Error().stack || "").split("\n")[2] || "";
    const found = /preview\.js:(\d+):\d+/u.exec(at);
    const rect = this.getBoundingClientRect();
    const where = rect.bottom <= 0 ? "above" : rect.top >= innerHeight ? "below"
      : rect.top < 0 || rect.bottom > innerHeight ? "partly" : "inside";
    const before = window.scrollY;
    depth += 1;
    focus.call(this, options);
    depth -= 1;
    calls.push({ bundleLine: found ? Number(found[1]) : 0, preventScroll: Boolean(options && options.preventScroll),
      element: describe(this), where, before, after: window.scrollY, focused: document.activeElement === this });
  };
  for (const [owner, name] of [[window, "scrollTo"], [window, "scrollBy"], [window, "scroll"], [Element.prototype, "scrollIntoView"]]) {
    const kept = owner[name];
    owner[name] = function seen(...args) {
      if (depth > 0) others.push(`${name} called during a focus() call`);
      return kept.apply(this, args);
    };
  }
  Object.assign(window, { __focusCalls: calls, __otherScrolls: others, __settling: () => settling.size });
}

// ---- source lines of the calls --------------------------------------------------------------------

const CALL = /\.focus(\?\.)?\(/u;
const sourceCalls = new Map();
function callsOfSource(file) {
  if (!sourceCalls.has(file)) {
    const lines = fs.readFileSync(path.join(checkout, file), "utf8").split(/\r?\n/u);
    sourceCalls.set(file, lines.flatMap((text, index) => (CALL.test(text) && !/^\s*(\/\/|\*)/u.test(text) ? [index + 1] : [])));
  }
  return sourceCalls.get(file);
}

/** `file:line` of the source call at line `bundleLine` of the page's preview.js. */
function sourceOf(pagePath, bundleLine) {
  const lines = fs.readFileSync(path.join(path.dirname(pagePath), "out", "bundle", "preview.js"), "utf8").split("\n");
  let ordinal = 0;
  for (let index = bundleLine - 1; index >= 0; index -= 1) {
    const module = /^\s*\/\/ (src\/\S+\.ts)\s*$/u.exec(lines[index]);
    if (module) {
      const file = module[1];
      const line = callsOfSource(file)[ordinal - 1];
      return `${file.replace("src/page/", "")}:${line === undefined ? "?" : line}`;
    }
    if (CALL.test(lines[index])) ordinal += 1;
  }
  return `preview.js:${bundleLine}`;
}

// ---- the documents --------------------------------------------------------------------------------

const paragraphs = (name, count) => Array.from({ length: count }, (_, index) =>
  `${name} paragraph ${index + 1} of the page, long enough to be a line of its own.`).join("\n\n");
const page = (...parts) => ["# Focus run", paragraphs("Lead", 6), ...parts, paragraphs("Tail", 30), ""].join("\n\n");

const radios = page(Array.from({ length: 30 }, (_, index) => `- (${index === 0 ? "x" : " "}) Option number ${index + 1}`).join("\n"));
const tabs = page([
  "````{tab-set}", "```{tab-item} First", "The first panel.", "```", "```{tab-item} Second", "The second panel.", "",
  "With a second paragraph.", "```", "```{tab-item} Third", "The third panel.", "```", "````",
].join("\n"));
const code = (lines) => page("```text\n" + Array.from({ length: lines }, (_, index) => `line ${index + 1} of the block`).join("\n") + "\n```");
const thread = page("A passage with a thread.", "<!-- THREAD\nAda (2026-10-21 10:00):\n  Why?\n-->");
const finding = ["# Focus run", paragraphs("Lead", 6), "```text\nthe block that has the focus\n```", paragraphs("Middle", 40),
  "The word zebra is far from the block.", paragraphs("Tail", 30), ""].join("\n\n");
const labelled = page("(a-label)=\n## A labelled heading", paragraphs("Between", 3));
const commented = page("A passage to select and comment on, in one paragraph.");
const postedThreads = page(
  "Some <!-- COMMENT:t_1a2b3c4d:start -->Commented passage<!-- COMMENT:t_1a2b3c4d:end -->",
  '<!-- COMMENT:t_1a2b3c4d:thread\n<comment id="c_5e6f7a8b" name="Ada" date="2026-12-03T13:00:00.000Z">\nText\n</comment>\n-->',
);
const toc = ["# Focus run", ...Array.from({ length: 8 }, (_, index) => `## Section ${index + 1}\n\n${paragraphs(`Section ${index + 1}`, 5)}`), ""].join("\n\n");

const field = (name, value, valueKind) => ({ name, value, valueKind, nullable: false, fieldType: "unknown", doc: null, enums: null, issues: [], known: true });
const properties = {
  present: true,
  fields: [
    field("summary", Array.from({ length: 30 }, () => "A long summary that wraps.").join(" "), "scalar"),
    field("tags", Array.from({ length: 40 }, (_, index) => `tag-${index + 1}`), "list"),
  ],
  orderMode: "yaml", schemaFound: false, missingRequiredFields: [], info: [], summary: { errors: 0, warnings: 0, infos: 0 },
};
const fields = paragraphs("Body", 40);

// ---- helpers of the scenarios ---------------------------------------------------------------------

/** The page at rest where it is, its frames and its throttled reports done. */
async function settle(tab) {
  await atRest(tab);
  await tab.waitForTimeout(150);
  await drawn(tab);
}

/** Scrolls so that the element's top sits `offset` px under the window's top, and settles. */
async function scrollSoTop(tab, selector, offset) {
  await tab.evaluate(([sel, at]) => window.scrollTo({ top: window.scrollY + document.querySelector(sel).getBoundingClientRect().top - at,
    behavior: "instant" }), [selector, offset]);
  await settle(tab);
}
const scrollTo = async (tab, top) => {
  await tab.evaluate((to) => window.scrollTo({ top: to, behavior: "instant" }), top);
  await settle(tab);
};
const focusQuietly = (tab, selector) => tab.evaluate((sel) => document.querySelector(sel).focus({ preventScroll: true }), selector);
const message = (tab, data) => tab.evaluate((sent) => {
  const ready = window.__posted.find((each) => each.type === "previewReady");
  window.dispatchEvent(new MessageEvent("message", { data: { documentId: ready.documentId, revision: ready.revision,
    requestId: ready.requestId, ...sent } }));
}, data);
const item = (index) => `.okf-list-editor-item:nth-of-type(${index})`;
const input = (index) => `${item(index)} [data-okf-list-item-input]`;

async function openList(tab) {
  await tab.keyboard.press("e");
  await drawn(tab);
  await tab.click('tr[data-okf-field="tags"] [data-okf-edit-cell="value"]', { position: { x: 8, y: 8 } });
  await tab.waitForSelector(".okf-list-editor-item");
  await atRest(tab);
}
const radioCss = (tab, index) => tab.evaluate((at) => document.querySelectorAll(".myst-radio")[at].setAttribute("data-run", String(at)), index);

// ---- the scenarios --------------------------------------------------------------------------------
// `ready` brings the reader's state (element to focus out of the window when the reader can reach it);
// `act` is the reader's real action; `steps` is the same action made by script, for the second run.

const list = { markdown: fields, properties };
const scenarios = [];
const add = (scenario) => scenarios.push(scenario);

for (const [name, from, key, to] of [["ArrowDown, next option above the window", 0, "ArrowDown", 1600],
  ["ArrowUp, previous option below the window", 20, "ArrowUp", 100], ["End, last option below the window", 0, "End", 100],
  ["Home, first option above the window", 20, "Home", 1800]]) {
  add({ name: `radio: ${name}`, markdown: radios,
    ready: async (tab) => { await radioCss(tab, from); await focusQuietly(tab, `[data-run="${from}"]`); await scrollTo(tab, to); },
    act: (tab) => tab.keyboard.press(key), steps: [{ t: "key", key }] });
}

add({ name: "list: field opened by a click, its cell partly above the window (focus())", ...list,
  ready: async (tab) => {
    await tab.keyboard.press("e");
    await drawn(tab);
    const height = await tab.evaluate(() => document.querySelector('tr[data-okf-field="tags"] [data-okf-edit-cell="value"]').getBoundingClientRect().height);
    await scrollSoTop(tab, 'tr[data-okf-field="tags"] [data-okf-edit-cell="value"]', -(height - 6));
  },
  act: async (tab) => {
    const box = await tab.locator('tr[data-okf-field="tags"] [data-okf-edit-cell="value"]').boundingBox();
    await tab.mouse.click(box.x + 8, box.y + box.height - 3);
  },
  steps: [{ t: "click", sel: 'tr[data-okf-field="tags"] [data-okf-edit-cell="value"]' }] });
add({ name: "list: field opened by Enter on its focused cell, then scrolled away (focus())", ...list,
  ready: async (tab) => {
    await tab.keyboard.press("e");
    await drawn(tab);
    await focusQuietly(tab, 'tr[data-okf-field="tags"] [data-okf-edit-cell="value"]');
    await scrollTo(tab, 900);
  },
  act: (tab) => tab.keyboard.press("Enter"), steps: [{ t: "key", key: "Enter" }] });
add({ name: "list: save refused after the reader scrolled away (focusControl -> focus())", ...list,
  ready: async (tab) => {
    await openList(tab);
    await tab.focus(input(30));
    await tab.keyboard.press("End");
    await tab.keyboard.type("x");
    await tab.keyboard.press("Control+Enter");
    await tab.waitForFunction(() => window.__posted.some((each) => each.type === "previewFrontmatterSave"));
    await scrollTo(tab, 1700);
  },
  act: async (tab) => {
    const editId = await tab.evaluate(() => window.__posted.find((each) => each.type === "previewFrontmatterSave").editId);
    await message(tab, { type: "previewFrontmatterResult", editId, saved: false, error: "Refused." });
  },
  steps: [{ t: "refusal" }] });
add({ name: "list: ArrowDown on a handle scrolled away (moveItem)", ...list,
  ready: async (tab) => { await openList(tab); await focusQuietly(tab, `${item(5)} .okf-list-editor-handle`); await scrollTo(tab, 1500); },
  act: (tab) => tab.keyboard.press("ArrowDown"), steps: [{ t: "key", key: "ArrowDown" }] });
add({ name: "list: ArrowUp on a handle below the window (moveItem)", ...list,
  note: (tab) => tab.evaluate(() => (document.querySelector("[data-okf-list-item-input]") ? "" : "the list editor closed")),
  ready: async (tab) => { await openList(tab); await focusQuietly(tab, `${item(30)} .okf-list-editor-handle`); await scrollTo(tab, 300); },
  act: (tab) => tab.keyboard.press("ArrowUp"), steps: [{ t: "key", key: "ArrowUp" }] });
add({ name: "list: drag, page scrolled up, dropped on the item at the window's bottom (dropItem)", ...list, below: true,
  ready: async (tab) => { await openList(tab); await scrollSoTop(tab, item(25), 100); },
  act: async (tab) => {
    const from = await tab.locator(`${item(25)} .okf-list-editor-handle`).boundingBox();
    await tab.mouse.move(from.x + from.width / 2, from.y + from.height / 2);
    await tab.mouse.down();
    await tab.mouse.move(from.x + 40, from.y + 20, { steps: 4 });
    await tab.mouse.wheel(0, -600);
    await atRest(tab);
    const target = await tab.evaluate(() => {
      const row = [...document.querySelectorAll(".okf-list-editor-item")].filter((each) => each.getBoundingClientRect().top < 590).pop();
      const box = row.getBoundingClientRect();
      return { x: box.left + 60, y: Math.min(box.bottom - 3, 598) };
    });
    await tab.mouse.move(target.x, target.y - 4, { steps: 6 });
    await tab.mouse.move(target.x, target.y, { steps: 3 });
    await tab.mouse.up();
  },
  before: async (tab) => {
    await tab.evaluate(() => window.__perform([{ t: "drag", type: "dragstart", sel: ".okf-list-editor-item:nth-of-type(25) .okf-list-editor-handle" },
      { t: "scrollBy", by: -600 }]));
    await settle(tab);
  },
  steps: [{ t: "dropAtBottom" }] });
add({ name: "list: drag, page scrolled, released outside the list (dragend)", ...list,
  ready: async (tab) => { await openList(tab); await scrollSoTop(tab, item(10), 100); },
  act: async (tab) => {
    const from = await tab.locator(`${item(10)} .okf-list-editor-handle`).boundingBox();
    await tab.mouse.move(from.x + from.width / 2, from.y + from.height / 2);
    await tab.mouse.down();
    await tab.mouse.move(5, 300, { steps: 6 });
    await tab.mouse.wheel(0, 900);
    await atRest(tab);
    await tab.mouse.move(5, 320, { steps: 4 });
    await tab.mouse.up();
  },
  steps: [{ t: "drag", type: "dragstart", sel: `${item(10)} .okf-list-editor-handle` },
    { t: "scrollBy", by: 900 }, { t: "drag", type: "dragend", sel: `${item(10)} .okf-list-editor-handle` }] });
add({ name: "list: Backspace on an empty item scrolled away (focusNeighbour)", ...list,
  ready: async (tab) => { await openList(tab); await tab.fill(input(10), ""); await atRest(tab); await scrollTo(tab, 1500); },
  act: (tab) => tab.keyboard.press("Backspace"), steps: [{ t: "key", key: "Backspace" }] });
add({ name: "list: Enter on an empty last item scrolled away (focusNeighbour)", ...list,
  ready: async (tab) => { await openList(tab); await tab.fill(input(40), ""); await atRest(tab); await scrollTo(tab, 100); },
  act: (tab) => tab.keyboard.press("Enter"), steps: [{ t: "key", key: "Enter" }] });
add({ name: "list: remove button clicked, next item below the window (remove)", ...list, below: true,
  ready: async (tab) => { await openList(tab); await scrollSoTop(tab, item(21), 601); },
  act: (tab) => tab.locator(`${item(20)} .okf-list-editor-remove`).evaluate((button) => button.getBoundingClientRect())
    .then((box) => tab.mouse.click(box.x + box.width / 2, box.y + box.height / 2)),
  steps: [{ t: "click", sel: `${item(20)} .okf-list-editor-remove` }] });
add({ name: "list: Enter in an item scrolled away (new item)", ...list,
  ready: async (tab) => { await openList(tab); await tab.focus(input(5)); await scrollTo(tab, 1500); },
  act: (tab) => tab.keyboard.press("Enter"), steps: [{ t: "key", key: "Enter" }] });
add({ name: "list: Add item button focused, scrolled away, pressed", ...list,
  ready: async (tab) => { await openList(tab); await focusQuietly(tab, ".okf-list-editor-add"); await scrollTo(tab, 300); },
  act: (tab) => tab.keyboard.press("Enter"), steps: [{ t: "click", sel: ".okf-list-editor-add" }] });

for (const [name, from, key] of [["ArrowRight", 0, "ArrowRight"], ["End", 0, "End"], ["Home", 2, "Home"]]) {
  add({ name: `tabs: ${name} with the tab bar above the window`, markdown: tabs,
    ready: async (tab) => { await tab.click(`.myst-tab >> nth=${from}`); await atRest(tab); await scrollSoTop(tab, ".myst-tab-list", -300); },
    act: (tab) => tab.keyboard.press(key), steps: [{ t: "key", key }] });
}

for (const [name, lines, offset] of [["tall block cut by the window's top", 60, -700], ["short block, 90 px of it left", 8, "90"]]) {
  add({ name: `code copy: Tab to the button then Shift+Tab, ${name}`, markdown: code(lines),
    ready: async (tab) => {
      await scrollSoTop(tab, "pre", 100);
      await focusQuietly(tab, "pre");
      await drawn(tab);
      await tab.keyboard.press("Tab");
      await drawn(tab);
      const top = offset === "90" ? 90 - await tab.evaluate(() => document.querySelector("pre").getBoundingClientRect().height) : offset;
      await scrollSoTop(tab, "pre", top);
    },
    act: (tab) => tab.keyboard.press("Shift+Tab"), steps: [{ t: "key", key: "Tab", shift: true }] });
}

add({ name: "inline thread: Reply pressed with an empty field above the window", markdown: thread,
  ready: async (tab) => {
    await tab.click(".okf-chip");
    await tab.waitForSelector("[data-okf-thread-reply]");
    await atRest(tab);
    await scrollSoTop(tab, "[data-okf-thread-reply]", 2);
  },
  act: (tab) => tab.locator("[data-okf-thread-reply]").evaluate((button) => button.getBoundingClientRect())
    .then((box) => tab.mouse.click(box.x + box.width / 2, box.y + box.height / 2)),
  steps: [{ t: "click", sel: "[data-okf-thread-reply]" }] });

add({ name: "code copy: Tab from the block to its button, the block cut by the window's top", markdown: code(60),
  ready: async (tab) => { await scrollSoTop(tab, "pre", 100); await focusQuietly(tab, "pre"); await drawn(tab); await scrollSoTop(tab, "pre", -700); },
  act: (tab) => tab.keyboard.press("Tab"), steps: [{ t: "key", key: "Tab" }] });
add({ name: "find bar: opened with Ctrl+F, the page scrolled", markdown: finding,
  ready: (tab) => scrollTo(tab, 700), act: (tab) => tab.keyboard.press("Control+f"), steps: [] });

const openFind = async (tab) => {
  await tab.click("pre");
  await atRest(tab);
  await tab.keyboard.press("Control+f");
  await tab.keyboard.type("zebra");
  await atRest(tab);
};
add({ name: "find bar: Escape, the block that had the focus far above the match", markdown: finding,
  ready: openFind, act: (tab) => tab.keyboard.press("Escape"), steps: [{ t: "key", key: "Escape" }] });
add({ name: "find bar: Close button, the block that had the focus far above the match", markdown: finding,
  ready: openFind, act: (tab) => tab.click('[data-find-bar] button[aria-label^="Close"], [data-studio-find] button[aria-label^="Close"], button[aria-label^="Close"]'),
  steps: [{ t: "click", sel: 'button[aria-label^="Close"]' }] });
add({ name: "find bar: Ctrl+F again from the bar, page scrolled", markdown: finding,
  ready: openFind, act: (tab) => tab.keyboard.press("Control+f"), steps: [{ t: "key", key: "f", code: "KeyF", ctrl: true }] });
add({ name: "find bar: window focused again with the focus on the page", markdown: finding,
  ready: async (tab) => { await openFind(tab); await tab.evaluate(() => document.activeElement.blur()); },
  act: (tab) => tab.evaluate(() => window.dispatchEvent(new Event("focus"))), steps: [] });

const openConfirm = async (tab) => {
  await tab.click("pre");
  await atRest(tab);
  await scrollTo(tab, 1500);
  await message(tab, { type: "previewConfirm", confirmId: "confirm-1", message: "Delete it?", confirmLabel: "Delete" });
  await tab.waitForSelector("[data-studio-dialog]");
  await atRest(tab);
};
add({ name: "dialog: confirmation closed with Cancel, the focused block above the window", markdown: finding,
  ready: openConfirm, act: (tab) => tab.click("[data-studio-dialog-buttons] button >> nth=0"),
  steps: [{ t: "click", sel: "[data-studio-dialog-buttons] button" }] });
add({ name: "dialog: confirmation closed with Escape, the focused block above the window", markdown: finding,
  ready: openConfirm, act: (tab) => tab.keyboard.press("Escape"), steps: [{ t: "key", key: "Escape" }] });
add({ name: "dialog: confirmation answered, the focused block above the window", markdown: finding,
  ready: openConfirm, act: (tab) => tab.click("[data-studio-dialog-buttons] button >> nth=1"),
  steps: [{ t: "click", sel: "[data-studio-dialog-buttons] button:last-child" }] });
add({ name: "dialog: confirmation replaced by another, the focused block above the window", markdown: finding,
  ready: openConfirm,
  act: (tab) => message(tab, { type: "previewConfirm", confirmId: "confirm-2", message: "Delete the other?", confirmLabel: "Delete" }),
  steps: [] });
add({ name: "dialog: Tab and Shift+Tab round the dialog's ends", markdown: finding,
  ready: openConfirm,
  act: async (tab) => { await tab.keyboard.press("Tab"); await tab.keyboard.press("Shift+Tab"); }, steps: [] });
add({ name: "dialog: file picker opened, the focused block above the window", markdown: finding,
  ready: async (tab) => { await tab.click("pre"); await atRest(tab); await scrollTo(tab, 1500); },
  act: (tab) => message(tab, { type: "previewPickerListing", pickerId: "picker-1", folder: "", canSearch: true,
    entries: [{ name: "a.md", path: "a.md", kind: "file" }] }),
  steps: [] });

add({ name: "comment box: opened with Ctrl+Alt+M, the selection scrolled away", markdown: commented,
  ready: async (tab) => { await openBoxSelection(tab); await scrollTo(tab, 1200); },
  act: (tab) => tab.keyboard.press("Control+Alt+m"), steps: [] });
add({ name: "comment box: Escape with a draft, page scrolled away (Keep editing focused)", markdown: commented,
  ready: async (tab) => { await openDraft(tab); await scrollTo(tab, 1200); },
  act: (tab) => tab.keyboard.press("Escape"), steps: [] });
add({ name: "comment box: Keep editing by Escape, page scrolled away", markdown: commented,
  ready: async (tab) => { await openDraft(tab); await tab.keyboard.press("Escape"); await atRest(tab); await scrollTo(tab, 1200); },
  act: (tab) => tab.keyboard.press("Escape"), steps: [] });

async function openBoxSelection(tab) {
  await tab.evaluate(() => {
    const paragraph = Array.from(document.querySelectorAll("#sphinx-myst-preview-content p"))
      .find((each) => each.textContent.includes("select and comment"));
    window.scrollTo({ top: window.scrollY + paragraph.getBoundingClientRect().top - 200, behavior: "instant" });
    const range = document.createRange();
    range.selectNodeContents(paragraph);
    getSelection().removeAllRanges();
    getSelection().addRange(range);
  });
  await atRest(tab);
}
async function openDraft(tab) {
  await openBoxSelection(tab);
  await tab.keyboard.press("Control+Alt+m");
  await tab.waitForSelector("[data-okf-comment-compose-input]");
  await tab.keyboard.type("A draft.");
  await atRest(tab);
}

const openPopover = async (tab) => {
  const { postedDocumentThreads } = load("out/src/session/features/documentComments.js");
  await message(tab, { type: "previewComments", threads: await postedDocumentThreads(postedThreads) });
  await tab.waitForSelector("mark[data-okf-comment-thread]");
  await tab.click("mark[data-okf-comment-thread]");
  await tab.waitForSelector("[data-okf-comment-popover] textarea");
  await tab.click("[data-okf-comment-popover] textarea");
  await tab.keyboard.type("A reply.");
  await atRest(tab);
};
add({ name: "thread popover: Escape with a typed reply, page scrolled away", markdown: postedThreads,
  ready: async (tab) => { await openPopover(tab); await scrollTo(tab, 1200); },
  act: (tab) => tab.keyboard.press("Escape"), steps: [] });
add({ name: "thread popover: Keep editing, page scrolled away", markdown: postedThreads,
  ready: async (tab) => { await openPopover(tab); await tab.keyboard.press("Escape"); await atRest(tab); await scrollTo(tab, 1200); },
  act: (tab) => tab.keyboard.press("Escape"), steps: [] });

add({ name: "label rename: opened on a label at the window's bottom", markdown: labelled,
  ready: async (tab) => { await tab.keyboard.press("e"); await drawn(tab); await scrollSoTop(tab, "[data-okf-label]", 575); },
  act: (tab) => tab.locator("[data-okf-label]").evaluate((icon) => icon.getBoundingClientRect())
    .then((box) => tab.mouse.click(box.x + box.width / 2, box.y + box.height / 2)),
  steps: [] });

add({ name: "contents column: Escape with the focus inside the open overlay", markdown: toc,
  ready: async (tab) => {
    await scrollTo(tab, 900);
    await focusQuietly(tab, "[data-sphinx-preview-toc-rail]");
    await atRest(tab);
    await tab.keyboard.press("Tab");
    await atRest(tab);
  },
  act: (tab) => tab.keyboard.press("Escape"), steps: [] });

// ---- the runs -------------------------------------------------------------------------------------

/** Makes the action by script, inside the current task. */
function perform(steps) {
  for (const step of steps) {
    const element = step.sel ? document.querySelector(step.sel) : document.activeElement;
    if (step.t === "key") {
      element.dispatchEvent(new KeyboardEvent("keydown", { key: step.key, code: step.code || step.key,
        shiftKey: Boolean(step.shift), ctrlKey: Boolean(step.ctrl), bubbles: true, cancelable: true, composed: true }));
    } else if (step.t === "click") element.click();
    else if (step.t === "scrollBy") window.scrollBy({ top: step.by, behavior: "instant" });
    else if (step.t === "refusal") {
      const editId = window.__posted.find((each) => each.type === "previewFrontmatterSave").editId;
      const ready = window.__posted.find((each) => each.type === "previewReady");
      window.dispatchEvent(new MessageEvent("message", { data: { documentId: ready.documentId, revision: ready.revision,
        requestId: ready.requestId, type: "previewFrontmatterResult", editId, saved: false, error: "Refused." } }));
    } else if (step.t === "dropAtBottom") {
      const row = [...document.querySelectorAll(".okf-list-editor-item")].filter((each) => each.getBoundingClientRect().top < 590).pop();
      const y = Math.min(row.getBoundingClientRect().bottom - 3, 598);
      row.dispatchEvent(new DragEvent("drop", { bubbles: true, cancelable: true, dataTransfer: new DataTransfer(), clientY: y }));
      document.querySelector("[data-okf-list-item-input]:focus")?.closest(".okf-list-editor-item").querySelector(".okf-list-editor-handle")
        .dispatchEvent(new DragEvent("dragend", { bubbles: true, dataTransfer: new DataTransfer() }));
    } else if (step.t === "drag") {
      element.dispatchEvent(new DragEvent(step.type, { bubbles: true, cancelable: true, dataTransfer: new DataTransfer(),
        ...(step.y === undefined ? {} : { clientY: step.y }) }));
    }
  }
}

/** Hides a paragraph above the reader, and calls the action in the frame that lays it out, or none. */
function changeHeight([steps, below]) {
  return new Promise((resolve) => {
    const content = document.querySelector("#sphinx-myst-preview-content");
    const all = Array.from(content.querySelectorAll("p, tr[data-okf-field=summary]"));
    const target = (!below && all.filter((each) => each.getBoundingClientRect().bottom < 0).pop()) || all[all.length - 1];
    const height = document.documentElement.scrollHeight;
    const above = target.getBoundingClientRect().bottom < 0;
    const observer = new ResizeObserver(() => {
      observer.disconnect();
      const pending = window.__settling();
      if (steps) window.__perform(steps);
      resolve({ pending, above, lost: height - document.documentElement.scrollHeight });
    });
    observer.observe(content);
    requestAnimationFrame(() => { target.hidden = true; });
  });
}

const callsOf = (tab) => tab.evaluate(() => window.__focusCalls);

async function open(browser, built) {
  const tab = await openPage(browser, built, async (each) => {
    await each.addInitScript(instrument);
    await each.addInitScript(`window.__perform = ${perform.toString()};`);
  });
  tab.setDefaultTimeout(8000);
  return tab;
}

/** One action on a fresh page: the focus calls it made, where the page rests and whether that is reported. */
async function run(browser, built, scenario, mode) {
  const tab = await open(browser, built);
  try {
    await settle(tab);
    await scenario.ready(tab);
    await atRest(tab);
    let change;
    if (mode !== "real" && scenario.before) await scenario.before(tab);
    if (mode === "control") {
      change = await tab.evaluate(changeHeight, [null, scenario.below]);
      await atRest(tab);
    }
    const from = await callsOf(tab).then((calls) => calls.length);
    const sent = (await posted(tab)).length;
    const start = await tab.evaluate(() => window.scrollY);
    if (mode === "window") change = await tab.evaluate(changeHeight, [scenario.steps, scenario.below]);
    else if (mode === "control") await tab.evaluate((steps) => window.__perform(steps), scenario.steps);
    else await scenario.act(tab);
    const rest = await atRest(tab);
    await tab.waitForTimeout(400);
    const rested = await atRest(tab);
    const told = reports(await posted(tab), sent);
    const calls = (await callsOf(tab)).slice(from).map((call) => ({ ...call, source: sourceOf(built, call.bundleLine) }));
    const others = await tab.evaluate(() => window.__otherScrolls);
    const focused = await tab.evaluate(() => `${document.activeElement.tagName.toLowerCase()}.${document.activeElement.className}`);
    const note = scenario.note ? await scenario.note(tab) : "";
    return { note, start, rest: rested, reported: told.some((each) => Math.abs(each.scrollTop - rested) <= 1),
      reportedAt: told.map((each) => Math.round(each.scrollTop)), calls, change, others, focused };
  } finally {
    await tab.close();
  }
}

const round = (value) => Math.round(value * 10) / 10;

async function main() {
  if (process.env.DEBUGRUN) { await debug(); return; }
  const browser = await chromium.launch({ args: BROWSER_ARGS });
  const commit = childProcess.execFileSync("git", ["-C", checkout, "rev-parse", "HEAD"]).toString().trim();
  const changed = childProcess.execFileSync("git", ["-C", checkout, "status", "--porcelain", "--", "src"]).toString().trim();
  const lines = [
    "# CR-677: raw results of focus-run.cjs", "",
    `- commit: ${commit}${changed ? " (src/ modified)" : " (src/ untouched)"}`,
    `- Chromium: ${browser.version()} (headless, ${BROWSER_ARGS.join(" ")}, window 800x600)`,
    "- script: evidence/focus-run.cjs", "",
    "| scenario | call | element, place before | scrollY before -> after | moves | rest; reported | with a height change: rest (control) | taken back |",
    "|---|---|---|---|---|---|---|---|",
  ];
  for (const scenario of scenarios) {
    if (only && !scenario.name.includes(only)) continue;
    let row;
    try {
      const built = await buildPage(scenario.markdown, scenario.properties);
      const first = await run(browser, built, scenario, "real");
      if (first.calls.length === 0) lines.push(`| ${scenario.name} | none | | ${round(first.start)} -> ${round(first.rest)} | | no focus() call | | |`);
      const moving = first.calls.some((call) => Math.abs(call.after - call.before) > 0.5);
      let second = "";
      let taken = "";
      if (moving && scenario.steps.length > 0) {
        const control = await run(browser, built, scenario, "control");
        const inWindow = await run(browser, built, scenario, "window");
        const calls = inWindow.calls.map((call) => `${call.source} ${round(call.before)}->${round(call.after)}`).join(", ");
        second = `${round(inWindow.rest)} (${round(control.rest)}); ${calls}; pending ${inWindow.change.pending}, lost ${inWindow.change.lost} px ${inWindow.change.above ? "above" : "not above"}; reported ${inWindow.reported ? "yes" : `no [${inWindow.reportedAt}]`} (control ${control.reported ? "yes" : `no [${control.reportedAt}]`})`;
        taken = Math.abs(inWindow.rest - control.rest) > 1 ? "yes" : "no";
      }
      if (first.note) lines.push(`| ${scenario.name} | note | ${first.note} | | | | | |`);
      const lost = first.calls.some((call) => Math.abs(call.after - call.before) > 0.5) && !first.reported;
      if (lost) taken = `yes, even with no other height change (rests at ${round(first.rest)}, not reported)`;
      for (const call of first.calls) {
        const moves = Math.abs(call.after - call.before) > 0.5;
        row = `| ${scenario.name} | ${call.source}${call.preventScroll ? " (preventScroll)" : ""} | ${call.element}, ${call.where}${call.focused ? "" : ", not focused"} | ${round(call.before)} -> ${round(call.after)} | ${moves ? "yes" : "no"} | ${round(first.rest)}; ${Math.abs(first.rest - first.start) <= 0.5 ? "not scrolled" : first.reported ? "reported" : `not reported [${first.reportedAt}]`} | ${moves ? second : ""} | ${moves ? taken : ""} |`;
        lines.push(row);
      }
      if (first.others.length > 0) lines.push(`| ${scenario.name} | handler scroll | ${first.others.join("; ")} | | | | | |`);
    } catch (error) {
      lines.push(`| ${scenario.name} | ERROR | ${String(error.message || error).split("\n")[0].replaceAll("|", "/")} | | | | | |`);
    }
    process.stdout.write(`${lines.filter((line) => line.startsWith(`| ${scenario.name} |`)).join("\n")}\n`);
    fs.writeFileSync(output, `${lines.join("\n")}\n`);
  }
  await browser.close();
  process.exit(0);
}

async function debug() {
  const browser = await chromium.launch({ args: BROWSER_ARGS });
  const tab = await open(browser, await buildPage(toc));
  await tab.setViewportSize({ width: 500, height: 600 }); await settle(tab);
  const state = () => tab.evaluate(() => [document.activeElement.outerHTML.slice(0, 80), document.querySelector("[data-sphinx-preview-toc]")?.getAttribute("data-sphinx-preview-toc-overlay"), !!document.querySelector("[data-sphinx-preview-toc-rail]"), document.querySelector("[data-sphinx-preview-toc-toggle]")?.getAttribute("aria-pressed"), getComputedStyle(document.querySelector("[data-sphinx-preview-toc-rail]") || document.body).display]);
  console.log("load", await state());
  await tab.evaluate(() => document.querySelector("[data-sphinx-preview-toc-toggle]").click());
  await settle(tab); console.log("clicked", await state());
  await tab.evaluate(() => document.querySelector("[data-sphinx-preview-toc-rail]")?.focus());
  await settle(tab); console.log("rail", await state());
  await tab.keyboard.press("Tab"); await settle(tab); console.log("tab", await state());
  await tab.keyboard.press("Escape"); await settle(tab); console.log("escape", await state());
  await browser.close();
  process.exit(0);
}
void main();
