// CR-734 verifier probe: the real web host page bundle and built-in engine of the checkout ROOT.
// usage: node --import file:///ROOT/scripts/register-myst-patches.mjs probe.cjs ROOT before|after OUTDIR [themes]
// The dark run turns the preview dark with its toolbar button: the host theme alone leaves the preview cream.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const [, , root, side, out, themes = "light,dark"] = process.argv;
const use = (name) => require(path.join(root, "out/test", name));
const { launchHost, openHostPage, startStudio, appState } = use("host-web/hostPage.js");
const P = use("page/diagramPickPage.js");
const D = use("page/plantUmlDrawnPage.js");

const BODY = ["package Front {", "  [Web]", "}", "[Web] --> [Api] : calls"];
const PUML = ["' The parts of the preview", "skinparam shadowing false", "", "@startuml", ...BODY, "@enduml", ""].join("\n");
const TEXT = ["# Review", "", "## Written in the document", "", "```plantuml", "@startuml", ...BODY, "@enduml", "```", "",
  "## Kept in parts.puml", "", "```{uml} parts.puml", "```", "", "A closing paragraph.", ""].join("\n");
const BOXPART = D.node("Api");
const ARROW = D.arrow("calls");
const note = (...all) => console.log(`[${side}]`, ...all);

async function run(theme) {
  const browser = await launchHost({ skip: (why) => { throw new Error(why); } });
  try {
    const { page } = await openHostPage(browser);
    await page.setViewportSize({ width: 1000, height: 900 });
    await page.evaluate(() => { document.querySelector("#studio").style.height = "880px"; });
    const frame = await startStudio(page, { text: TEXT, mode: "readwrite", theme, files: { "doc.md": TEXT, "parts.puml": PUML } });
    await frame.waitForFunction(() => Array.from(document.querySelectorAll(".myst-diagram img"))
      .filter((image) => image.complete && image.naturalWidth > 0).length === 2, undefined, { timeout: 120000 });
    await frame.waitForTimeout(1500);
    if (theme === "dark") {
      for (let step = 0; step < 4 && await frame.getAttribute("html", "data-sphinx-preview-theme-mode") !== "dark"; step += 1) {
        await frame.dispatchEvent("[data-sphinx-preview-theme-toggle]", "click");
      }
      await frame.waitForTimeout(4000);
    }
    note(theme, "preview theme mode", await frame.getAttribute("html", "data-sphinx-preview-theme-mode"));
    const shoot = async (name) => {
      await frame.evaluate(() => window.scrollTo(0, 0));
      await P.settle(frame);
      await (await frame.frameElement()).screenshot({ path: path.join(out, `${side}-${theme}-${name}.png`) });
    };
    const at = async (rank, part) => {
      await frame.evaluate(() => window.scrollTo(0, 0));
      await P.settle(frame);
      return D.measure(frame, rank, part);
    };
    const state = async (rank, part, name) => {
      const point = (await at(rank, part)).middle;
      await P.hover(page, frame, point);
      const hovered = await P.count(frame, P.HOVER);
      const kind = hovered ? await frame.getAttribute(P.HOVER, "data-okf-comment-pick-outline") : null;
      await shoot(`${name}-hover`);
      const opened = (await appState(page)).opens.length;
      await P.click(page, frame, point);
      await frame.waitForTimeout(300);
      const offered = await P.count(frame, P.COMMENT);
      await shoot(`${name}-click`);
      const opens = (await appState(page)).opens.length - opened;
      note(theme, name, `outline=${hovered} kind=${kind} CommentButton=${offered} fileOpened=${opens}`);
      await frame.press("body", "Escape");
      await P.settle(frame);
      return { hovered, offered, opens };
    };

    if (side === "before") {
      for (const [part, name] of [[BOXPART, "file-box"], [ARROW, "file-arrow"]]) {
        const got = await state(1, part, name);
        assert.deepEqual([got.hovered, got.offered, got.opens], [0, 0, 1], `base ${name}`);
      }
      const control = await state(0, BOXPART, "written-box");
      assert.deepEqual([control.hovered, control.offered], [1, 1], "control: the written diagram offers on the base");
      return;
    }

    for (const [part, name] of [[BOXPART, "file-box"], [ARROW, "file-arrow"], [BOXPART, "written-box"], [ARROW, "written-arrow"]]) {
      const got = await state(name.startsWith("file") ? 1 : 0, part, name);
      assert.deepEqual([got.hovered, got.offered, got.opens], [1, 1, 0], name);
    }

    const ids = new Set();
    let changes = 0;
    const made = [];
    for (const [rank, part, quote, way] of [[1, BOXPART, "Api", "button"], [1, ARROW, ": calls", "shortcut"],
      [0, BOXPART, "Api", "button"], [0, ARROW, ": calls", "button"]]) {
      changes += 1;
      const id = await P.comment(page, frame, await at(rank, part), way, quote, changes, ids);
      made.push([id, rank, part, quote]);
    }
    const document_ = await P.changed(page, frame, changes);
    for (const line of document_.split("\n").filter((one) => one.startsWith("<target") || one.startsWith(": "))) note(theme, "stored", line);
    await P.hover(page, frame, { x: 5, y: 5 });
    for (const [id, rank, part, quote] of made) {
      const drawn = await at(rank, part);
      await P.stands(frame, P.highlight(id), drawn, `highlight ${rank} ${quote}`);
    }
    note(theme, `highlights=${await P.count(frame, "[data-okf-comment-element]")} each standing on its element`);
    await shoot("highlighted");
    await P.click(page, frame, (await at(1, BOXPART)).middle);
    await P.opens(frame, "On Api");
    const app = await appState(page);
    const bytes = await page.evaluate(() => window.__app.files["parts.puml"]);
    note(theme, `filesOpened=${app.opens.length} documentChanges=${app.changes.length} pumlUnchanged=${bytes === PUML}`);
    assert.equal(bytes, PUML);
    assert.equal(app.opens.length, 0);
    const image = await at(1, { selector: "g.entity" });
    const corner = await frame.evaluate(() => {
      const box = document.querySelectorAll(".myst-diagram img")[1].getBoundingClientRect();
      return { x: box.left + 2, y: box.top + 2 };
    });
    await P.click(page, frame, corner);
    await frame.waitForTimeout(300);
    note(theme, `click beside every element: filesOpened=${(await appState(page)).opens.length}`, JSON.stringify((await appState(page)).opens[0]));
    assert.ok(image);
  } finally {
    await browser.close();
  }
}

(async () => {
  fs.mkdirSync(out, { recursive: true });
  for (const theme of themes.split(",")) await run(theme);
  note("done");
  process.exit(0);
})().catch((error) => { console.error(error); process.exit(1); });
