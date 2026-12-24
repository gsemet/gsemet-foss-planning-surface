const fs = require("fs");
const file = process.argv[2];
let s = fs.readFileSync(file, "utf8");
const swap = (from, to) => { if (!s.includes(from)) throw new Error("missing: " + from.slice(0, 60)); s = s.replace(from, to); };

// The drop: the reader starts a drag, scrolls up while dragging, and drops at the window's bottom.
const start = s.indexOf('add({ name: "list: drag dropped on');
const end = s.indexOf('add({ name: "list: drag, page scrolled, released');
s = `${s.slice(0, start)}add({ name: "list: drag, page scrolled up, dropped on the item at the window's bottom (dropItem)", ...list,
  ready: async (tab) => { await openList(tab); await scrollSoTop(tab, item(25), 100); },
  act: async (tab) => {
    const from = await tab.locator(\`\${item(25)} .okf-list-editor-handle\`).boundingBox();
    await tab.mouse.move(from.x + from.width / 2, from.y + from.height / 2);
    await tab.mouse.down();
    await tab.mouse.move(from.x + 40, from.y + 20, { steps: 4 });
    await tab.mouse.wheel(0, -600);
    await atRest(tab);
    const target = await tab.evaluate(() => {
      const row = [...document.querySelectorAll(".okf-list-editor-item")].filter((each) => each.getBoundingClientRect().top < 590).pop();
      const box = row.getBoundingClientRect();
      return { x: box.left + 60, y: Math.min(box.bottom - 3, 598) };
    });
    await tab.mouse.move(target.x, target.y - 4, { steps: 6 });
    await tab.mouse.move(target.x, target.y, { steps: 3 });
    await tab.mouse.up();
  },
  before: async (tab) => {
    await tab.evaluate(() => window.__perform([{ t: "drag", type: "dragstart", sel: ".okf-list-editor-item:nth-of-type(25) .okf-list-editor-handle" },
      { t: "scrollBy", by: -600 }]));
    await settle(tab);
  },
  steps: [{ t: "dropAtBottom" }] });
${s.slice(end)}`;
swap('} else if (step.t === "drag") {', `} else if (step.t === "dropAtBottom") {
      const row = [...document.querySelectorAll(".okf-list-editor-item")].filter((each) => each.getBoundingClientRect().top < 590).pop();
      const y = Math.min(row.getBoundingClientRect().bottom - 3, 598);
      row.dispatchEvent(new DragEvent("drop", { bubbles: true, cancelable: true, dataTransfer: new DataTransfer(), clientY: y }));
      document.querySelector("[data-okf-list-item-input]:focus")?.closest(".okf-list-editor-item").querySelector(".okf-list-editor-handle")
        .dispatchEvent(new DragEvent("dragend", { bubbles: true, dataTransfer: new DataTransfer() }));
    } else if (step.t === "drag") {`);
// What a scripted action needs done first, in the control and in the window run.
swap('let change;\n    if (mode === "control") {', 'let change;\n    if (mode !== "real" && scenario.before) await scenario.before(tab);\n    if (mode === "control") {');
// The contents column button may sit in a toolbar still unrolling.
swap('await tab.click("[data-sphinx-preview-toc-toggle]");', 'await tab.evaluate(() => document.querySelector("[data-sphinx-preview-toc-toggle]").click());');
// What a scenario finds besides the scroll.
swap('name: "list: ArrowUp on a handle below the window (moveItem)", ...list,', 'name: "list: ArrowUp on a handle below the window (moveItem)", ...list,\n  note: (tab) => tab.evaluate(() => (document.querySelector("[data-okf-list-item-input]") ? "" : "the list editor closed")),');
swap('return { start, rest: rested,', 'const note = scenario.note ? await scenario.note(tab) : "";\n    return { note, start, rest: rested,');
swap('const lost = first.calls.some', 'if (first.note) lines.push(`| ${scenario.name} | note | ${first.note} | | | | | |`);\n      const lost = first.calls.some');
swap('process.stdout.write(`${lines.at(-1)}\\n`);', 'process.stdout.write(`${lines.filter((line) => line.startsWith(`| ${scenario.name} |`)).join("\\n")}\\n`);');
fs.writeFileSync(file, s);
