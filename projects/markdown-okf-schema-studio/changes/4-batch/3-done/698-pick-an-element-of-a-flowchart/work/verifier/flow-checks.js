// Verifier probe of CR-698: what the page offers and what the file holds, at the head, in Chromium.
// Run: node --import file:///<worktree>/scripts/register-myst-patches.mjs flow-checks.js <worktree> after
"use strict";
const path = require("node:path");
const { test } = require("node:test");
const assert = require("node:assert/strict");
const p = require("./flow-probe.js");
const { startStudio, appState, callStudio } = require(path.join(process.argv[2], "out/test/host-web/hostPage.js"));
const { studio, drawn, click, hover, state, count, changed, lineDiff, withPage, settle, CHART, SEQUENCE, PLAIN } = p;

const PICKED = '[data-okf-comment-pick-outline][data-okf-comment-pick-state="picked"]';
const OUTLINE = "[data-okf-comment-pick-outline]";
const COMMENT = 'button[data-okf-comment-create="element"]';
const SET = '[data-okf-comment-retarget="element"]';
const BOX = "[data-okf-comment-compose]";
const POPOVER = "[data-okf-comment-popover]";
const HIGHLIGHT = "[data-okf-comment-element]";
const NONE = { outline: 0, comment: 0, setTarget: 0, popover: 0 };
const say = (...a) => console.log(...a);
const cluster = (frame, rank = 0) => frame.evaluate((at) => {
  const image = document.querySelectorAll(".myst-diagram img")[at];
  const svg = new DOMParser().parseFromString(decodeURIComponent(image.src.slice(image.src.indexOf(",") + 1)), "image/svg+xml");
  return svg.querySelector("g.cluster").id.slice(svg.documentElement.id.length + 1);
}, rank);
const rectOf = (frame, s) => frame.evaluate((w) => { const r = document.querySelector(w).getBoundingClientRect(); return { left: r.left, top: r.top, width: r.width, height: r.height }; }, s);
const near = (a, b) => Math.max(...["left", "top", "width", "height"].map((k) => Math.abs(a[k] - b[k])));
const quiet = async (frame) => { await frame.press("body", "Escape"); await settle(frame); };

test("create, set target, edit mode, sequence diagram", { timeout: 300000 }, async (t) => withPage(t, async (page) => {
  const frame = await studio(page, PLAIN, 2, "light");
  let text = PLAIN;
  let n = 0;
  const save = async (label, element, how, words) => {
    await click(page, frame, element.middle);
    assert.equal(await count(frame, PICKED), 1, `${label} picked`);
    const name = await frame.getAttribute(COMMENT, "aria-label");
    if (how === "button") await frame.click(COMMENT); else await frame.press("body", "Control+Alt+m");
    await frame.waitForSelector(BOX, { timeout: 30000 });
    const quoted = (await frame.innerText(BOX)).split("\n")[0];
    await frame.fill("[data-okf-comment-compose-input]", words);
    if (how === "button") await frame.click("[data-okf-comment-compose-save]"); else await frame.press("[data-okf-comment-compose-input]", "Control+Enter");
    n += 1;
    const next = await changed(page, frame, n);
    const d = lineDiff(text, next);
    say(`CREATE ${label} by ${how}: name="${name}" quoted="${quoted}" removed=${JSON.stringify(d.removed)} added=${JSON.stringify(d.added)}`);
    assert.deepEqual(d.removed, []);
    text = next;
    await frame.waitForSelector(BOX, { state: "detached", timeout: 30000 });
    await quiet(frame);
  };
  await save("box B", await drawn(frame, "box", "B"), "button", "On the box");
  await save("arrow A-B", await drawn(frame, "arrow", "L_A_B_0"), "shortcut", "On the plain arrow");
  await save("arrow B-C label", await drawn(frame, "arrow", "L_B_C_0"), "button", "On the labelled arrow");
  await save("subgraph without id", await drawn(frame, "subgraph", await cluster(frame)), "button", "On the subgraph");
  const lines = text.split("\n");
  const start = lines.indexOf("```mermaid");
  const end = lines.indexOf("```", start + 1);
  say("SOURCE unchanged:", JSON.stringify(lines.slice(start, end + 1)) === JSON.stringify(CHART), "| lines before fence:", JSON.stringify(lines.slice(0, start).filter(Boolean)), "| lines after fence:", JSON.stringify(lines.slice(end + 1, end + 10).filter((l) => l.startsWith("<!-- COMMENT:"))));
  assert.deepEqual(lines.slice(start, end + 1), CHART);
  assert.deepEqual(lineDiff(PLAIN, text).removed, []);

  // Set target on another element, a reply being typed.
  await click(page, frame, (await drawn(frame, "box", "B")).middle);
  await frame.waitForSelector(POPOVER, { timeout: 30000 });
  say("C20 click on commented box B:", JSON.stringify(await state(frame)), "picked", await count(frame, PICKED), (await frame.innerText(POPOVER)).includes("On the box"));
  await frame.fill("[data-okf-comment-reply-input]", "A reply being typed");
  await click(page, frame, (await drawn(frame, "box", "C")).middle);
  say("Set target offer on C:", JSON.stringify(await state(frame)));
  await frame.click(`${SET} button`);
  n += 1;
  const moved = await changed(page, frame, n);
  const d = lineDiff(text, moved);
  say("SET TARGET removed", JSON.stringify(d.removed), "added", JSON.stringify(d.added));
  const draft = await frame.locator("[data-okf-comment-reply-input]").count() ? await frame.inputValue("[data-okf-comment-reply-input]") : null;
  if (draft === null) {
    await click(page, frame, (await drawn(frame, "box", "C")).middle);
    await frame.waitForSelector(POPOVER, { timeout: 30000 });
  }
  say("reply after Set target:", JSON.stringify(await frame.inputValue("[data-okf-comment-reply-input]")), "popover stayed", draft !== null);
  text = moved;
  await frame.fill("[data-okf-comment-reply-input]", "");
  await quiet(frame);
  say("after Escape in the popover:", JSON.stringify(await state(frame)), "focus", await frame.evaluate(() => document.activeElement?.tagName + " " + (document.activeElement?.getAttribute("data-okf-comment-reply-input") ?? "")));
  await frame.click("h1");
  await settle(frame);
  say("after click on the title:", JSON.stringify(await state(frame)));

  // C20 other kinds, with another thread open.
  const hoverState = async (element) => { await hover(page, frame, element.middle); return count(frame, OUTLINE); };
  const kinds = [["box C", await drawn(frame, "box", "C"), "On the box"], ["subgraph", await drawn(frame, "subgraph", await cluster(frame)), "On the subgraph"], ["arrow A-B", await drawn(frame, "arrow", "L_A_B_0"), "On the plain arrow"]];
  for (const [label, element, words] of [...kinds, kinds[0]]) {
    const covered = await frame.evaluate((q) => !!document.elementFromPoint(q.x, q.y)?.closest("[data-okf-comment-popover]"), element.middle);
    if (covered) { await frame.click("h1"); await settle(frame); }
    say(`C20 ${label}: popover of another thread covered it: ${covered}; popover open before the click: ${await count(frame, POPOVER)}`);
    const outlines = await hoverState(element);
    await click(page, frame, element.middle);
    await frame.waitForSelector(POPOVER, { timeout: 30000 });
    say(`C20 ${label}: hover outline=${outlines}`, JSON.stringify(await state(frame)), "its thread", (await frame.innerText(POPOVER)).includes(words));
    assert.equal(await count(frame, `${COMMENT}, ${SET}, ${PICKED}`), 0);
  }
  await quiet(frame);
  await click(page, frame, (await drawn(frame, "box", "D")).middle);
  say("C20 box D inside commented subgraph:", JSON.stringify(await state(frame)), await frame.getAttribute(PICKED, "data-okf-comment-pick-outline"));
  await quiet(frame);

  // Other diagram type.
  const seq = await frame.evaluate(() => { const i = document.querySelectorAll(".myst-diagram img")[1]; i.scrollIntoView({ block: "center" }); const r = i.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; });
  await settle(frame);
  const seqNow = await rectOf(frame, ".myst-diagram:nth-of-type(1) img").catch(() => null);
  const box2 = await frame.evaluate(() => { const r = document.querySelectorAll(".myst-diagram img")[1].getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; });
  const points = [[0.22, 0.14], [0.5, 0.57], [0.78, 0.86]];
  for (const [fx, fy] of points) {
    await click(page, frame, { x: box2.x + box2.w * fx, y: box2.y + box2.h * fy });
    say(`SEQUENCE click at ${fx},${fy}:`, JSON.stringify(await state(frame)));
    assert.deepEqual(await state(frame), NONE);
  }

  // Edit mode: a pending pick is dropped, nothing offered, block editor opens, highlight opens its thread.
  await click(page, frame, (await drawn(frame, "box", "A")).middle);
  say("before edit mode, pick on A:", JSON.stringify(await state(frame)));
  await frame.press("body", "e");
  await frame.waitForSelector("[data-sphinx-preview-edit-toggle][data-edit-mode='on']");
  await settle(frame);
  say("C19 after switch to edit mode:", JSON.stringify(await state(frame)));
  await hover(page, frame, (await drawn(frame, "box", "B")).middle);
  say("C19 edit mode hover box B:", JSON.stringify(await state(frame)));
  await click(page, frame, (await drawn(frame, "box", "C")).middle);
  await frame.waitForSelector(POPOVER, { timeout: 30000 });
  say("C19 edit mode click on highlight C:", JSON.stringify(await state(frame)), "block editor", await count(frame, "[data-sphinx-preview-block-editor]"));
  await quiet(frame);
  await click(page, frame, (await drawn(frame, "box", "A")).middle);
  await frame.waitForSelector("[data-sphinx-preview-block-editor]", { timeout: 30000 });
  say("C19 edit mode click on box A without thread:", JSON.stringify(await state(frame)), "block editor", await count(frame, "[data-sphinx-preview-block-editor]"));
  say("writes in edit mode:", (await appState(page)).changes.length - n);
}));

test("rename while the box is open is a conflict that keeps the text", { timeout: 200000 }, async (t) => withPage(t, async (page) => {
  const frame = await studio(page, PLAIN, 2, "light");
  for (const [label, from, to, kind, name] of [["box id", /A\[Request\]/u, "Z[Request]", "box", "A"], ["box label", /C\[Merge\]/u, "C[Ship]", "box", "C"]]) {
    await click(page, frame, (await drawn(frame, kind, name)).middle);
    await frame.click(COMMENT);
    await frame.waitForSelector(BOX, { timeout: 30000 });
    await frame.fill("[data-okf-comment-compose-input]", "Kept words");
    const next = (label === "box id" ? PLAIN : PLAIN.replace(/A\[Request\]/u, "Z[Request]")).replace(from, to);
    assert.equal(await callStudio(page, "setText", next), "done");
    await frame.waitForTimeout(2500);
    await settle(frame);
    await frame.click("[data-okf-comment-compose-save]");
    await frame.waitForSelector(`${BOX} [role="alert"]`, { timeout: 30000 });
    say(`CONFLICT ${label}: alert=${JSON.stringify(await frame.innerText(`${BOX} [role="alert"]`))} text=${JSON.stringify(await frame.inputValue("[data-okf-comment-compose-input]"))} changes=${(await appState(page)).changes.length}`);
    await frame.press("[data-okf-comment-compose-input]", "Escape");
    await settle(frame);
    const discard = frame.locator("button:has-text('Discard')");
    if (await discard.count()) await discard.first().click();
    await frame.waitForSelector(BOX, { state: "detached", timeout: 30000 });
    await frame.waitForTimeout(800);
  }
}));

test("outline place at three zooms, :width:, subgraph without id alone, drops", { timeout: 300000 }, async (t) => withPage(t, async (page) => {
  const alone = ["```mermaid", "flowchart LR", "  subgraph Only words", "    f --> g", "  end", "```"];
  const wide = ["```{mermaid}", ":width: 320px", "", "flowchart TD", "  one[One] --> two[Two]", "```"];
  const frame = await studio(page, ["# Review", "", ...CHART, "", ...alone, "", ...wide, "", "A closing paragraph.", ""].join("\n"), 3, "light");
  const zoom = (way) => frame.dispatchEvent(`[data-sphinx-preview-zoom-${way}]`, "click");
  const places = async (when) => {
    const out = [];
    for (const [rank, kind, name] of [[0, "box", "B"], [0, "arrow", "L_B_C_0"], [0, "arrow", "L_A_B_0"], [0, "subgraph", null], [1, "subgraph", null], [2, "box", "two"]]) {
      const id = name ?? await cluster(frame, rank);
      let element = await drawn(frame, kind, id, rank);
      if (element.middle.x < 8 || element.middle.x > 950 || element.middle.y < 60 || element.middle.y > 620) {
        await frame.evaluate(({ at, x, y }) => {
          for (let h = document.querySelectorAll(".myst-diagram img")[at].parentElement; h; h = h.parentElement) {
            if (h.scrollWidth > h.clientWidth && getComputedStyle(h).overflowX !== "visible") { h.scrollLeft += x - innerWidth / 2; break; }
          }
          scrollBy(0, y - innerHeight / 2);
        }, { at: rank, ...element.middle });
        await settle(frame);
        element = await drawn(frame, kind, id, rank);
      }
      await hover(page, frame, element.middle);
      const shown = await count(frame, OUTLINE);
      const off = shown ? near(await rectOf(frame, OUTLINE), element) : null;
      out.push(`${rank}:${kind}:${id}=${shown ? off.toFixed(2) : "none"}(w${Math.round(element.width)})`);
      assert.ok(shown === 1 && off <= 1.5, `${when} ${kind} ${id} ${off}`);
    }
    say(`OUTLINE ${when} (px off): ${out.join(" ")}`);
  };
  await places("100%");
  for (let i = 0; i < 3; i += 1) await zoom("out");
  await settle(frame);
  await places("zoom-out x3");
  for (let i = 0; i < 13; i += 1) await zoom("in");
  await settle(frame);
  await places("zoom-in x13 from there");
  for (let i = 0; i < 10; i += 1) await zoom("out");
  await settle(frame);

  // Drops.
  const pick = async () => { await click(page, frame, (await drawn(frame, "box", "B")).middle); assert.equal(await count(frame, COMMENT), 1); };
  await pick(); await quiet(frame); say("Escape:", JSON.stringify(await state(frame)));
  await pick(); await frame.click("h1"); await settle(frame); say("click elsewhere:", JSON.stringify(await state(frame)));
  const b = (await drawn(frame, "box", "B")).middle;
  const at = await (await frame.frameElement()).boundingBox();
  await page.mouse.move(at.x + b.x, at.y + b.y); await page.mouse.down(); await page.mouse.move(at.x + b.x + 12, at.y + b.y + 2, { steps: 4 }); await page.mouse.up(); await settle(frame);
  say("drag 12 px: comment", await count(frame, COMMENT), "picked", await count(frame, PICKED));
  await frame.evaluate(() => getSelection().removeAllRanges()); await quiet(frame);
  await pick();
  await frame.evaluate(() => { const r = document.createRange(); r.selectNodeContents([...document.querySelectorAll("p")].find((q) => q.textContent === "A closing paragraph.")); getSelection().removeAllRanges(); getSelection().addRange(r); });
  await settle(frame);
  say("text selection:", JSON.stringify(await state(frame)), "button names", JSON.stringify(await frame.locator("button[data-okf-comment-create]").evaluateAll((all) => all.map((x) => x.getAttribute("aria-label")))));
  await frame.evaluate(() => getSelection().removeAllRanges()); await quiet(frame);
  await frame.dispatchEvent("[data-sphinx-preview-comments-toggle]", "click"); await settle(frame);
  await click(page, frame, (await drawn(frame, "box", "B")).middle);
  say("comments hidden:", JSON.stringify(await state(frame)));
}));

test("Set target over mixed content and other thread kinds; reload keeps the typed text", { timeout: 300000 }, async (t) => withPage(t, async (page) => {
  const { serializeThreadBlock, markerText } = require(path.join(process.argv[2], "out/src/core/comments/inFileFormat.js"));
  const { codeTargetAt } = require(path.join(process.argv[2], "out/src/core/comments/codeTarget.js"));
  const chart = (a, b) => ["```mermaid", "flowchart LR", `  ${a}[${a}] --> ${b}[${b}]`, "```"];
  const block = (id, target) => serializeThreadBlock(id, false, [{ id: `c${id.slice(1)}`, author: "Ada", createdAt: "2026-12-25T13:00:00.000Z", body: `About ${id}` }], "\n", target);
  const around = (id, inside, target) => [markerText(id, "start"), "", ...inside, "", markerText(id, "end"), "", block(id, target), ""];
  const cases = [
    ["t_00000031", "no target, paragraph and diagram", ["A paragraph.", "", ...chart("a1", "b1")], undefined, "a1", "b1", 0],
    ["t_00000032", "no target, note with words and diagram", ["::::{note}", "Words of the note.", "", ...chart("a2", "b2"), "::::"], undefined, "a2", "b2", 0],
    ["t_00000033", "picture thread, picture and diagram", ["![A](a.png)", "", ...chart("a3", "b3")], { kind: "image", image: 1, src: "a.png", frames: [{ x: 1, y: 1, width: 9, height: 9 }] }, "a3", "b3", 0],
    ["t_00000034", "code thread, code and diagram", ["```py", "first = 1", "```", "", ...chart("a4", "b4")], codeTargetAt("first = 1", 1, 0, 5), "a4", "b4", 0],
    ["t_00000035", "no target, the diagram alone (control)", chart("a5", "b5"), undefined, "a5", "b5", 1],
  ];
  const text = ["# Review", "", ...cases.flatMap(([id, , inside, target]) => around(id, inside, target))].join("\n");
  const frame = await studio(page, text, 5, "light");
  for (const [rank, [id, label, , , a, b, expected]] of cases.entries()) {
    await quiet(frame);
    await frame.locator(`[data-okf-comment-badge="${id}"], [data-okf-comment-thread="${id}"]`).first().dispatchEvent("click");
    await frame.waitForSelector(POPOVER, { timeout: 30000 });
    assert.ok((await frame.innerText(POPOVER)).includes(`About ${id}`), id);
    let done = false;
    for (const name of [a, b]) {
      const element = await drawn(frame, "box", name, rank);
      if (await frame.evaluate((q) => document.elementFromPoint(q.x, q.y)?.closest(".myst-diagram") === null, element.middle)) continue;
      await click(page, frame, element.middle);
      const s = await state(frame);
      say(`SETTARGET ${label}: comment=${s.comment} setTarget=${s.setTarget}`);
      assert.equal(s.setTarget, expected, label);
      assert.equal(s.comment, 1, label);
      done = true;
      break;
    }
    assert.ok(done, `covered ${label}`);
  }
  say("writes:", (await appState(page)).changes.length);
}));

test("reload keeps the typed text on its element", { timeout: 200000 }, async (t) => withPage(t, async (page) => {
  const frame = await startStudio(page, { text: PLAIN, mode: "readwrite", files: { "doc.md": PLAIN, "far.png": "png" }, urls: { "far.png": ["https://far.test/far.png"] } });
  await frame.waitForFunction(() => [...document.querySelectorAll(".myst-diagram img")].filter((i) => i.complete && i.naturalWidth > 0).length === 2, undefined, { timeout: 30000 });
  await frame.waitForTimeout(2000);
  await click(page, frame, (await drawn(frame, "box", "B")).middle);
  await frame.click(COMMENT);
  await frame.waitForSelector(BOX, { timeout: 30000 });
  await frame.fill("[data-okf-comment-compose-input]", "Typed before the reload");
  await frame.evaluate(() => { window.__loaded = true; });
  assert.equal(await callStudio(page, "setText", `${PLAIN}\n![Far](far.png)\n`), "done");
  await frame.waitForFunction(() => window.__loaded === undefined && document.querySelector("[data-okf-comment-compose] textarea") !== null, undefined, { timeout: 30000 });
  await frame.waitForSelector(PICKED, { timeout: 30000 });
  await frame.waitForTimeout(1500);
  say("RELOAD text:", JSON.stringify(await frame.inputValue("[data-okf-comment-compose-input]")), "outline kind", await frame.getAttribute(PICKED, "data-okf-comment-pick-outline"));
  await frame.click("[data-okf-comment-compose-save]");
  const next = await changed(page, frame, 1);
  say("RELOAD saved:", JSON.stringify(next.match(/<target [^>]*>/u)?.[0]));
}));
