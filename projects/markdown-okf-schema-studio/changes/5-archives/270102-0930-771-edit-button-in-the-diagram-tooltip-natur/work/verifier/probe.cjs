// Verifier probe of CR-771: the real page of the web host in Chromium, at a given root (base or head).
// usage: node probe.cjs <root> <label> <evidence dir>
const path = require("node:path");
const fs = require("node:fs");
const [root, label, out] = process.argv.slice(2);
process.env.STUDIO_REQUIRE_CHROMIUM = "1";
const host = require(path.join(root, "out/test/host-web/hostPage.js"));

const DOC = ["```mermaid", "flowchart LR", "  A[Request] --> B{Approved?}", "```", ""].join("\n");
const DOC2 = ["# Text", "", "```mermaid", "flowchart LR", "  A[Request] -->|sends| B[Review]", "```", ""].join("\n");
const INPUT = "[data-okf-diagram-text-field] input, [data-okf-diagram-text-field] textarea";
const EDIT = "button[data-okf-diagram-edit]";
const TOOLTIP = "[data-okf-diagram-tooltip]";
const COMMENT = 'button[data-okf-comment-create="element"]';

const settle = (f) => f.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(() => setTimeout(r, 120)))));

async function still(f) {
  await f.waitForFunction(() => {
    const i = document.querySelector(".myst-diagram img");
    return i && i.complete && i.naturalWidth > 0;
  }, undefined, { timeout: 30000 });
  await f.waitForFunction(() => !document.querySelector("[data-sphinx-preview-toolbar-hint], [data-sphinx-preview-toolbar-animating]"), undefined, { timeout: 30000 });
  let last = "", same = 0;
  for (let s = 0; s < 100 && same < 6; s += 1) {
    await f.waitForTimeout(100);
    const now = await f.evaluate(() => JSON.stringify(document.querySelector(".myst-diagram img")?.getBoundingClientRect()));
    same = now === last ? same + 1 : 0;
    last = now;
  }
}

/** The middle of what `selector` draws, measured on a laid out copy of the drawing. */
const middle = (f, selector) => f.evaluate((wanted) => {
  const image = document.querySelector(".myst-diagram img");
  const source = decodeURIComponent(image.src.slice(image.src.indexOf(",") + 1));
  const rootEl = new DOMParser().parseFromString(source, "image/svg+xml").documentElement;
  const fonts = rootEl.getAttribute("style") ?? "";
  const svg = document.importNode(rootEl, true);
  for (const s of svg.querySelectorAll("style, script")) s.remove();
  for (const s of [svg, ...svg.querySelectorAll("[style]")]) s.removeAttribute("style");
  svg.style.cssText = fonts;
  const box = image.getBoundingClientRect();
  const holder = document.body.appendChild(document.createElement("div"));
  holder.style.cssText = `position:fixed;left:${box.left}px;top:${box.top}px`;
  svg.setAttribute("width", String(box.width));
  svg.setAttribute("height", String(box.height));
  holder.attachShadow({ mode: "open" }).appendChild(svg);
  const r = svg.querySelector(wanted).getBoundingClientRect();
  holder.remove();
  return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
}, selector);

async function inPage(f, p) {
  const b = await (await f.frameElement()).boundingBox();
  return { x: b.x + p.x, y: b.y + p.y };
}
async function click(page, f, p, clickCount = 1) {
  const w = await inPage(f, p);
  await page.mouse.move(w.x, w.y);
  await settle(f);
  await page.mouse.down({ clickCount });
  await page.mouse.up({ clickCount });
  await settle(f);
}
const dbl = async (page, f, p) => { await click(page, f, p, 1); await click(page, f, p, 2); };
const count = (f, s) => f.locator(s).count();

async function withStudio(text, theme, run) {
  const browser = await host.launchHost({ skip: (m) => { throw new Error(m); }, diagnostic() {} }, ["--force-device-scale-factor=2"]);
  try {
    const { context, page } = await host.openHostPage(browser);
    const f = await host.startStudio(page, { text, mode: "readwrite", theme, files: { "doc.md": text } });
    await settle(f);
    await still(f);
    // The page theme, whatever the host says.
    for (let turn = 0; turn < 4; turn += 1) {
      const dark = await f.evaluate(() => {
        const c = getComputedStyle(document.body).backgroundColor.match(/[\d.]+/g).map(Number);
        return (c[3] === undefined || c[3] > 0) && c[0] + c[1] + c[2] < 384;
      });
      if (dark === (theme === "dark")) break;
      await f.dispatchEvent("[data-sphinx-preview-theme-toggle]", "click");
      await page.waitForTimeout(800);
      await still(f);
    }
    await run(page, f);
    await context.close();
  } finally {
    await browser.close();
  }
}

const B = 'g.node[data-id="B"]';

/** One crop, the same for the tooltip and the field: the drawing and the room above it for the tooltip. */
async function shot(page, f, name) {
  const r = await f.evaluate(() => {
    const i = document.querySelector(".myst-diagram img").getBoundingClientRect();
    return { left: i.left, top: i.top, right: i.right, bottom: i.bottom, w: innerWidth, h: innerHeight };
  });
  const x = Math.max(0, r.left - 20), y = Math.max(0, r.top - 60);
  const corner = await inPage(f, { x, y });
  await page.screenshot({
    path: path.join(out, name),
    clip: { x: corner.x, y: corner.y, width: Math.min(r.w, r.right + 160) - x, height: Math.min(r.h, r.bottom + 100) - y },
  });
}

async function pictures() {
  for (const theme of ["light", "dark"]) {
    await withStudio(DOC, theme, async (page, f) => {
      const p = await middle(f, B);
      await click(page, f, p);
      console.log(label, theme, "click: comment", await count(f, COMMENT), "edit", await count(f, EDIT),
        "tooltip text", JSON.stringify(await count(f, TOOLTIP) ? await f.innerText(TOOLTIP) : ""));
      await shot(page, f, `${label}-tooltip-${theme}.png`);
      await f.press("body", "Escape");
      await page.waitForTimeout(700);
      await dbl(page, f, p);
      console.log(label, theme, "double-click: field", await count(f, INPUT));
      await f.press(INPUT, "End");
      await page.mouse.move(2, 690);
      await settle(f);
      await shot(page, f, `${label}-edit-${theme}.png`);
    });
  }
}

/** C6: the outcome of each key and press, and the written source: run on the base and on the head, then compared. */
async function outcomes() {
  const result = {};
  await withStudio(DOC, "light", async (page, f) => {
    const changes = async () => (await host.appState(page)).changes;
    const open = async () => {
      await page.waitForTimeout(700);
      await still(f);
      await dbl(page, f, await middle(f, B));
      if (await count(f, INPUT) !== 1) throw new Error("no field");
    };
    const record = async (name) => {
      await settle(f);
      await page.waitForTimeout(700);
      const all = await changes();
      result[name] = { field: await count(f, INPUT), writes: all.length, last: all.at(-1) ?? null };
      if (await count(f, INPUT)) await f.press(INPUT, "Escape");
    };
    await open(); await f.fill(INPUT, "Escaped"); await f.press(INPUT, "Escape"); await record("escape");
    await open(); await f.fill(INPUT, "Outside"); await page.mouse.click(5, 600); await record("press outside");
    await open(); await f.fill(INPUT, ""); await f.press(INPUT, "Enter"); await record("empty + Enter");
    await open(); await f.fill(INPUT, "Composing");
    await f.evaluate((s) => document.querySelector(s).dispatchEvent(new KeyboardEvent("keydown", { key: "Enter", isComposing: true, bubbles: true, cancelable: true })), INPUT);
    await record("Enter in composition");
    await open();
    result.maxlength = await f.locator(INPUT).getAttribute("maxlength");
    await f.fill(INPUT, "");
    await f.evaluate((s) => {
      const data = new DataTransfer();
      data.setData("text/plain", "one\r\ntwo\n");
      const el = document.querySelector(s);
      // As a user's paste: the native default follows when no listener cancels it.
      if (el.dispatchEvent(new ClipboardEvent("paste", { clipboardData: data, bubbles: true, cancelable: true }))) document.execCommand("insertText", false, "one two");
    }, INPUT);
    result.pasted = await f.inputValue(INPUT);
    await f.press(INPUT, "Escape");
    await open(); await f.fill(INPUT, "With<br/>break"); result.brShown = await f.inputValue(INPUT); await f.press(INPUT, "Enter"); await record("br + Enter");
    await open(); result.brReopened = await f.inputValue(INPUT); await f.press(INPUT, "Enter"); await record("br reopened, Enter unchanged");
    await open(); await f.fill(INPUT, "Shifted"); await f.press(INPUT, "Shift+Enter"); await record("Shift+Enter");
    await open(); await f.fill(INPUT, "Saved"); await f.press(INPUT, "Enter"); await record("Enter");
  });
  fs.writeFileSync(path.join(out, "..", `outcomes-${label}.json`), JSON.stringify(result, null, 1));
  console.log(label, "outcomes written", Object.keys(result).length);
}

/** C2: no tooltip with comments hidden; the double-click still opens the field. */
async function hidden() {
  await withStudio(DOC, "light", async (page, f) => {
    await f.dispatchEvent("[data-sphinx-preview-comments-toggle]", "click");
    await page.waitForTimeout(700);
    await still(f);
    const p = await middle(f, B);
    await click(page, f, p);
    console.log("comments hidden: tooltip", await count(f, TOOLTIP), "edit", await count(f, EDIT));
    await page.waitForTimeout(700);
    await dbl(page, f, p);
    console.log("comments hidden: double-click field", await count(f, INPUT));
  });
}

/** The steps of the real VS Code scenario that failed (C7): edit the arrow, then the right box through Edit. */
async function replica() {
  await withStudio(DOC2, "light", async (page, f) => {
    const image = async () => f.locator(".myst-diagram img").boundingBox();
    let box = await image();
    await page.mouse.dblclick(box.x + box.width * 0.5, box.y + box.height / 2);
    await settle(f);
    await page.keyboard.type("replies");
    await page.keyboard.press("Enter");
    await page.waitForTimeout(1500);
    await still(f);
    box = await image();
    await page.mouse.click(box.x + box.width * 0.85, box.y + box.height / 2);
    await f.waitForSelector(EDIT);
    const button = await f.locator(EDIT).boundingBox();
    await page.mouse.click(button.x + button.width / 2, button.y + button.height / 2);
    await settle(f);
    console.log("replica of C7 in Chromium: field", await count(f, INPUT), "focused",
      await f.evaluate((s) => document.activeElement?.matches(s) === true, INPUT));
  });
}

(async () => {
  fs.mkdirSync(out, { recursive: true });
  await pictures();
  await outcomes();
  if (label === "after") { await hidden(); await replica(); }
  process.exit(0);
})().catch((e) => { console.error(e); process.exit(1); });
