// usage: node drive.mjs <worktree> <run dir> <port> <label> <evidence dir> <theme tag>
// The real flow on fm.md: edit mode, click a value cell, type, Enter, save; print the file diff.
import { createRequire } from "node:module";
import fs from "node:fs";

const [w, run, port, label, out, tag] = process.argv.slice(2);
const { chromium } = createRequire(`${w}/package.json`)("playwright-core");
const browser = await chromium.connectOverCDP(`http://127.0.0.1:${port}`);
let page;
for (let i = 0; i < 60 && !page; i += 1) {
  page = browser.contexts()[0].pages().find((p) => p.url().includes("workbench"));
  if (!page) await new Promise((r) => setTimeout(r, 500));
}
const sleep = (ms) => page.waitForTimeout(ms);
const file = `${run}/ws/fm.md`;
const read = () => fs.readFileSync(file, "utf8");
const original = read();
let previous = original;
const diff = (step) => {
  const now = read();
  const a = previous.split("\n"); const b = now.split("\n");
  let s = 0; while (s < a.length && s < b.length && a[s] === b[s]) s += 1;
  let e = 0; while (e < a.length - s && e < b.length - s && a[a.length - 1 - e] === b[b.length - 1 - e]) e += 1;
  console.log(step, "| file -", JSON.stringify(a.slice(s, a.length - e)), "+", JSON.stringify(b.slice(s, b.length - e)));
  previous = now;
};
await page.setViewportSize?.({ width: 1300, height: 900 }).catch(() => {});
await page.locator(".explorer-folders-view .monaco-list-row", { hasText: "fm.md" }).first().dblclick({ timeout: 60000 });

async function studio() {
  const end = Date.now() + 60000;
  while (Date.now() < end) {
    for (const frame of page.frames()) {
      try { if (await frame.$('tr[data-okf-field="title"]')) return frame; } catch { /* detached */ }
    }
    await sleep(300);
  }
  throw new Error("no studio frame");
}
let f = await studio();
await sleep(2500);
await f.getByRole("button", { name: "Toggle edit mode" }).click();
await sleep(1500);

const shot = async (name) => {
  await page.locator("iframe.webview:visible").first().screenshot({ path: `${out}/${label}-${tag}-${name}.png` });
};
const editorInfo = async () => {
  f = await studio();
  return f.evaluate(() => {
    const root = document.querySelector("[data-okf-frontmatter-editor]");
    if (!root) return null;
    const controls = [...root.querySelectorAll("textarea, input, select")];
    const first = controls[0];
    return { controls: controls.length, tag: first?.tagName, value: first?.value,
      textValue: first?.hasAttribute("data-okf-text-value") || root.hasAttribute("data-okf-text-value"),
      title: first?.title, label: first?.getAttribute("aria-label") };
  });
};
const openEditor = async (field) => {
  f = await studio();
  await f.locator(`tr[data-okf-field="${field}"] [data-okf-edit-cell="value"]`).click();
  await sleep(900);
  console.log(field, "editor", JSON.stringify(await editorInfo()));
};
const replaceText = async (text) => {
  await page.keyboard.press("Control+a");
  await page.keyboard.type(text, { delay: 15 });
  await sleep(300);
};
const save = async () => { await page.keyboard.press("Control+s"); await sleep(2500); };

await shot("0-table-before-edit");
for (const [index, [field, text]] of [["title", "Fix for bug #12"], ["summary", "Step 1: install"],
  ["owner", "[draft] Ann"], ["version", "2.0"]].entries()) {
  await openEditor(field);
  await replaceText(text);
  if (index === 0) await shot("1-title-editor");
  await page.keyboard.press("Enter");
  await sleep(2000);
  console.log(field, "typed", JSON.stringify(text), "| editor still open after Enter:", (await editorInfo()) !== null);
  await save();
  diff(`${field} after Enter and Ctrl+S`);
}
await f.locator("h1").first().click().catch(() => {});
await sleep(1500);
await save();
diff("after a click outside");
await page.keyboard.press("Escape");
await sleep(800);
await page.mouse.move(5, 5);
await sleep(1200);
await shot("2-table-saved");
fs.writeFileSync(`${out}/${label}-${tag}-file.diff.txt`,
  `--- fm.md as opened\n${original}\n--- fm.md after the four edits\n${read()}`);

for (const field of ["meta", "tags", "count", "note"]) {
  await openEditor(field);
  if (field === "meta") await shot("3-object-editor");
  if (field === "tags") await shot("4-array-editor");
  await page.keyboard.press("Escape");
  await sleep(900);
}
await save();
diff("after opening and escaping meta, tags, count, note");

if (label === "after") {
  await openEditor("version");
  await page.keyboard.press("Enter");
  await sleep(1500); await save();
  diff("version opened and Enter with no change");

  await openEditor("title");
  await replaceText("Ctrl S #1");
  await save();
  diff("title typed, Ctrl+S with no Enter");
  await page.keyboard.press("Escape");
  await sleep(1000);

  await openEditor("summary");
  await replaceText("blur: #2");
  f = await studio();
  await f.locator("h1").first().click();
  await sleep(2000); await save();
  diff("summary typed, then a click outside");

  await openEditor("owner");
  await replaceText("line one");
  await page.keyboard.press("Shift+Enter");
  await page.keyboard.type("line #two");
  await page.keyboard.press("Control+Enter");
  await sleep(2000); await save();
  diff("owner two lines with Shift+Enter, Ctrl+Enter");

  await openEditor("note");
  await replaceText("Step 1: install");
  await page.keyboard.press("Control+Enter");
  await sleep(2000); await save();
  diff("empty value note, known gap");
}
await browser.close();
process.exit(0);
