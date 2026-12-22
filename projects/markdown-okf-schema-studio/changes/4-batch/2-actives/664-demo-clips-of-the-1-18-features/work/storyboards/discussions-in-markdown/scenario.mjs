// The scenario of the clip: the raw Markdown on the left, Studio on the right. A sentence is commented in Studio,
// answered and resolved: the markers and the thread block appear and change in the raw text. The last beat shows
// the part of the CFM specification about comment threads, opened off camera in a second tab of the right group.
// The text of every caption, badge and time is in clip.md, not here.
import { relative, resolve } from "node:path";

/** The CFM page of the branch, copied at setup and not edited. The kit is run from the repository root. */
const CFM_SOURCE = relative(import.meta.dirname, resolve("docs/cfm/0.1/index.md"));
const CFM = "cfm-specification.md";
const FILE = "release-plan.md";

export const stage = { "stage/release-plan.md": FILE, [CFM_SOURCE]: CFM };
export const open = [FILE];

export const settings = {
  "window.zoomLevel": 1,
  "editor.lineHeight": 17,
  "editor.scrollbar.vertical": "hidden",
  "editor.scrollbar.horizontal": "hidden",
  "editor.overviewRulerBorder": false,
  "editor.hideCursorInOverviewRuler": true,
  // Only the CFM page opens in Studio by default: the discussed file stays a text editor on the left.
  "workbench.editorAssociations": { [CFM]: "markdown-okf-schema-studio.editor" },
};

export const checks = { editMode: "off", paste: false };

const SENTENCE = "The export ships in week 3, after the review.";
const COMMENT = "Is week 3 realistic?";
const REPLY = "Yes, the parser is done.";
/** Example author names of the CFM page: none may ever be in the filmed viewport. */
const EXAMPLE_NAMES = /\b(Ada|Bob|Carol)\b/u;
const NO_SCROLLBAR = "*, *::before, *::after { scrollbar-width: none !important; } ::-webkit-scrollbar { display: none !important; }";

const normalise = (text) => text.replaceAll("\u00a0", " ").replace(/\s+/gu, " ").trim();

const LEFT_EDITOR = `
  const editors = [...document.querySelectorAll(".monaco-editor")].filter((e) => e.querySelector(".view-lines"));
  const editor = editors.sort((a, b) => a.getBoundingClientRect().x - b.getBoundingClientRect().x)[0];
  const viewLines = editor ? [...editor.querySelectorAll(".view-lines .view-line")].sort((a, b) => a.getBoundingClientRect().y - b.getBoundingClientRect().y) : [];
`;

const rawText = (page) => page.evaluate(`(() => { ${LEFT_EDITOR} return viewLines.map((l) => l.textContent.replaceAll("\\u00a0", " ")).join(""); })()`);

/** The rectangle of the word `word` in the left editor, and the bottom of its last line. */
const rawWord = (page, word) => page.evaluate(`(() => {
  ${LEFT_EDITOR}
  let found = null;
  for (const line of viewLines) {
    const walker = document.createTreeWalker(line, NodeFilter.SHOW_TEXT);
    for (let node = walker.nextNode(); node && !found; node = walker.nextNode()) {
      const at = node.data.indexOf(${JSON.stringify(word)});
      if (at < 0) continue;
      const range = document.createRange();
      range.setStart(node, at);
      range.setEnd(node, at + ${word.length});
      const r = range.getBoundingClientRect();
      found = { x: r.x, y: r.y, w: r.width, h: r.height };
    }
  }
  const filled = viewLines.filter((l) => l.textContent.trim());
  const bottom = filled.length ? filled.at(-1).getBoundingClientRect().bottom : 0;
  return { word: found, bottom: bottom / innerHeight, width: innerWidth, height: innerHeight };
})()`);

async function until(t, read, ok, ms, what) {
  const deadline = Date.now() + ms;
  let value;
  for (;;) {
    try {
      value = await read();
      if (ok(value)) return value;
    } catch (error) {
      value = String(error?.message ?? error);
    }
    if (Date.now() > deadline) throw new Error(`${what}: ${JSON.stringify(value)}`);
    await t.sleep(100);
  }
}

/** The preview frame whose content holds `text`, and that is shown. */
async function frameWith(t, text) {
  return until(t, async () => {
    for (const frame of t.page.frames()) {
      try {
        if (frame.isDetached()) continue;
        const content = frame.locator("#sphinx-myst-preview-content");
        if ((await content.count()) && (await content.innerText()).includes(text) && (await (await frame.frameElement()).isVisible())) return frame;
      } catch {
        // detached
      }
    }
    return null;
  }, (frame) => frame !== null, 15000, `no shown preview frame holds "${text}"`);
}

/** The example author names that are in the viewport of the frame. */
function namesInView(frame) {
  return frame.evaluate((source) => {
    const pattern = new RegExp(source, "u");
    const seen = [];
    const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    for (let node = walker.nextNode(); node; node = walker.nextNode()) {
      const match = pattern.exec(node.data);
      if (!match) continue;
      const range = document.createRange();
      range.setStart(node, match.index);
      range.setEnd(node, match.index + match[0].length);
      for (const r of range.getClientRects()) if (r.bottom > 0 && r.top < window.innerHeight) seen.push(match[0]);
    }
    return seen;
  }, EXAMPLE_NAMES.source);
}

const hideScrollbars = (frame) => frame.evaluate((rules) => {
  const sheet = new CSSStyleSheet();
  sheet.replaceSync(rules);
  document.adoptedStyleSheets = [...document.adoptedStyleSheets, sheet];
}, NO_SCROLLBAR);

const center = (r) => ({ x: r.x + r.w / 2, y: r.y + r.h / 2 });

async function readingOff(t, text) {
  const frame = await frameWith(t, text);
  if ((await frame.evaluate(() => document.documentElement.getAttribute("data-sphinx-preview-edit-mode"))) === "on") {
    await frame.locator("[data-sphinx-preview-edit-toggle]").first().click();
    await t.sleep(800);
  }
  const now = await frameWith(t, text);
  return { frame: now, mode: await now.evaluate(() => document.documentElement.getAttribute("data-sphinx-preview-edit-mode")) };
}

export async function setup(t) {
  const { page } = t;
  const editorCount = () => page.locator(".monaco-editor .view-lines").count();
  await page.locator(".monaco-editor").first().click();
  await page.keyboard.press("ControlOrMeta+Backslash");
  await until(t, editorCount, (n) => n >= 2, 10000, "Split Editor Right gave no second editor");
  await t.sleep(400);
  const quick = page.locator(".quick-input-widget");
  const row = (text) => quick.locator(".quick-input-list .monaco-list-row", { hasText: text });
  await page.keyboard.press("F1");
  await until(t, () => quick.isVisible(), Boolean, 10000, "no command palette");
  await page.keyboard.type("Reopen Editor With...", { delay: 30 });
  await until(t, () => row("With...").count(), (n) => n > 0, 10000, "no Reopen Editor With command");
  await row("With...").first().click();
  await until(t, () => row("Markdown OKF-Schema Studio").count(), (n) => n > 0, 10000, "Studio is not in the editor list");
  await page.keyboard.type("Markdown OKF-Schema Studio", { delay: 30 });
  await t.sleep(600);
  await page.keyboard.press("Enter");
  await frameWith(t, "Release plan");
  await t.sleep(1500);

  // The CFM page: a second tab of the right group, scrolled to its comment threads, then left behind.
  await page.keyboard.press("ControlOrMeta+p");
  await until(t, () => quick.isVisible(), Boolean, 10000, "no quick open");
  await page.keyboard.type(CFM, { delay: 30 });
  await until(t, () => row(CFM).count(), (n) => n > 0, 10000, "quick open does not list the CFM page");
  await page.keyboard.press("Enter");
  let cfm = await frameWith(t, "has two parts");
  await t.sleep(2500);
  ({ frame: cfm } = await readingOff(t, "has two parts"));
  await hideScrollbars(cfm);
  await cfm.evaluate(() => {
    const head = [...document.querySelectorAll("#sphinx-myst-preview-content strong")].find((e) => e.textContent === "A thread");
    window.scrollTo(0, window.scrollY + head.getBoundingClientRect().top - 24);
  });
  await t.sleep(1500);
  t.record("cfmNamesInViewAtSetup", await namesInView(cfm));
  if ((await namesInView(cfm)).length) throw new Error(`example names are in the CFM viewport: ${await namesInView(cfm)}`);

  // Back to the discussed file.
  await page.keyboard.press("ControlOrMeta+PageUp");
  const { frame, mode } = await readingOff(t, "Release plan");
  await t.sleep(1500);
  t.record("readingMode", mode);
  if (mode !== "off") throw new Error(`Studio is not in reading mode (${mode})`);
  await hideScrollbars(frame);
  t.original = t.workspaceFile(FILE);
  if (t.original.includes("COMMENT:")) throw new Error("the staged file already holds a comment marker");
  const offset = await (await frame.frameElement()).boundingBox();
  const heading = await t.rectOf(frame.locator("#sphinx-myst-preview-content h1").first(), true);
  t.park = { x: offset.x + heading.x + heading.w + 60, y: offset.y + heading.y + heading.h / 2 };
  await t.moveTo(t.park.x, t.park.y, 0.1);
  await t.sleep(500);
}

export async function run(t) {
  const { page } = t;
  const start = Date.now();
  const at = (seconds) => t.sleep(Math.max(0, start + seconds * 1000 - Date.now()));
  let frame = await frameWith(t, "Release plan");

  // 1. Select the sentence, comment, save.
  await at(0.3);
  await t.selectText(frame, "The export", "review.");
  const selected = normalise(await frame.evaluate(() => getSelection()?.toString() ?? ""));
  t.record("selection", selected);
  if (selected !== SENTENCE) throw new Error(`the page selection is not the sentence: "${selected}"`);
  const button = frame.locator("[data-okf-comment-create]");
  await button.first().waitFor({ state: "visible", timeout: 2000 });
  const b = center(await t.rectOf(button));
  await t.moveTo(b.x, b.y, 0.6);
  await at(2.5);
  await t.click();
  const input = frame.locator("[data-okf-comment-compose-input]");
  await input.first().waitFor({ state: "visible", timeout: 2000 });
  await at(2.8);
  await page.keyboard.type(COMMENT, { delay: 45 });
  t.keyFrame("typed");
  await at(4.4);
  await t.press("ControlOrMeta+Enter", "save");
  const highlight = () => frame.locator("mark[data-okf-comment-thread]");
  await until(t, async () => {
    frame = await frameWith(t, "Release plan");
    return { marked: normalise((await highlight().allTextContents()).join(" ")), raw: await rawText(page) };
  }, (v) => v.marked === SENTENCE && v.raw.includes(COMMENT), 4000, "after Save the page and the raw text do not show the thread");
  await at(5.3);
  t.keyFrame("commented");

  // 2. Open the thread and reply.
  const m = center(await t.rectOf(highlight().first()));
  await t.moveTo(m.x, m.y, 0.7);
  await at(6.3);
  await t.click();
  const popover = frame.locator("[data-okf-comment-popover]");
  await popover.first().waitFor({ state: "visible", timeout: 2000 });
  const replyInput = frame.locator("[data-okf-comment-reply-input]");
  const r = await t.rectOf(replyInput.first());
  await at(6.8);
  await t.moveTo(r.x + 40, r.y + r.h / 2, 0.6);
  await at(7.7);
  await t.click();
  await at(7.9);
  await page.keyboard.type(REPLY, { delay: 45 });
  await at(9.5);
  await t.press("ControlOrMeta+Enter", "reply");
  await until(t, () => rawText(page), (raw) => raw.includes(REPLY), 4000, "the raw text does not show the reply");
  await at(10.3);
  t.keyFrame("replied");

  // 3. Resolve.
  const resolveButton = frame.locator("[data-okf-comment-resolve]");
  await resolveButton.first().waitFor({ state: "visible", timeout: 3000 });
  const v = center(await t.rectOf(resolveButton.first()));
  await t.moveTo(v.x, v.y, 0.6);
  await at(11.5);
  await t.click();
  await until(t, () => rawText(page), (raw) => raw.includes(":thread resolved"), 4000, "the raw text does not say resolved");
  await at(12.0);
  const [windowWidth, windowHeight] = await page.evaluate(() => [innerWidth, innerHeight]);
  const left = await page.locator(".editor-group-container").nth(0).boundingBox();
  const word = await rawWord(page, "resolved");
  t.record("rawBottom", word.bottom);
  t.record("resolvedWord", word.word);
  t.record("leftPane", left);
  if (!word.word) throw new Error("the word resolved is not in the left editor");
  if (windowWidth / left.width < 1.95) throw new Error(`the left pane (${left.width} of ${windowWidth}) is wider than half the window`);
  const bandHeight = Math.floor((0.86 * windowHeight) / 2) - 1;
  const bandTop = Math.max(0, Math.min(word.word.y - 110, windowHeight - bandHeight));
  t.zoom("raw", { x: left.x, y: bandTop, w: Math.min(left.width, windowWidth / 2), h: bandHeight });
  await t.moveTo(t.park.x, t.park.y, 0.6);
  await at(12.8);
  t.mark("1", { x: word.word.x - 4, y: word.word.y - 2, w: word.word.w + 8, h: word.word.h + 4 });
  await at(13.4);
  t.keyFrame("resolved");
  await at(14.1);
  t.unmark("1");
  t.unzoom("raw");

  // 4. The CFM specification, in the same window.
  await at(14.8);
  const tab = page.locator(".editor-group-container").nth(1).locator(".tab", { hasText: CFM });
  const c = center(await t.rectOf(tab.first()));
  await t.moveTo(c.x, c.y, 0.7);
  await at(15.9);
  await t.click();
  const cfm = await frameWith(t, "has two parts");
  const seen = [];
  for (let i = 0; i < 12; i++) {
    seen.push(await namesInView(cfm));
    await t.sleep(80);
  }
  await hideScrollbars(cfm);
  t.record("cfmNamesInViewAfterSwitch", seen.flat());
  if (seen.flat().length) throw new Error(`example names showed on the CFM page: ${seen.flat()}`);
  const area = await (await cfm.frameElement()).boundingBox();
  await t.moveTo(area.x + area.width - 40, area.y + area.height * 0.55, 0.7);
  await at(18.0);
  t.keyFrame("specification");
  const last = await namesInView(cfm);
  if (last.length) throw new Error(`example names are on the CFM page at the end: ${last}`);
  t.record("pasteWidgets", await page.locator(".post-edit-widget").count());
  await at(19.5);
}

export async function verify(t) {
  const shape = (text) => text.replace(/t_[0-9a-f]+/gu, "t_ID").replace(/c_[0-9a-f]+/gu, "c_ID").replace(/date="[^"]+"/gu, "date=\"D\"");
  let text = "";
  for (let i = 0; i < 12; i++) {
    text = t.workspaceFile(FILE);
    if (text.includes("thread resolved") && text.includes(REPLY)) break;
    await t.sleep(250);
  }
  const names = [...text.matchAll(/name="([^"]*)"/gu)].map((match) => match[1]);
  if (names.length !== 2 || names.some((name) => name !== "Reviewer")) throw new Error(`the names are not twice Reviewer: ${JSON.stringify(names)}`);
  if (!shape(text).includes("<!-- COMMENT:t_ID:thread resolved\n")) throw new Error(`no resolved thread block: ${JSON.stringify(text)}`);
  return { text: shape(text) };
}
