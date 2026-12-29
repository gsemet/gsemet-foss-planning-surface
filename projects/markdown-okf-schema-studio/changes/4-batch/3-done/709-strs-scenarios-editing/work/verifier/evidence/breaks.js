// Applies one temporary break at a time to the compiled scratch copy, runs the named tests, restores.
const fs = require("node:fs");
const path = require("node:path");
const { spawnSync } = require("node:child_process");
const root = path.join(__dirname, "head");
const B = (id, file, pairs, tests, expect) => ({ id, file, pairs, tests, expect });
const cases = [
  B("024 S4", "page/features/blockMoves", [["block.focus?.({ preventScroll: true });", ""]], ["page/runtimeBlockMoves"], "the block has the focus"),
  B("027 S6", "page/features/blockMoves", [["blockMoveInFlight = undefined;\n                setPendingMoveSelection(undefined);", "setPendingMoveSelection(undefined);"]], ["page/runtimeBlockSelection", "page/runtimeBlockSelectionScenarios"], "1 !== 2"),
  B("025 S5", "page/features/blockSelectionView", [['if (ownsKeys(event.target, "[data-sphinx-preview-block-editor], [data-okf-frontmatter-editor]", false))', "if (false)"]], ["page/runtimeBlockSelection", "page/runtimeBlockSelectionScenarios"], "its own key"),
  B("027 S8", "core/mapping/blockMove", [["if (frontmatter && first.line", "if (false && first.line"]], ["core/mapping/blockMove", "page/runtimeBlockSelection"], "frontmatter"),
  B("033 S8", "session/features/blockEdits", [["if (message.flush === true) {", "if (message.flush !== true) {"]], ["session/blockReq.requirements"], "0 !== 1"),
  B("042 S3", "core/protocol/pageToHost", [["|| (BLOCK_EDIT_TYPES.includes(type)\n                && Number.isSafeInteger(message.insertAfterLine)", "|| (Number.isSafeInteger(message.insertAfterLine)"]], ["core/protocol/pageToHost"], "true !== false"),
  B("030 S6", "core/mapping/blockRange", [['if (block === "") {\n        return { refused: "The clipboard has no text to paste." };', 'if (false) {\n        return { refused: "The clipboard has no text to paste." };']], ["session/blockReq.requirements"], "clipboard"),
  B("001 S3", "core/render/checkboxMarkers", [["const marker = /^\\[([ xX])\\]/u.exec", "const marker = /^\\[([ x])\\]/u.exec"]], ["core/edits/sourceEdits"], "no longer in the source"),
  B("104 S4", "page/modules/blockEditActions", [["let longest = 2;", "let longest = 3;"]], ["page/modules/editActions"], "longest fence"),
  B("113 alt", "core/paste/htmlToMarkdown", [['escapeText(alt === "" ? "image" : alt)', "escapeText(alt)"]], ["core/paste/htmlToMarkdown", "core/paste/htmlToMarkdown.holes"], ""),
  B("113 rowspan", "core/paste/htmlToMarkdown", [['Number(attr(cell, "rowspan") || 1) <= 1', "true"]], ["core/paste/htmlToMarkdown", "core/paste/htmlToMarkdown.holes"], ""),
  B("116 S6", "page/modules/slashMenu", [['none.setAttribute("aria-disabled", "true");', 'none.setAttribute("aria-disabled", "false");']], ["page/modules/slashMenu"], "'false' !== 'true'"),
  B("119 S4", "page/modules/slashMenu", [["label.textContent = entry.label;", "label.innerHTML = entry.label;"]], ["page/modules/slashMenu"], "<img src=x>"),
  B("129 S8 run", "page/modules/inlineEditActions", [["while (value.charAt(contentStart) === \"*\") contentStart += 1;", ""], ["while (value.charAt(contentEnd - 1) === \"*\") contentEnd -= 1;", ""]], ["page/modules/editActions", "page/modules/inlineMarkerRefusals"], "whole run"),
  B("129 S8 role", "page/modules/inlineEditActions", [['if (selected.includes("`") || selected.includes("\\n"))', 'if (selected.includes("\\n"))']], ["page/modules/editActions", "page/modules/inlineMarkerRefusals"], "over a backtick"),
  B("086 S4", "page/modules/editPalettePopovers", [["event.metaKey || event.ctrlKey", "event.metaKey && event.ctrlKey"]], ["page/modules/editPalette", "page/runtimePaletteActions"], "0 !== 1"),
  B("112 S2", "session/features/hostRequests", [["reason: error instanceof Error ? error.message : String(error)", "reason: String(error)"]], ["session/paletteReq.requirements"], ""),
];
const only = process.argv.slice(2);
for (const c of cases) {
  if (only.length && !only.includes(c.id)) continue;
  const files = [path.join(root, "out", "src", c.file + ".js"), path.join(root, "src", c.file + ".ts")];
  const originals = files.map((f) => fs.readFileSync(f, "utf8"));
  const applied = originals.map((original) => {
    let text = original.replace(/\r\n/g, "\n");
    for (const [find, repl] of c.pairs) {
      const pattern = new RegExp(find.split(/\s+/).map((p) => p.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")).join("\\s+"), "g");
      if (!pattern.test(text)) return null;
      text = text.replace(pattern, () => repl);
    }
    return text;
  });
  console.log(`   [${c.id}] applied js=${applied[0] !== null} ts=${applied[1] !== null}`);
  if (applied[0] === null && applied[1] === null) continue;
  try {
    applied.forEach((text, i) => text !== null && fs.writeFileSync(files[i], text));
    const tests = c.tests.map((t) => `out/test/${t}.test.js`);
    const run = spawnSync(process.execPath, ["--import", "./scripts/register-myst-patches.mjs", "--test", "--test-reporter=tap", ...tests], { cwd: root, encoding: "utf8", maxBuffer: 1 << 26, timeout: 180000 });
    const out = (run.stdout || "") + (run.stderr || "");
    const failed = [...out.matchAll(/^\s*not ok \d+ - (.*)$/gm)].map((m) => m[1]);
    const count = (k) => (out.match(new RegExp(`^# ${k} (\\d+)`, "m")) || [])[1];
    const messages = [...out.matchAll(/^\s*error: (.*(?:\n {4,}(?!\w+:).*){0,4})/gm)].map((m) => m[1].replace(/\s+/g, " ").slice(0, 160));
    console.log(`## ${c.id}: tests ${count("tests")} pass ${count("pass")} fail ${count("fail")} | expected text ${c.expect ? (out.includes(c.expect) ? "seen" : "NOT SEEN") : "(n/a)"}`);
    failed.slice(0, 6).forEach((name, i) => console.log(`  - ${name.slice(0, 150)} :: ${messages[i] || ""}`));
  } finally {
    files.forEach((f, i) => fs.writeFileSync(f, originals[i]));
  }
}
