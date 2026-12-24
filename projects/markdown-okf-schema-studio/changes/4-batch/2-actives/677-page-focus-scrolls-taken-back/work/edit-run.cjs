const fs = require("fs");
const file = process.argv[2];
let s = fs.readFileSync(file, "utf8");
const swap = (from, to) => { if (!s.includes(from)) throw new Error("missing: " + from.slice(0, 60)); s = s.replace(from, to); };

// The comment markers must not open the paragraph: that makes an HTML block and the thread an orphan.
swap('"<!-- COMMENT:t_1a2b3c4d:start -->Commented passage', '"Some <!-- COMMENT:t_1a2b3c4d:start -->Commented passage');
// An unchanged list saves nothing: type before saving.
swap('await tab.focus(input(30));\n    await tab.keyboard.press("Control+Enter");', 'await tab.focus(input(30));\n    await tab.keyboard.press("End");\n    await tab.keyboard.type("x");\n    await tab.keyboard.press("Control+Enter");');
// A drop in the lower half of an item that the window's bottom cuts.
swap('await scrollSoTop(tab, item(20), 600 - 8 - 5 * 30);\n    await scrollSoTop(tab, item(25), 600 - 10);', 'await scrollSoTop(tab, item(25), 600 - 22);');
swap('await tab.mouse.move(to.x + 30, 598, { steps: 8 });', 'await tab.mouse.move(to.x + 30, 590, { steps: 8 });\n    await tab.mouse.move(to.x + 30, 598, { steps: 3 });');
swap('["short block, 45 px of it left", 8, "45"]', '["short block, 90 px of it left", 8, "90"]');
swap('const top = offset === "45" ? 45 - ', 'const top = offset === "90" ? 90 - ');
// The contents column: opened, the focus on an entry of the open overlay.
s = s.replace(/    await tab\.evaluate\(\(\) => \(document\.querySelector\("\[data-sphinx-preview-toc-rail\]"\)[\s\S]*?await tab\.keyboard\.press\("Tab"\);\n    await atRest\(tab\);\n/u,
  '    await tab.click("[data-sphinx-preview-toc-toggle]");\n    await atRest(tab);\n    await focusQuietly(tab, "[data-sphinx-preview-toc-rail]");\n    await atRest(tab);\n    await tab.keyboard.press("Tab");\n    await atRest(tab);\n');
// The remove button: a height change above would itself bring the next item into the window.
swap('name: "list: remove button clicked, next item below the window (remove)", ...list,', 'name: "list: remove button clicked, next item below the window (remove)", ...list, below: true,');
swap('function changeHeight([steps]) {', 'function changeHeight([steps, below]) {');
swap('const target = all.filter((each) => each.getBoundingClientRect().bottom < 0).pop() || all[all.length - 1];', 'const target = (!below && all.filter((each) => each.getBoundingClientRect().bottom < 0).pop()) || all[all.length - 1];');
s = s.replaceAll('[null]);\n      await atRest', '[null, scenario.below]);\n      await atRest').replaceAll('[scenario.steps]);', '[scenario.steps, scenario.below]);');
// A scroll the page loses with no other change is taken back by the action's own height change.
swap('taken = Math.abs(inWindow.rest - control.rest) > 1 ? "yes" : "no";', 'taken = Math.abs(inWindow.rest - control.rest) > 1 ? "yes" : "no";');
swap('for (const call of first.calls) {\n        const moves', 'const lost = first.calls.some((call) => Math.abs(call.after - call.before) > 0.5) && !first.reported;\n      if (lost) taken = `yes, even with no other height change (rests at ${round(first.rest)}, not reported)`;\n      for (const call of first.calls) {\n        const moves');

// Calls not yet triggered on their own.
swap('const openFind = async (tab) => {', `add({ name: "code copy: Tab from the block to its button, the block cut by the window's top", markdown: code(60),
  ready: async (tab) => { await scrollSoTop(tab, "pre", 100); await focusQuietly(tab, "pre"); await drawn(tab); await scrollSoTop(tab, "pre", -700); },
  act: (tab) => tab.keyboard.press("Tab"), steps: [{ t: "key", key: "Tab" }] });
add({ name: "find bar: opened with Ctrl+F, the page scrolled", markdown: finding,
  ready: (tab) => scrollTo(tab, 700), act: (tab) => tab.keyboard.press("Control+f"), steps: [] });

const openFind = async (tab) => {`);
swap('add({ name: "dialog: Tab and Shift+Tab', `add({ name: "dialog: confirmation replaced by another, the focused block above the window", markdown: finding,
  ready: openConfirm,
  act: (tab) => message(tab, { type: "previewConfirm", confirmId: "confirm-2", message: "Delete the other?", confirmLabel: "Delete" }),
  steps: [] });
add({ name: "dialog: Tab and Shift+Tab`);
fs.writeFileSync(file, s);
