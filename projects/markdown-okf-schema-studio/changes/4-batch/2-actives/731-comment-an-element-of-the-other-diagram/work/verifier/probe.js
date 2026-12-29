// CR-731 Verifier's probe: the real session and the real page (web host) in headless Chromium.
// Run: node probe.js <light|dark> [dump]
"use strict";
process.env.STUDIO_REQUIRE_CHROMIUM = "1";
const WT = process.env.PROBE_WT || "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-731";
const path = require("node:path");
const fs = require("node:fs");
const { launchHost, openHostPage, startStudio, appState } = require(`${WT}/out/test/host-web/hostPage.js`);
const { test } = require("node:test");

const THEME = process.argv[2] || "light";
const DUMP = process.argv[3] === "dump";
const EVIDENCE = path.join(__dirname, "evidence");

const DIAGRAMS = {
  flowchart: ["flowchart LR", "  A[Draft] -->|send| B[Review]", "  subgraph G [Team]", "    C[Done]", "  end", "  B --> C"],
  sequence: ["sequenceDiagram", "  title Order flow", "  box Aqua Team", "    participant A as Alice", "    actor B as Bob", "  end",
    "  box transparent", "    participant C", "  end", "  participant D", "  A->>B: Hello", "  B->>B: Think", "  alt ok",
    "    C->>D: Ship it", "  end", "  activate D", "  Note over D: a note", "  D-->>E: Bye", "  deactivate D"],
  class: ["classDiagram", "  namespace Shapes {", "    class Square[\"A square\"]", "    class Circle", "  }",
    "  class Animal {", "    +int age", "    +bark()", "  }", "  Square --> Circle : turns into", "  Animal \"1\" <|-- \"*\" Dog",
    "  bar ()-- Square", "  note for Circle \"round\""],
  state: ["stateDiagram-v2", "  [*] --> Idle", "  state \"Long name\" as L", "  W : Waiting for a reply", "  state Working {",
    "    Busy --> Waiting : wait", "    --", "    Other", "  }", "  Idle --> Working : start", "  Idle --> W", "  W --> L",
    "  state Pick <<choice>>", "  Idle --> Pick", "  state Split <<fork>>", "  Pick --> Split", "  state Meet <<join>>",
    "  Split --> Meet", "  Meet --> [*]", "  note right of L : hi"],
  er: ["erDiagram", "  subgraph G1 [\"Sales\"]", "    CUSTOMER", "    ORDER {", "      string id PK", "    }", "  end",
    "  p[Person]", "  CUSTOMER ||--o{ ORDER : places", "  ORDER }o..|| p : \"\""],
};
const KEYS = Object.keys(DIAGRAMS);
const fenced = (key) => ["```mermaid", ...DIAGRAMS[key], "```"].join("\n");
const DOCUMENT = ["# Review", "", ...KEYS.flatMap((key) => [`## ${key}`, "", fenced(key), ""]), "A closing paragraph.", ""].join("\n");

const HOVER = "[data-okf-comment-pick-outline][data-okf-comment-pick-state=\"hover\"]";
const PICKED = "[data-okf-comment-pick-outline][data-okf-comment-pick-state=\"picked\"]";
const ANY_OUTLINE = "[data-okf-comment-pick-outline]";
const COMMENT = "button[data-okf-comment-create=\"element\"]";
const BOX = "[data-okf-comment-compose]";
const HIGHLIGHT = "[data-okf-comment-element]";

const settle = (frame) => frame.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(() => setTimeout(r, 90)))));
const out = (...a) => console.log(...a);

/** Rects (viewport of the frame) of what `selector` matches in the SVG of picture `rank`, laid over the picture. */
async function rects(frame, rank, selector) {
  return frame.evaluate(({ at, wanted }) => {
    const image = document.querySelectorAll(".myst-diagram img")[at];
    const source = decodeURIComponent(image.src.slice(image.src.indexOf(",") + 1));
    const root = new DOMParser().parseFromString(source, "image/svg+xml").documentElement;
    const fonts = root.getAttribute("style") || "";
    const svg = document.importNode(root, true);
    for (const s of Array.from(svg.querySelectorAll("style, script"))) s.remove();
    for (const s of [svg, ...Array.from(svg.querySelectorAll("[style]"))]) s.removeAttribute("style");
    svg.style.cssText = fonts;
    const box = image.getBoundingClientRect();
    const host = document.body.appendChild(document.createElement("div"));
    host.style.cssText = `position:fixed;left:${box.left}px;top:${box.top}px`;
    svg.setAttribute("width", String(box.width));
    svg.setAttribute("height", String(box.height));
    host.attachShadow({ mode: "open" }).appendChild(svg);
    const found = [...svg.querySelectorAll(wanted)].map((node) => {
      const r = node.getBoundingClientRect();
      let mid = { x: r.left + r.width / 2, y: r.top + r.height / 2 };
      if (node.getTotalLength && node.tagName !== "rect") {
        const p = node.getPointAtLength(node.getTotalLength() / 2).matrixTransform(node.getScreenCTM());
        mid = { x: p.x, y: p.y };
      }
      return { left: r.left, top: r.top, width: r.width, height: r.height, mid };
    }).filter((r) => r.width > 0 || r.height > 0);
    host.remove();
    return found;
  }, { at: rank, wanted: selector });
}

/** Brings the point of the part into the window, and returns the part. */
async function drawn(frame, rank, selector, index = 0, where = "mid") {
  await frame.evaluate((at) => document.querySelectorAll(".myst-diagram img")[at].scrollIntoView({ block: "center" }), rank);
  await settle(frame);
  const pick = async () => {
    const all = await rects(frame, rank, selector);
    if (all.length <= index) return undefined;
    const r = all[index];
    r.point = where === "corner" ? { x: r.left + 3, y: r.top + 3 } : where === "titleGap" ? { x: r.left + 8, y: r.top + r.height - 4 } : r.mid;
    return r;
  };
  let r = await pick();
  if (!r) return undefined;
  const outside = await frame.evaluate((y) => y < 90 || y > window.innerHeight - 60, r.point.y);
  if (outside) {
    await frame.evaluate((y) => window.scrollBy(0, y - window.innerHeight / 2), r.point.y);
    await settle(frame);
    r = await pick();
  }
  return r;
}

async function move(page, frame, point) {
  const box = await (await frame.frameElement()).boundingBox();
  await page.mouse.move(box.x + point.x, box.y + point.y);
  await settle(frame);
}
async function click(page, frame, point) {
  await move(page, frame, point);
  await page.mouse.down();
  await page.mouse.up();
  await settle(frame);
}
async function escape(frame) {
  await frame.press("body", "Escape");
  await settle(frame);
}
const rectsOf = (frame, selector) => frame.evaluate((w) => [...document.querySelectorAll(w)].map((e) => {
  const r = e.getBoundingClientRect();
  return { kind: e.getAttribute("data-okf-comment-pick-outline") || "", thread: e.getAttribute("data-okf-comment-thread") || "",
    left: Math.round(r.left), top: Math.round(r.top), width: Math.round(r.width), height: Math.round(r.height) };
}), selector);

async function changed(page, frame, n) {
  for (let i = 0; i < 120; i += 1) {
    const heard = (await appState(page)).changes;
    if (heard.length >= n) { await settle(frame); return heard[heard.length - 1]; }
    await frame.waitForTimeout(100);
  }
  throw new Error(`no change ${n}`);
}

/** The document without the lines the comments added. */
function withoutComments(text) {
  return text.replace(/<!--\s*COMMENT:t_\w+:(?:start|end)\s*-->\n\n?/g, "")
    .replace(/\n*<!--\s*okf:?comments?[\s\S]*$/i, "\n")
    .replace(/\n*::::?\{comment-thread\}[\s\S]*$/i, "\n");
}
const fences = (text) => [...text.matchAll(/```mermaid\n[\s\S]*?\n```/g)].map((m) => m[0]);

async function withStudio(t, text, files, diagrams, theme, run) {
  const browser = await launchHost(t);
  try {
    const { context, page } = await openHostPage(browser);
    await page.setViewportSize({ width: 1000, height: 960 });
    await page.evaluate(() => { document.querySelector("#studio").style.height = "940px"; });
    const frame = await startStudio(page, { text, mode: "readwrite", theme, userName: "Marie Dubois", files: { "doc.md": text, ...files } });
    await frame.waitForFunction((w) => Array.from(document.querySelectorAll(".myst-diagram img"))
      .filter((i) => i.complete && i.naturalWidth > 0).length === w, diagrams, { timeout: 90000 });
    let last = "", same = 0;
    for (let i = 0; i < 120 && same < 5; i += 1) {
      await frame.waitForTimeout(120);
      const now = await frame.evaluate(() => JSON.stringify(Array.from(document.querySelectorAll(".myst-diagram img"), (e) => e.getBoundingClientRect())));
      same = now === last ? same + 1 : 0;
      last = now;
    }
    await run(page, frame);
    await context.close();
  } finally {
    await browser.close();
  }
}

const g = (id) => `[data-id="${id}"]`;
const arrowSel = (id) => `g.edge${g(id)} > path:not(.marker), g.transition${g(id)} > path:not(.marker), g.message${g(id)} > .messageLine0, g.message${g(id)} > .messageLine1`;
const nodeSel = (id) => `g.node${g(id)}, g.participant > g.actor-top${g(id)}`;
const groupSel = (id) => `g.cluster${g(id)}, g.statediagram-cluster${g(id)}, g.box${g(id)}`;

/** [diagram, label, expected kind, selector, where] : commented and saved. */
const COMMENTED = [
  ["flowchart", "box B", "box", "g.node[data-id=\"B\"]"],
  ["flowchart", "arrow send", "arrow", "g.edgeLabel", "mid"],
  ["flowchart", "group G", "subgraph", "g.cluster[data-id=\"G\"]", "corner"],
  ["sequence", "box A (alias)", "box", nodeSel("A")],
  ["sequence", "box B actor, lower drawing", "box", "g.participant > g.actor-bottom[data-id=\"B\"]"],
  ["sequence", "box E (only named by a message)", "box", nodeSel("E")],
  ["sequence", "arrow A>B labelled", "arrow", arrowSel("m:A>B")],
  ["sequence", "arrow to oneself B>B", "arrow", arrowSel("m:B>B")],
  ["sequence", "arrow inside alt C>D", "arrow", arrowSel("m:C>D")],
  ["sequence", "group box Team", "subgraph", groupSel("box:1"), "corner"],
  ["class", "box Square (bracket label)", "box", nodeSel("Square")],
  ["class", "box Animal picked on a member", "box", "g.node[data-id=\"Animal\"] .members-group"],
  ["class", "arrow Square>Circle", "arrow", arrowSel("id_Square_Circle_1")],
  ["class", "arrow without label Animal<|--Dog", "arrow", arrowSel("id_Animal_Dog_2")],
  ["class", "arrow interface link", "arrow", "g.edge[data-id$=\"_Square_3\"] > path:not(.marker)"],
  ["class", "group namespace Shapes", "subgraph", groupSel("Shapes"), "corner"],
  ["state", "box Idle (no text)", "box", nodeSel("Idle")],
  ["state", "box W (description)", "box", nodeSel("W")],
  ["state", "box L (state as)", "box", nodeSel("L")],
  ["state", "arrow Busy>Waiting", "arrow", "g.transition[data-id=\"edge1\"] > path:not(.marker), g.transition[data-id=\"edge2\"] > path:not(.marker)"],
  ["state", "arrow [*]>Idle", "arrow", arrowSel("edge0")],
  ["state", "group Working", "subgraph", groupSel("Working"), "corner"],
  ["er", "box CUSTOMER", "box", nodeSel("CUSTOMER")],
  ["er", "box ORDER picked on an attribute", "box", "g.node[data-id=\"ORDER\"] g.attribute-name, g.node[data-id=\"ORDER\"] .attribute-name"],
  ["er", "box p (alias)", "box", "g.node[data-id=\"p\"]"],
  ["er", "arrow places", "arrow", "g.edge[data-id=\"id_CUSTOMER_ORDER_0\"] > path:not(.marker)"],
  ["er", "arrow empty label ORDER-p", "arrow", "g.edge[data-id=\"id_ORDER_p_1\"] > path:not(.marker)"],
  ["er", "group G1", "subgraph", groupSel("G1"), "corner"],
];

/** [diagram, label, selector, where, index] : what "Never an element" names. */
const NEVER = [
  ["sequence", "note", "g[data-et=\"note\"] rect, rect.note"],
  ["sequence", "alt frame border", "line.loopLine", "mid", 0],
  ["sequence", "alt title tab", "polygon.labelBox"],
  ["sequence", "activation bar", "rect.activation0, rect.activation1, rect.activation2"],
  ["sequence", "lifeline of D (between messages)", "g.participant[data-id=\"D\"] line.actor-line", "nearEnd"],
  ["sequence", "title", "text:not([class])", "mid", 0],
  ["sequence", "box without colour or title (transparent)", "g.box[data-id=\"box:2\"] rect", "corner"],
  ["class", "note", "g.node.note"],
  ["class", "note link", "g.edge[data-id^=\"edgeNote\"] > path:not(.marker), path[data-id^=\"edgeNote\"]"],
  ["class", "interface circle", "g.node.interface"],
  ["state", "start point", "g.node[data-id=\"root_start\"]"],
  ["state", "end point", "g.node[data-id=\"root_end\"]"],
  ["state", "choice point", "g.node[data-id=\"Pick\"]"],
  ["state", "fork bar", "g.node[data-id=\"Split\"]"],
  ["state", "join bar", "g.node[data-id=\"Meet\"]"],
  ["state", "note", "g.node.statediagram-note"],
  ["state", "note link", "g.transition.note-edge > path:not(.marker)"],
  ["state", "concurrent region", "g.statediagram-cluster.statediagram-state g.divider rect, g.statediagram-cluster[data-id*=\":region\"] rect, g.divider rect", "corner"],
];

module.exports = { DIAGRAMS, KEYS, DOCUMENT, HOVER, PICKED, ANY_OUTLINE, COMMENT, BOX, HIGHLIGHT, settle, rects, drawn, move, click, escape, rectsOf, changed, withStudio, nodeSel, arrowSel, groupSel, fences };
if (require.main === module) test(`probe ${THEME}`, { timeout: 900000 }, async (t) => {
  fs.mkdirSync(EVIDENCE, { recursive: true });
  await withStudio(t, DOCUMENT, {}, KEYS.length, THEME, async (page, frame) => {
    out("render states:", await frame.evaluate(() => Array.from(document.querySelectorAll(".myst-mermaid-diagram"), (e) => e.getAttribute("data-render-state")).join(" ")));
    if (DUMP) {
      for (const [rank, key] of KEYS.entries()) {
        out(`== ${key}`, await frame.evaluate((at) => {
          const image = document.querySelectorAll(".myst-diagram img")[at];
          const svg = new DOMParser().parseFromString(decodeURIComponent(image.src.slice(image.src.indexOf(",") + 1)), "image/svg+xml");
          return [...svg.querySelectorAll("[data-id]")].map((e) => `${e.tagName}.${(e.getAttribute("class") || "").replace(/ /g, ".")}=${e.getAttribute("data-id")}`).join("\n")
            + `\nclasses: ${[...new Set([...svg.querySelectorAll("[class]")].map((e) => `${e.tagName}.${e.getAttribute("class")}`))].join(" | ")}`;
        }, rank));
      }
      return;
    }

    // 1. Never an element: before any thread exists, so that nothing hides the click.
    out("\n## NEVER AN ELEMENT");
    for (const [key, label, selector, where = "mid", index = 0] of NEVER) {
      const rank = KEYS.indexOf(key);
      let part = await drawn(frame, rank, selector, index, where === "nearEnd" ? "mid" : where);
      if (!part) { out(`${key} | ${label} | NOT DRAWN (selector ${selector})`); continue; }
      if (where === "nearEnd") part.point = { x: part.mid.x, y: part.top + part.height * 0.12 };
      await move(page, frame, part.point);
      const hover = await rectsOf(frame, HOVER);
      await click(page, frame, part.point);
      const picked = await rectsOf(frame, PICKED);
      let quote = "";
      if (await frame.locator(COMMENT).count()) {
        await frame.click(COMMENT);
        await frame.waitForSelector(BOX, { timeout: 10000 });
        quote = (await frame.innerText(BOX)).replace(/\s+/g, " ").slice(0, 120);
        await escape(frame);
        if (await frame.locator(BOX).count()) await frame.locator(`${BOX} button`, { hasText: "Cancel" }).click();
      }
      out(`${key} | ${label} | probe ${Math.round(part.left)},${Math.round(part.top)} ${Math.round(part.width)}x${Math.round(part.height)} | hover ${JSON.stringify(hover)} | picked ${JSON.stringify(picked)} | box ${JSON.stringify(quote)}`);
      await escape(frame);
      await move(page, frame, { x: 5, y: 5 });
    }

    // 2. Every type x element: hover, click, Comment, save, highlight.
    out("\n## COMMENTED");
    let n = 0;
    const seen = new Set();
    let text = DOCUMENT;
    for (const [key, label, kind, selector, where = "mid"] of COMMENTED) {
      const rank = KEYS.indexOf(key);
      const part = await drawn(frame, rank, selector, 0, where);
      if (!part) { out(`${key} | ${label} | NOT DRAWN (selector ${selector})`); continue; }
      await move(page, frame, part.point);
      const hover = await rectsOf(frame, HOVER);
      await click(page, frame, part.point);
      const picked = await rectsOf(frame, PICKED);
      const buttons = await frame.locator(COMMENT).count();
      if (!buttons) { out(`${key} | ${label} | NO BUTTON | hover ${JSON.stringify(hover)} picked ${JSON.stringify(picked)}`); await escape(frame); continue; }
      await frame.click(COMMENT);
      await frame.waitForSelector(BOX, { timeout: 20000 });
      const quoted = (await frame.innerText(BOX)).replace(/\s+/g, " ").slice(0, 140);
      await frame.fill(`${BOX} textarea`, `On ${label}`);
      await frame.press(`${BOX} textarea`, "Control+Enter");
      text = await changed(page, frame, (n += 1));
      await frame.waitForSelector(BOX, { state: "detached", timeout: 20000 });
      const id = [...text.matchAll(/<!-- COMMENT:(t_\w+):start -->/g)].map((m) => m[1]).find((x) => !seen.has(x));
      seen.add(id);
      await frame.waitForSelector(`${HIGHLIGHT}[data-okf-comment-thread="${id}"]`, { timeout: 20000 });
      await drawn(frame, rank, selector, 0, where);
      const high = await rectsOf(frame, `${HIGHLIGHT}[data-okf-comment-thread="${id}"]`);
      const targets = [...text.matchAll(/<target kind="diagram"[^>]*>\n([\s\S]*?)\n<\/target>/g)];
      const added = targets.map((m) => m[0]).find((x) => !seen.has(x));
      seen.add(added);
      // The stored start and end must be the first and last characters of the stored text in the source.
      let span = "";
      const m = added && added.match(/start="(\d+):(\d+)" end="(\d+):(\d+)">\n([\s\S]*?)\n<\/target>/);
      if (m) {
        const lines = DIAGRAMS[key];
        const [, l1, c1, l2, c2, body] = m;
        const slice = l1 === l2 ? lines[l1 - 1].slice(c1 - 1, +c2) : `${lines[l1 - 1].slice(c1 - 1)}\n${lines[l2 - 1].slice(0, +c2)}`;
        span = slice === body ? "span=source" : `span MISMATCH ${JSON.stringify(slice)}`;
      }
      const count = high.length;
      out(`${key} | ${label} | expected ${kind} | hover ${hover.map((h) => h.kind).join("+")} (${hover.length}) | picked ${picked.map((h) => h.kind).join("+")} (${picked.length}) | highlights ${count} | ${span}\n   box: ${quoted}\n   ${String(added).replace(/\n/g, " / ")}`);
      await escape(frame);
      await move(page, frame, { x: 5, y: 5 });
    }

    const same = JSON.stringify(fences(text)) === JSON.stringify(fences(DOCUMENT));
    out(`\nthreads written: ${n}; diagram fences byte-identical to the original: ${same} (${fences(text).length} fences)`);
    const extra = text.split("\n").filter((l) => /COMMENT:/.test(l)).length;
    out(`marker lines: ${extra}`);
    fs.writeFileSync(path.join(__dirname, `saved-document-${THEME}.md`), text);
  });
});
