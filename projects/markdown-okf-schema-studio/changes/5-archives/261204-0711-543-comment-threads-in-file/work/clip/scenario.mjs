// The scenario of the clip: the raw text of a timing spec on the left, Studio on the right. The user selects the
// text "300 ms" of a table cell in Studio, comments on it, and saves: the markers and the thread block appear in the
// raw text. A scripted agent (this file writes the Markdown file on disk, as an external agent would) answers in the
// thread with a proposal; the user opens the thread, accepts in the Reply box, and the agent changes the cell to
// "150 ms" and removes the markers and the thread block. The page and the raw text show it.
// The text of every caption, badge and time is in clip.md, not here.
import { readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";

/** Clip-relative file to workspace-relative file. */
export const stage = { "stage/checkout-timing.md": "checkout-timing.md" };

/** Opened with the window, as the built-in text editor (Studio has priority "option"); setup puts Studio on its right. */
export const open = ["checkout-timing.md"];

/** No setting beyond the kit's profile (comments.authorName is "Reviewer" there). */
export const settings = {};

/** Reading mode at the start, no paste. */
export const checks = { editMode: "off", paste: false };

const FILE = "checkout-timing.md";
const CELL = "300 ms";
const NEW_CELL = "150 ms";
const COMMENT = "300 ms is slow. Can the backend do better?";
const AGENT_REPLY = "With the tax rates cached, 150 ms holds. Shall I set 150 ms?";
const ACCEPT = "Yes, go ahead.";
/** The id of the agent's comment: `c_` and 8 hex, as the format wants. */
const AGENT_COMMENT_ID = "c_a9e1b2c3";

/** The text of the file at the end: the stage with the cell changed, no marker, no thread block. */
export function expectedFinal(stageText) {
  return stageText.replace(`| Backend | ${CELL} |`, `| Backend | ${NEW_CELL} |`);
}

const normalise = (text) => text.replaceAll(" ", " ").replace(/\s+/gu, " ").trim();

/** The left text editor: of the editors that show lines, the leftmost. */
const LEFT_EDITOR = `
  const editors = [...document.querySelectorAll(".monaco-editor")].filter((e) => e.querySelector(".view-lines"));
  const editor = editors.sort((a, b) => a.getBoundingClientRect().x - b.getBoundingClientRect().x)[0];
  const viewLines = editor ? [...editor.querySelectorAll(".view-lines .view-line")].sort((a, b) => a.getBoundingClientRect().y - b.getBoundingClientRect().y) : [];
`;

/** The text the left editor shows, its visual lines joined (word wrap is on). */
async function rawText(page) {
  return page.evaluate(`(() => {
    ${LEFT_EDITOR}
    // Joined with nothing: a long line wraps, and its visual lines put end to end give it back.
    return viewLines.map((line) => line.textContent.replaceAll("\\u00a0", " ")).join("");
  })()`);
}

/** The rectangle of the visible lines of the left editor that are not empty. */
async function rawBox(page) {
  return page.evaluate(`(() => {
    ${LEFT_EDITOR}
    const rects = viewLines.filter((l) => l.textContent.trim()).map((l) => { const r = document.createRange(); r.selectNodeContents(l); return r.getBoundingClientRect(); });
    if (!rects.length) return null;
    const x = Math.min(...rects.map((r) => r.x)), y = Math.min(...rects.map((r) => r.y));
    return { x, y, w: Math.max(...rects.map((r) => r.right)) - x, h: Math.max(...rects.map((r) => r.bottom)) - y };
  })()`);
}

/** A step of the layout: its result is checked, else it throws, naming the step. */
async function step(t, name, action, done) {
  await action();
  for (let attempt = 0; attempt < 40; attempt++) {
    if (await done()) return;
    await t.sleep(250);
  }
  const quickText = await t.page.locator(".quick-input-widget").innerText().catch(() => "(no quick input)");
  throw new Error(`layout step "${name}" did not give its result (quick input: ${JSON.stringify(quickText)})`);
}

/** The edit-mode attribute, read from a fresh preview frame (the webview reloads while the layout changes). */
async function editMode(t) {
  for (let attempt = 0; attempt < 20; attempt++) {
    try {
      const frame = await t.frameOf();
      return { frame, mode: await frame.evaluate(() => document.documentElement.getAttribute("data-sphinx-preview-edit-mode")) };
    } catch {
      await t.sleep(300);
    }
  }
  throw new Error("the preview frame never settled");
}

/** Waits for a locator to be visible, or throws with `what` after `ms`. */
async function waitFor(locator, ms, what) {
  try {
    await locator.first().waitFor({ state: "visible", timeout: ms });
  } catch {
    throw new Error(`${what} did not appear within ${ms} ms`);
  }
}

/** Polls `read` until `ok(value)` or the deadline; returns the last value and whether it held. */
async function until(t, read, ok, ms) {
  const deadline = Date.now() + ms;
  let value;
  for (;;) {
    value = await read();
    if (ok(value)) return { value, held: true };
    if (Date.now() > deadline) return { value, held: false };
    await t.sleep(100);
  }
}

/** Off camera: the file as text on the left, Studio on the right in reading mode, the pointer parked. */
export async function setup(t) {
  const { page } = t;
  const editorCount = () => page.locator(".monaco-editor .view-lines").count();
  await page.locator(".monaco-editor").first().click();
  // Split right: the new group, on the right, has the focus; it is reopened in Studio.
  await step(t, "Split Editor Right", () => page.keyboard.press("ControlOrMeta+Backslash"), async () => (await editorCount()) >= 2);
  await t.sleep(400);
  const quick = page.locator(".quick-input-widget");
  const quickRows = () => quick.locator(".quick-input-list .monaco-list-row").count();
  const quickShown = async () => (await quick.isVisible()) && (await quickRows()) > 0;
  await step(t, "Command Palette", () => page.keyboard.press("F1"), quickShown);
  await page.keyboard.type("Reopen Editor With...", { delay: 30 });
  const command = quick.locator(".quick-input-list .monaco-list-row", { hasText: "With..." });
  await step(t, "Reopen Editor With (command)", () => t.sleep(500), async () => (await command.count()) > 0);
  await command.first().click();
  await step(t, "Reopen Editor With (editor list)", () => t.sleep(500), async () => (await quick.locator(".quick-input-list .monaco-list-row", { hasText: "Markdown OKF-Schema Studio" }).count()) > 0);
  await page.keyboard.type("Markdown OKF-Schema Studio", { delay: 30 });
  await t.sleep(600);
  await page.keyboard.press("Enter");
  let frame;
  try {
    frame = await t.frameOf();
  } catch (error) {
    throw new Error(`layout step "Reopen Editor With Studio" gave no preview frame: ${error.message}`);
  }
  await t.sleep(1500);
  if ((await editorCount()) !== 1) throw new Error(`layout: expected one text editor beside Studio, found ${await editorCount()}`);
  const area = await (await frame.frameElement()).boundingBox();
  const raw = await rawBox(page);
  if (!raw || !area || raw.x > area.x) throw new Error(`layout: the text editor is not on the left of Studio (text ${JSON.stringify(raw)}, Studio ${JSON.stringify(area)})`);

  let mode;
  ({ frame, mode } = await editMode(t));
  if (mode === "on") {
    await frame.locator("[data-sphinx-preview-edit-toggle]").first().click();
    for (let i = 0; i < 20 && mode !== "off"; i++) {
      await t.sleep(250);
      ({ frame, mode } = await editMode(t));
    }
  }
  t.record("readingMode", mode);
  if (mode !== "off") throw new Error(`Studio is not in reading mode (data-sphinx-preview-edit-mode is ${mode})`);
  const threads = await frame.locator("mark[data-okf-comment-thread]").count();
  if (threads !== 0) throw new Error(`the page holds ${threads} comment highlight(s) before the take`);
  t.original = t.workspaceFile(FILE);
  if (t.original.includes("COMMENT:")) throw new Error("the staged file already holds a comment marker");
  const table = await frame.locator("#sphinx-myst-preview-content table").first().boundingBox();
  if (!table) throw new Error("the page has no table box");
  await t.moveTo(table.x + table.width / 2, table.y + table.height + 90, 0.1);
  await t.sleep(500);
}

/** The scripted agent: reads the file from disk and writes it back, as an external agent would. */
function agent(t) {
  const path = join(t.workspace, FILE);
  const read = () => readFileSync(path, "utf8");
  return {
    read,
    /** The thread id of the one thread of the file. */
    threadId() {
      return /<!-- COMMENT:(t_[0-9a-f]{8}):thread/u.exec(read())?.[1];
    },
    /** Appends a comment of the agent to the thread block, before its closing `-->`. */
    reply(id, body) {
      const text = read();
      const block = new RegExp(`(<!-- COMMENT:${id}:thread\\n[\\s\\S]*?</comment>)(\\n-->)`, "u");
      if (!block.test(text)) throw new Error(`the agent found no thread block ${id} in the file: ${JSON.stringify(text)}`);
      const date = new Date().toISOString();
      writeFileSync(path, text.replace(block, `$1\n<comment id="${AGENT_COMMENT_ID}" name="Agent" date="${date}">\n${body}\n</comment>$2`));
    },
    /** Applies the accepted change: the cell's new value, the markers and the thread block removed. */
    apply(id) {
      const text = read();
      const start = `<!-- COMMENT:${id}:start -->`;
      const end = `<!-- COMMENT:${id}:end -->`;
      const cell = `${start}${CELL}${end}`;
      if (!text.includes(cell)) throw new Error(`the agent did not find the markers right around "${CELL}": ${JSON.stringify(text)}`);
      const withoutBlock = text.replace(new RegExp(`\\n*<!-- COMMENT:${id}:thread\\n[\\s\\S]*?\\n-->\\n*`, "u"), "\n");
      writeFileSync(path, withoutBlock.replace(cell, NEW_CELL));
    },
  };
}

/** The filmed action. */
export async function run(t) {
  const { page } = t;
  const start = Date.now();
  const at = (seconds) => t.sleep(Math.max(0, start + seconds * 1000 - Date.now()));
  const home = { ...t.pointer };
  const bot = agent(t);
  let frame = await t.frameOf();

  // 1. Select the cell's text in Studio, comment, save.
  await at(0.3);
  await t.selectText(frame, CELL, CELL);
  const selected = normalise(await frame.evaluate(() => getSelection()?.toString() ?? ""));
  t.record("selection", selected);
  if (selected !== CELL) throw new Error(`the page selection is not the cell's text: "${selected}"`);

  const button = frame.locator("[data-okf-comment-create]");
  await waitFor(button, 2000, "the Comment button");
  const buttonRect = await t.rectOf(button);
  await t.moveTo(buttonRect.x + buttonRect.w / 2, buttonRect.y + buttonRect.h / 2, 0.6);
  await at(2.4);
  await t.click();
  const input = frame.locator("[data-okf-comment-compose-input]");
  await waitFor(input, 2000, "the comment box");
  await at(2.7);
  await page.keyboard.type(COMMENT, { delay: 40 });
  const typed = await input.first().inputValue();
  if (typed !== COMMENT) throw new Error(`the comment box holds "${typed}", expected "${COMMENT}"`);
  t.keyFrame("typed");
  await at(4.9);
  await t.press("ControlOrMeta+Enter", "save");

  const highlight = () => frame.locator("mark[data-okf-comment-thread]");
  let seen = await until(t, async () => {
    frame = await t.frameOf();
    return { marked: normalise((await highlight().allTextContents()).join(" ")), raw: await rawText(page), closed: (await frame.locator("[data-okf-comment-compose]").count()) === 0 };
  }, (v) => v.closed && v.marked === CELL && v.raw.includes(`:start -->${CELL}<!-- COMMENT:`) && v.raw.includes(COMMENT), 4000);
  t.record("afterSave", seen.value);
  if (!seen.held) {
    const errors = (await frame.locator("[data-okf-comment-error]").allTextContents()).join(" | ");
    throw new Error(`after Save the page and the raw text do not show the thread (${JSON.stringify(seen.value)}, error: "${errors}")`);
  }
  t.keyFrame("commented");

  // 2. The agent answers in the file, once the saved text is on disk.
  const onDisk = await until(t, async () => bot.threadId(), (id) => id !== undefined && bot.read().includes(COMMENT), 4000);
  if (!onDisk.held) throw new Error(`the thread is not on disk 4 s after Save: ${JSON.stringify(bot.read())}`);
  const id = onDisk.value;
  t.record("threadId", id);
  await at(6.6);
  bot.reply(id, AGENT_REPLY);
  seen = await until(t, () => rawText(page), (raw) => raw.includes("name=\"Agent\"") && raw.includes("150 ms holds"), 4000);
  if (!seen.held) throw new Error(`the raw text does not show the agent's reply: ${JSON.stringify(seen.value)}`);
  t.keyFrame("agent-replied");

  // 3. The user opens the thread, reads the proposal and accepts in the Reply box.
  frame = await t.frameOf();
  const markRect = await t.rectOf(highlight().first());
  await t.moveTo(markRect.x + markRect.w / 2, markRect.y + markRect.h / 2, 0.7);
  await at(8.4);
  await t.click();
  const popover = frame.locator("[data-okf-comment-popover]");
  await waitFor(popover, 2000, "the thread popover");
  const bodies = await until(t, async () => (await frame.locator("[data-okf-comment-popover] [data-okf-comment-body]").allTextContents()).map(normalise), (list) => list.length === 2, 3000);
  t.record("popoverBodies", bodies.value);
  if (!bodies.held || bodies.value[0] !== COMMENT || bodies.value[1] !== AGENT_REPLY) throw new Error(`the thread popover does not show the two comments: ${JSON.stringify(bodies.value)}`);
  await t.sleep(200);
  const box = await t.rectOf(popover.first());
  const hl = await t.rectOf(highlight().first());
  const pad = 20;
  const ux = Math.min(box.x, hl.x) - pad, uy = Math.min(box.y, hl.y) - pad;
  const ur = Math.max(box.x + box.w, hl.x + hl.w) + pad, ub = Math.max(box.y + box.h, hl.y + hl.h) + pad;
  await at(8.9);
  t.zoom("thread", { x: ux, y: uy, w: ur - ux, h: ub - uy });
  const air = (r) => ({ x: r.x - 6, y: r.y - 3, w: r.w + 12, h: r.h + 6 });
  const agentItem = frame.locator("[data-okf-comment-popover] [data-okf-comment-body]").nth(1);
  await at(9.6);
  t.mark("1", air(await t.rectOf(agentItem)));
  t.keyFrame("proposal");
  await at(11.4);
  t.unmark("1");

  const replyInput = frame.locator("[data-okf-comment-reply-input]");
  const replyRect = await t.rectOf(replyInput.first());
  await t.moveTo(replyRect.x + 40, replyRect.y + replyRect.h / 2, 0.6);
  await at(12.2);
  await t.click();
  await at(12.5);
  await page.keyboard.type(ACCEPT, { delay: 45 });
  const replyTyped = await replyInput.first().inputValue();
  if (replyTyped !== ACCEPT) throw new Error(`the Reply box holds "${replyTyped}", expected "${ACCEPT}"`);
  await at(13.5);
  await t.press("ControlOrMeta+Enter", "reply");
  seen = await until(t, () => rawText(page), (raw) => raw.includes(ACCEPT), 4000);
  if (!seen.held) throw new Error(`the raw text does not show the accepting reply: ${JSON.stringify(seen.value)}`);
  // The page clears the Reply box before it draws the new comment: name the key frame once the
  // thread shows the third comment, not on the raw text alone (the first trial caught the gap).
  const third = await until(t, async () => (await frame.locator("[data-okf-comment-popover] [data-okf-comment-body]").allTextContents()).map(normalise), (list) => list.length === 3 && list[2] === ACCEPT, 3000);
  t.record("popoverAfterReply", third.value);
  if (!third.held) throw new Error(`the thread does not show the accepting reply: ${JSON.stringify(third.value)}`);
  await t.sleep(250);
  t.keyFrame("accepted");
  await at(15.0);
  t.unzoom("thread");

  // 4. The agent applies the change and removes the thread from the file.
  const accepted = await until(t, async () => bot.read(), (text) => text.includes(ACCEPT), 4000);
  if (!accepted.held) throw new Error(`the accepting reply is not on disk: ${JSON.stringify(accepted.value)}`);
  await at(16.0);
  bot.apply(id);
  const final = expectedFinal(t.original);
  seen = await until(t, async () => {
    frame = await t.frameOf();
    const cells = await frame.evaluate(() => [...document.querySelectorAll("#sphinx-myst-preview-content td")].map((cell) => (cell.textContent ?? "").trim()));
    return { raw: await rawText(page), cells, marks: await highlight().count(), popovers: await frame.locator("[data-okf-comment-popover]").count() };
  }, (v) => !v.raw.includes("COMMENT:") && v.raw.includes(`| Backend | ${NEW_CELL} |`) && v.cells.includes(NEW_CELL) && !v.cells.includes(CELL) && v.marks === 0 && v.popovers === 0, 4000);
  t.record("afterApply", seen.value);
  if (!seen.held) throw new Error(`after the agent's change the page or the raw text is not as expected: ${JSON.stringify(seen.value)}`);
  t.keyFrame("applied");
  t.record("finalExpected", final);

  await at(19.0);
  await t.moveTo(home.x, home.y, 0.6);
  t.record("pasteWidgets", await page.locator(".post-edit-widget").count());
  await at(20.5);
}

/** The file on disk must be the stage with the one cell changed: no marker and no thread block left. */
export async function verify(t) {
  const final = expectedFinal(t.original);
  let text = "";
  for (let i = 0; i < 12; i++) {
    text = t.workspaceFile(FILE);
    if (text === final) return { text };
    await t.sleep(250);
  }
  throw new Error(`${FILE} does not hold the expected text. On disk: ${JSON.stringify(text)}`);
}
