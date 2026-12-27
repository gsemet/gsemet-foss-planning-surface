// Verifier probe of CR-698: the popover with a typed reply around "Set target".
"use strict";
const path = require("node:path");
const fs = require("node:fs");
const { test } = require("node:test");
const p = require("./flow-probe.js");
const { studio, drawn, click, count, changed, lineDiff, withPage, settle, PLAIN } = p;
const POPOVER = "[data-okf-comment-popover]";
const SET = '[data-okf-comment-retarget="element"]';
test("reply draft around Set target", { timeout: 200000 }, async (t) => withPage(t, async (page) => {
  const saved = fs.readFileSync(path.join(__dirname, "saved-light.md"), "utf8");
  const frame = await studio(page, saved, 2, "light");
  const text = async () => JSON.stringify(await count(frame, POPOVER) ? (await frame.innerText(POPOVER)).replace(/\n+/gu, " | ") : null);
  const shot = async (name) => (await frame.frameElement()).screenshot({ path: path.join(__dirname, `${name}.png`) });
  await click(page, frame, (await drawn(frame, "box", "B")).middle);
  await frame.waitForSelector(POPOVER, { timeout: 30000 });
  await frame.fill("[data-okf-comment-reply-input]", "A reply being typed");
  console.log("popover opened:", await text());
  await click(page, frame, (await drawn(frame, "box", "C")).middle);
  console.log("after click on box C:", await text(), "setTarget", await count(frame, SET));
  await shot("reply-1-picked");
  await frame.click(`${SET} button`);
  const moved = await changed(page, frame, 1);
  console.log("moved:", JSON.stringify(lineDiff(saved, moved).added));
  console.log("after Set target:", await text(), "value", JSON.stringify(await frame.inputValue("[data-okf-comment-reply-input]")));
  await shot("reply-2-moved");
  await frame.fill("[data-okf-comment-reply-input]", "");
  await frame.press("[data-okf-comment-reply-input]", "Escape");
  await settle(frame);
  console.log("first Escape, reply emptied:", await text());
  if (await count(frame, POPOVER)) {
    await frame.press("[data-okf-comment-reply-input]", "Escape");
    await settle(frame);
    console.log("second Escape:", await text());
  }
}));
