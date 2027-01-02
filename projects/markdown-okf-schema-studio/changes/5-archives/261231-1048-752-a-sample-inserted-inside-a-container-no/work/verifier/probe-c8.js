// C8 before and after: type "/mermaid" in the middle of a list item through the real slash menu, then Enter.
const path = require("path");
const { base, head, W } = require("./lib");
const { FakeDocument } = require(path.join(W, "out/test/page/modules/fakeDom"));
function run(side, text, at, query) {
  const doc = new FakeDocument(), win = { innerHeight: 800, innerWidth: 1000, addEventListener() {}, removeEventListener() {} };
  const edits = [];
  const box = {
    value: text, selectionStart: at, selectionEnd: at, focus() {}, setAttribute() {}, removeAttribute() {},
    getBoundingClientRect: () => ({ left: 100, top: 100, bottom: 400 }),
    apply(e) { edits.push(e); this.value = this.value.slice(0, e.start) + e.text + this.value.slice(e.end); this.selectionStart = e.selectionStart; this.selectionEnd = e.selectionEnd; },
  };
  const palette = side.m("page/modules/editPalette").createEditPalette(doc, {
    actions: side.m("page/modules/editActions").createEditActions([], side.tools),
    getControl: () => box, applyTextEdit: (e) => box.apply(e), openPanel() {}, pickHost: (k, done) => done("pic.png"), mode: "gfm", scope: "block",
  });
  const slash = side.m("page/modules/slashMenu").createSlashMenu(doc, win, {
    getControl: () => box, getEntries: () => palette.menuEntries(), run: (k, r) => palette.runMenuEntry(k, r),
    getCaretRect: () => ({ left: 140, top: 120, bottom: 138 }),
  });
  for (const char of query) {
    const i = box.selectionStart;
    box.value = box.value.slice(0, i) + char + box.value.slice(box.selectionEnd);
    box.selectionStart = box.selectionEnd = i + 1;
    slash.handleInput({ data: char, inputType: "insertText" });
  }
  slash.handleKey({ key: "Enter", preventDefault() {}, stopPropagation() {} });
  return { replacements: edits.length, value: box.value };
}
const text = "- alpha br\n- charlie\n\nNext.";
const at = "- alpha ".length; // a slash opens the menu only after whitespace (P11)
for (const [who, side] of [["base", base], ["head", head]]) {
  const r = run(side, text, at, "/mermaid");
  const list = r.value.startsWith("- alpha br\n- charlie\n\n```mermaid\n") && r.value.endsWith("\n```\n\nNext.");
  console.log(`${who}: replacements=${r.replacements} list whole and sample after it=${list}`);
  console.log(JSON.stringify(r.value));
}
