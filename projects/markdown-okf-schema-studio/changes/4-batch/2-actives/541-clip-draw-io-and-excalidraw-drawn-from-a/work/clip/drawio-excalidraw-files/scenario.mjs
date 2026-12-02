// The scenario of the clip: one Markdown document open twice, side by side, each half the width of the window: the
// built-in text editor on the left (its two directives, {drawio} and {excalidraw}, each naming a file), Studio on the
// right, in reading mode and in Cream, with the two drawings drawn from those files as saved. One light zoom spans
// both panes; two marks outline the two directive lines, then the two drawings; then the scenario writes the saved
// version of the draw.io file into the workspace (a step "Review" is added in the flow), as a save from draw.io would,
// and Studio draws the file again: a third mark outlines the redrawn flow.
// The text of every caption and every time is in clip.md, not here.
import { readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";

/** Clip-relative file to workspace-relative file. The saved version of the draw.io file (stage/changed/) is not here: run writes it. */
export const stage = {
  "stage/design-notes.md": "design-notes.md",
  "stage/diagrams": "diagrams",
};

/** Opened with the window as the built-in text editor (Studio has priority "option"); setup puts Studio on its right. */
export const open = ["design-notes.md"];

/** No setting: every setting at its default, no editor association for the document, no theme (Cream is the default). */
export const settings = {};

/** A reading mode clip with no paste: check.json holds no paste-options line and wants reading mode at the start. */
export const checks = { editMode: "off", paste: false };

const STAGE_DIRECTORY = new URL("stage/", import.meta.url);
const read = (name) => readFileSync(new URL(name, STAGE_DIRECTORY), "utf8");

/** The stage files, character for character, read from the clip folder (a test compares them with the constants). */
export const STAGE = read("design-notes.md");
export const DRAWIO = read("diagrams/flow.drawio");
export const EXCALIDRAW = read("diagrams/flow.excalidraw");
/** The draw.io file as it is saved after the change: one more step, Review, between Draft and Publish. Written by run. */
export const CHANGED = read("changed/flow.drawio");

const DOCUMENT_LINES = STAGE.split("\n").filter((line) => line.trim() !== "");
const DRAWIO_REQUEST = "diagrams/flow.drawio";
const EXCALIDRAW_REQUEST = "diagrams/flow.excalidraw";
const EDIT_TOGGLE = "[data-sphinx-preview-edit-toggle]";
const CONTENT = "#sphinx-myst-preview-content";
/** The most the two editor groups may differ from half the editor area's width, in pixels. */
const HALF_TOLERANCE = 4;

const norm = (text) => text.replaceAll(" ", " ").replace(/\s+/gu, " ").trim();
const air = (r, x = 8, y = 6) => ({ x: r.x - x, y: r.y - y, w: r.w + 2 * x, h: r.h + 2 * y });
const union = (rects) => {
  const x = Math.min(...rects.map((r) => r.x));
  const y = Math.min(...rects.map((r) => r.y));
  return { x, y, w: Math.max(...rects.map((r) => r.x + r.w)) - x, h: Math.max(...rects.map((r) => r.y + r.h)) - y };
};
const inside = (inner, outer) => inner.x >= outer.x - 0.5 && inner.y >= outer.y - 0.5 && inner.x + inner.w <= outer.x + outer.w + 0.5 && inner.y + inner.h <= outer.y + outer.h + 0.5;
const rectText = (r) => `{x ${r.x.toFixed(1)}, y ${r.y.toFixed(1)}, w ${r.w.toFixed(1)}, h ${r.h.toFixed(1)}}`;

/**
 * The text editor is the leftmost of the editors that show lines (the workbench page itself, not the Studio webview).
 * Page coordinates, non-breaking spaces turned into spaces.
 */
const TEXT_EDITOR = `
  const editors = [...document.querySelectorAll(".monaco-editor")].filter((e) => e.querySelector(".view-lines"));
  const editor = editors.sort((a, b) => a.getBoundingClientRect().x - b.getBoundingClientRect().x)[0];
  const viewLines = editor ? [...editor.querySelectorAll(".view-lines .view-line")].sort((a, b) => a.getBoundingClientRect().y - b.getBoundingClientRect().y) : [];
`;

/** The viewport of the text editor and the texts and rectangles of its non-empty lines, top to bottom. */
async function editorLines(page) {
  return page.evaluate(`(() => {
    ${TEXT_EDITOR}
    const guard = editor ? editor.querySelector(".overflow-guard")?.getBoundingClientRect() : undefined;
    const lines = viewLines.filter((line) => line.textContent?.trim()).map((line) => {
      const range = document.createRange();
      range.selectNodeContents(line);
      const rect = range.getBoundingClientRect();
      return { text: line.textContent.replaceAll("\\u00a0", " "), x: rect.x, y: rect.y, w: rect.width, h: rect.height };
    });
    return { viewport: guard ? { x: guard.x, y: guard.y, w: guard.width, h: guard.height } : null, lines };
  })()`);
}

/** The editor groups' widths and the editor area's: { area, groups: [{ x, w }] }, groups left to right. */
async function groupWidths(page) {
  return page.evaluate(() => {
    const groups = [...document.querySelectorAll(".editor-group-container")]
      .map((group) => group.getBoundingClientRect())
      .sort((a, b) => a.x - b.x)
      .map((rect) => ({ x: Math.round(rect.x * 10) / 10, w: Math.round(rect.width * 10) / 10 }));
    const area = document.querySelector(".part.editor")?.getBoundingClientRect();
    return { area: area ? Math.round(area.width * 10) / 10 : 0, groups };
  });
}

const evenProblem = (widths) => {
  if (widths.groups.length !== 2) return `${widths.groups.length} editor groups, expected 2`;
  const off = widths.groups.map((group) => Math.abs(group.w - widths.area / 2));
  return off.every((value) => value <= HALF_TOLERANCE) ? null : `the groups are ${widths.groups.map((group) => group.w).join(" and ")} px wide in an editor area of ${widths.area} px`;
};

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

/** Runs a command of the Command Palette by the text of its row; waits for the palette to close. */
async function paletteCommand(t, typed, rowText) {
  const quick = t.page.locator(".quick-input-widget");
  const row = quick.locator(".quick-input-list .monaco-list-row", { hasText: rowText });
  await step(t, `Command Palette (${rowText})`, () => t.page.keyboard.press("F1"), async () => (await quick.isVisible()) && (await quick.locator(".quick-input-list .monaco-list-row").count()) > 0);
  await t.page.keyboard.type(typed, { delay: 30 });
  await step(t, `${rowText} (command)`, () => t.sleep(500), async () => (await row.count()) > 0);
  await row.first().click();
  return quick;
}

/** The two drawings' state in a fresh preview frame (the webview reloads while the layout changes), or null. */
async function readDrawings(t) {
  try {
    const frame = await t.frameOf();
    return await frame.evaluate(() => {
      const sig = (image) => {
        const text = image?.getAttribute("src") ?? "";
        let hash = 5381;
        for (let i = 0; i < text.length; i++) hash = ((hash * 33) ^ text.charCodeAt(i)) >>> 0;
        return `${text.length}:${hash}`;
      };
      const one = (kind) => {
        const diagram = document.querySelector(`.myst-diagram[data-diagram-kind="${kind}"]`);
        if (!diagram) return null;
        const image = diagram.querySelector("img.myst-diagram-image");
        return {
          state: diagram.getAttribute("data-render-state"),
          file: diagram.getAttribute("data-diagram-file"),
          loaded: image !== null && image.complete && image.naturalWidth > 0,
          sig: image ? sig(image) : "",
        };
      };
      return { drawio: one("drawio"), excalidraw: one("excalidraw") };
    });
  } catch {
    return null;
  }
}

const drawn = (found) =>
  found !== null && found.drawio?.state === "rendered" && found.drawio.loaded && found.drawio.file === DRAWIO_REQUEST
  && found.excalidraw?.state === "rendered" && found.excalidraw.loaded && found.excalidraw.file === EXCALIDRAW_REQUEST;

/**
 * The boxes of the two drawings in page coordinates: for each of draw.io and Excalidraw, its picture and the text of
 * its caption; plus the first block of the page (its heading).
 */
async function drawingRects(t) {
  const frame = await t.frameOf();
  const offset = await (await frame.frameElement()).boundingBox();
  const found = await frame.evaluate((content) => {
    const rectOf = (r) => ({ x: r.left, y: r.top, w: r.width, h: r.height });
    const one = (kind) => {
      const diagram = document.querySelector(`.myst-diagram[data-diagram-kind="${kind}"]`);
      const image = diagram?.querySelector("img.myst-diagram-image");
      const caption = diagram?.closest("figure")?.querySelector("figcaption");
      let text = null;
      if (caption) {
        const range = document.createRange();
        range.selectNodeContents(caption);
        text = rectOf(range.getBoundingClientRect());
      }
      return image ? { image: rectOf(image.getBoundingClientRect()), caption: text } : null;
    };
    const first = document.querySelector(`${content} > :first-child`);
    return { drawio: one("drawio"), excalidraw: one("excalidraw"), heading: first ? rectOf(first.getBoundingClientRect()) : null };
  }, CONTENT);
  const move = (r) => (r === null ? null : { x: r.x + offset.x, y: r.y + offset.y, w: r.w, h: r.h });
  const place = (drawing) => (drawing === null ? null : { image: move(drawing.image), caption: move(drawing.caption) });
  const result = { drawio: place(found.drawio), excalidraw: place(found.excalidraw), heading: move(found.heading) };
  if (!result.drawio || !result.excalidraw || !result.heading) throw new Error(`the page lacks a drawing or its heading: ${JSON.stringify(found)}`);
  return result;
}

/** The pieces a mark or a pad is made of, for one drawing. */
const partsOf = (drawing) => [drawing.image, ...(drawing.caption ? [drawing.caption] : [])];

/** The edit-mode attribute and the theme, read from a fresh preview frame; null while the webview reloads. */
async function pageState(t) {
  try {
    const frame = await t.frameOf();
    return {
      frame,
      mode: await frame.evaluate(() => document.documentElement.getAttribute("data-sphinx-preview-edit-mode")),
      theme: await frame.evaluate(() => document.documentElement.getAttribute("data-sphinx-preview-theme-mode")),
    };
  } catch {
    return null;
  }
}

/** Puts the preview back at the top, whatever element scrolls it. */
async function toTop(frame) {
  await frame.evaluate((content) => {
    let element = document.querySelector(content);
    while (element) {
      element.scrollTop = 0;
      element = element.parentElement;
    }
    document.scrollingElement.scrollTop = 0;
  }, CONTENT);
}

/**
 * Off camera: the document in the text editor on the left (Split Editor Right, then the right group reopened with
 * Studio), the two groups even, Studio in reading mode and in Cream, both drawings drawn, the page and the text at the
 * top, the pointer parked off the content.
 */
export async function setup(t) {
  const { page } = t;
  const editorCount = () => page.locator(".monaco-editor .view-lines").count();

  // 1. The document is open in the text editor: split it to the right, work in the right group.
  await page.locator(".monaco-editor").first().click();
  await step(t, "Split Editor Right", () => page.keyboard.press("ControlOrMeta+Backslash"), async () => (await editorCount()) >= 2);
  const activeGroup = () =>
    page.evaluate(() => {
      const groups = [...document.querySelectorAll(".editor-group-container")].sort((a, b) => a.getBoundingClientRect().x - b.getBoundingClientRect().x);
      return groups.findIndex((group) => group.classList.contains("active"));
    });
  await step(t, "Focus the right group", () => page.keyboard.press("ControlOrMeta+2"), async () => (await activeGroup()) === 1);
  await t.sleep(400);

  // 2. The right group reopened with Studio ("Reopen Editor With..." then the editor's name).
  const quick = await paletteCommand(t, "Reopen Editor With...", "With...");
  await step(t, "Reopen Editor With (editor list)", () => t.sleep(500), async () => (await quick.locator(".quick-input-list .monaco-list-row", { hasText: "Markdown OKF-Schema Studio" }).count()) > 0);
  await page.keyboard.type("Markdown OKF-Schema Studio", { delay: 30 });
  await t.sleep(600);
  await page.keyboard.press("Enter");
  try {
    await t.frameOf();
  } catch (error) {
    throw new Error(`layout step "Reopen Editor With Studio" gave no preview frame: ${error.message}`);
  }
  await t.sleep(1500);
  if ((await editorCount()) !== 1) throw new Error(`layout: expected one text editor beside Studio, found ${await editorCount()}`);
  const { lines: first } = await editorLines(page);
  if (first.length === 0) throw new Error("layout: the text editor shows no line");
  const rightmost = await page.evaluate(() => {
    const groups = [...document.querySelectorAll(".editor-group-container")].sort((a, b) => a.getBoundingClientRect().x - b.getBoundingClientRect().x);
    return groups.map((group) => ({ text: group.querySelectorAll(".monaco-editor .view-lines").length, tabs: group.querySelectorAll(".tab").length }));
  });
  if (rightmost.length !== 2 || rightmost[0].text !== 1 || rightmost[1].text !== 0) {
    throw new Error(`layout: the text editor must be in the left group and Studio in the right one: ${JSON.stringify(rightmost)}`);
  }

  // 3. The two groups each half the editor area, within a few pixels. "View: Reset Editor Group Sizes" runs once even
  // when they are already even, and the widths are measured again.
  const before = await groupWidths(page);
  t.record("groupWidthsBefore", before);
  await paletteCommand(t, "Reset Editor Group Sizes", "Reset Editor Group Sizes");
  await step(t, "Reset Editor Group Sizes (palette closed)", () => t.sleep(500), async () => !(await page.locator(".quick-input-widget").isVisible()));
  await t.sleep(800);
  const after = await groupWidths(page);
  t.record("groupWidthsAfter", after);
  const uneven = evenProblem(after);
  if (uneven) throw new Error(`layout: after "Reset Editor Group Sizes", ${uneven} (before it: ${JSON.stringify(before)})`);

  // 4. Studio in reading mode and in Cream.
  let state = null;
  for (let attempt = 0; attempt < 40 && state === null; attempt++) {
    state = await pageState(t);
    if (state === null) await t.sleep(250);
  }
  if (state === null) throw new Error("the preview frame never settled");
  if (state.mode === "on") {
    await state.frame.locator(EDIT_TOGGLE).first().click();
    for (let attempt = 0; attempt < 40 && state?.mode !== "off"; attempt++) {
      await t.sleep(250);
      state = (await pageState(t)) ?? state;
    }
  }
  t.record("readingMode", state.mode);
  if (state.mode !== "off") throw new Error(`Studio is not in reading mode (data-sphinx-preview-edit-mode is ${state.mode})`);
  if (state.theme !== "cream") throw new Error(`the page is not in the Cream theme (data-sphinx-preview-theme-mode is ${state.theme})`);

  // 5. Both drawings drawn, as saved: rendered, with a decoded picture, naming their files.
  const limit = Date.now() + 30000;
  let found = await readDrawings(t);
  while (!drawn(found) && Date.now() < limit) {
    await t.sleep(250);
    found = await readDrawings(t);
  }
  if (!drawn(found)) throw new Error(`the two drawings are not both drawn after 30 s: ${JSON.stringify(found)}`);

  // 6. The text editor at the top with every line of the document in view; the page at the top; no dirty tab.
  await toTop(await t.frameOf());
  await t.sleep(500);
  const { viewport, lines } = await editorLines(page);
  if (!viewport) throw new Error("the text editor has no viewport");
  const shown = norm(lines.map((line) => line.text).join(" "));
  if (shown !== norm(STAGE)) throw new Error(`the text editor does not show the whole document: it shows ${JSON.stringify(shown)}`);
  const clipped = lines.filter((line) => line.y < viewport.y - 0.5 || line.y + line.h > viewport.y + viewport.h + 0.5);
  if (clipped.length > 0) throw new Error(`the text editor is scrolled or too short: ${clipped.length} lines are out of its viewport ${rectText(viewport)}`);
  if (lines[0].text.trim() !== "# Design notes") throw new Error(`the text editor does not start at the top: its first line is ${JSON.stringify(lines[0].text)}`);
  const dirty = await page.locator(".tabs-container .tab.dirty").count();
  if (dirty !== 0) throw new Error(`${dirty} dirty tab(s) in the window`);

  // 7. The pointer parked in the blank page below the last caption, off every block: frame 0 shows no hover.
  const rects = await drawingRects(t);
  const [windowWidth, windowHeight] = await page.evaluate(() => [innerWidth, innerHeight]);
  const bottom = Math.max(...partsOf(rects.excalidraw).map((r) => r.y + r.h));
  await t.moveTo(windowWidth - 110, Math.min(bottom + 70, windowHeight - 50), 0.1);
  await t.sleep(800);
  t.record("setupDrawings", found);
}

/** The filmed action, at the times of clip.md: the zoom, mark 1, mark 2, the file saved again, mark 3, the zoom out. */
export async function run(t) {
  const { page } = t;
  const start = Date.now();
  const until = (seconds) => t.sleep(Math.max(0, start + seconds * 1000 - Date.now()));
  t.keyFrame("start");

  const before = await readDrawings(t);
  if (!drawn(before)) throw new Error(`the two drawings are not both drawn at the start: ${JSON.stringify(before)}`);
  t.record("drawioBefore", before.drawio.sig);
  t.record("excalidrawBefore", before.excalidraw.sig);

  // The rectangles, read before anything moves: the two directive lines, the two drawings, the whole content.
  const { lines } = await editorLines(page);
  const drawioLine = lines.find((line) => line.text.trim().startsWith("```{drawio}"));
  const excalidrawLine = lines.find((line) => line.text.trim().startsWith("```{excalidraw}"));
  if (!drawioLine || !excalidrawLine) throw new Error(`the text editor shows no directive line: ${JSON.stringify(lines.map((line) => line.text))}`);
  const rects = await drawingRects(t);
  // Mark 1 encloses both directive blocks whole: from the opening fence of {drawio} to the closing fence of {excalidraw},
  // each line measured by a Range over its text (not the .view-line box), so the right edge follows the longest line.
  const closingFence = lines.find((line) => line.y > excalidrawLine.y && line.text.trim() === "```");
  if (!closingFence) throw new Error(`the text editor shows no closing fence after the {excalidraw} line: ${JSON.stringify(lines.map((line) => line.text))}`);
  const directiveBlocks = lines.filter((line) => line.y >= drawioLine.y - 0.5 && line.y <= closingFence.y + 0.5);
  const mark1 = air(union(directiveBlocks), 8, 5);
  t.record("mark1Lines", directiveBlocks.map((line) => line.text));
  const mark2 = air(union([...partsOf(rects.drawio), ...partsOf(rects.excalidraw)]), 10, 8);
  const [windowWidth, windowHeight] = await page.evaluate(() => [innerWidth, innerHeight]);
  // One zoom across both panes at about 1x, so neither the left nor the right edge of the window is cropped: the Remotion
  // scale is min(2, width / rect.w, 0.86 * height / rect.h), and the rect is centred, then clamped to the window. A rect of
  // the window's full width (x 0) and 0.86 of its height (y 0) gives a scale of 1 and a translation of 0.
  const zoomRect = { x: 0, y: 0, w: windowWidth, h: 0.86 * windowHeight };
  const scale = Math.min(2, windowWidth / zoomRect.w, (0.86 * windowHeight) / zoomRect.h);
  t.record("zoom", { rect: zoomRect, scale: Math.round(scale * 1000) / 1000 });
  for (const [name, rect] of [["1", mark1], ["2", mark2]]) {
    if (!inside(rect, zoomRect)) throw new Error(`mark ${name} is outside the zoom: mark ${rectText(rect)}, zoom ${rectText(zoomRect)}`);
  }

  await until(0.6);
  t.zoom("both", zoomRect);

  await until(1.2);
  t.mark("1", mark1);
  await until(2.2);
  t.keyFrame("directives");
  await until(3.2);
  t.unmark("1");

  await until(3.4);
  t.mark("2", mark2);
  await until(4.4);
  t.keyFrame("drawn");
  await until(5.4);
  t.unmark("2");

  // The file is saved again: the saved version of flow.drawio replaces the file, as a save from draw.io would.
  await until(6.2);
  const writtenAt = Date.now();
  writeFileSync(join(t.workspace, "diagrams", "flow.drawio"), CHANGED);
  const deadline = writtenAt + 5000;
  let after = null;
  for (;;) {
    const found = await readDrawings(t);
    if (found?.drawio?.state === "rendered" && found.drawio.loaded && found.drawio.sig !== before.drawio.sig) {
      after = found;
      break;
    }
    if (Date.now() > deadline) break;
    await t.sleep(40);
  }
  const redrawMs = Date.now() - writtenAt;
  t.record("redrawMs", redrawMs);
  if (!after) {
    throw new Error(`the draw.io drawing was not drawn again within 5 s of the write (a finding against the feature): ${JSON.stringify(await readDrawings(t))}`);
  }
  t.record("drawioAfter", after.drawio.sig);
  t.record("excalidrawAfter", after.excalidraw?.sig ?? "");

  // Mark 3: the redrawn flow (its picture is wider than tall, with the new step in it).
  await until(7.6);
  t.record("mark3At", Math.round((Date.now() - start) / 10) / 100);
  const redrawn = await drawingRects(t);
  const mark3 = air(redrawn.drawio.image, 10, 8);
  if (!inside(mark3, zoomRect)) throw new Error(`mark 3 is outside the zoom: mark ${rectText(mark3)}, zoom ${rectText(zoomRect)}`);
  t.mark("3", mark3);
  await until(10.0);
  t.keyFrame("redrawn");
  await until(12.4);
  t.unmark("3");

  await until(13.2);
  t.unzoom("both");
  await until(14.0);
  t.record("marks", { 1: mark1, 2: mark2, 3: mark3 });
}

/**
 * On disk, the document is its stage file and flow.excalidraw is its stage file, byte for byte; flow.drawio is the saved
 * version. Both drawings are drawn at the end, the draw.io one with a new picture and the Excalidraw one unchanged.
 * A result that differs is a finding against the feature, never fixed here.
 */
export async function verify(t) {
  const problems = [];
  for (const [name, expected] of [["design-notes.md", STAGE], ["diagrams/flow.excalidraw", EXCALIDRAW], ["diagrams/flow.drawio", CHANGED]]) {
    if (t.workspaceFile(name) !== expected) problems.push(`${name} on disk is not what it should be`);
  }
  if (t.workspaceFile("diagrams/flow.drawio") === DRAWIO) problems.push("diagrams/flow.drawio on disk is still the stage version");
  let found = null;
  for (let attempt = 0; attempt < 12; attempt++) {
    found = await readDrawings(t);
    if (drawn(found)) break;
    await t.sleep(250);
  }
  if (!drawn(found)) problems.push(`the two drawings are not both drawn at the end: ${JSON.stringify(found)}`);
  else {
    const { drawioBefore, excalidrawBefore } = t.notes;
    if (found.drawio.sig === drawioBefore) problems.push("the draw.io drawing has the picture it had before the file was saved again");
    if (found.excalidraw.sig !== excalidrawBefore) problems.push("the Excalidraw drawing changed although its file did not");
  }
  if (typeof t.notes.redrawMs !== "number") problems.push("the take recorded no redraw time");
  if (problems.length > 0) throw new Error(problems.join("; "));
  return { redrawMs: t.notes.redrawMs, unchanged: ["design-notes.md", "diagrams/flow.excalidraw"], changed: ["diagrams/flow.drawio"] };
}
