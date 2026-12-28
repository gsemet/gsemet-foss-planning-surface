"use strict";
// Verifier probe: what the product draws for the corrected rows SwRS-MDOKFSTUDIO-GFM-009 S3, S4, S5,
// on the walk bench (real render, sanitizer, page builder and built page) of the detached worktree.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const { test } = require("node:test");

const ROOT = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-711/out/verify-wt";
const EVIDENCE = path.join(__dirname, "evidence");
const { openWalk } = require(`${ROOT}/out/test/walks/bench.js`);

const DIFF = ["```diff", "+retries: 3", "-retries: 1", " timeout: 30", "```"];
const indented = (prefix) => DIFF.map((line) => prefix + line).join("\n");
const MARKDOWN = ["# Diff panels", DIFF.join("\n"), "- item", indented("  "), ":::{note}", DIFF.join("\n"), ":::", ""].join("\n\n");

async function read(page) {
  return page.locator("#sphinx-myst-preview-content pre.myst-code-block-diff").evaluateAll((blocks) => {
    const system = (name) => {
      const probe = document.createElement("span");
      probe.style.forcedColorAdjust = "none";
      probe.style.color = name;
      document.body.append(probe);
      const colour = getComputedStyle(probe).color;
      probe.remove();
      return colour;
    };
    return {
      system: { Highlight: system("Highlight"), Mark: system("Mark") },
      blocks: blocks.map((pre) => {
        const style = getComputedStyle(pre);
        const lines = [...pre.querySelectorAll(".myst-code-line")];
        return {
          in: pre.parentElement.closest("li, .admonition")?.localName ?? "top",
          border: `${style.borderTopWidth} ${style.borderTopStyle}`,
          radius: style.borderTopLeftRadius,
          width: pre.getBoundingClientRect().width,
          parentWidth: pre.parentElement.getBoundingClientRect().width,
          addition: getComputedStyle(lines[0]).backgroundColor,
          deletion: getComputedStyle(lines[1]).backgroundColor,
        };
      }),
    };
  });
}

test("what the diff panel draws", async (t) => {
  const walk = await openWalk(t, { files: { "d.md": MARKDOWN }, open: "d.md" });
  assert.ok(walk, "Chromium is required");
  await walk.page.locator("#sphinx-myst-preview-content pre.myst-code-block-diff").first().waitFor();
  fs.mkdirSync(EVIDENCE, { recursive: true });

  console.log("dark-on", JSON.stringify(await read(walk.page)));
  await walk.page.locator("#sphinx-myst-preview-content").screenshot({ path: path.join(EVIDENCE, "diff-dark-background-on.png") });
  await walk.page.emulateMedia({ forcedColors: "active" });
  console.log("dark-on forced", JSON.stringify(await read(walk.page)));
  await walk.page.locator("#sphinx-myst-preview-content").screenshot({ path: path.join(EVIDENCE, "diff-forced-colours.png") });
  await walk.page.emulateMedia({ forcedColors: "none" });
  await walk.page.evaluate(() => document.documentElement.setAttribute("data-okf-code-dark-background", "false"));
  console.log("dark-off", JSON.stringify(await read(walk.page)));
  await walk.page.locator("#sphinx-myst-preview-content").screenshot({ path: path.join(EVIDENCE, "diff-dark-background-off.png") });
});
