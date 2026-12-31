// C1-C7 before (9108e58b3) and after (80f865c): node probe-c1-c7.js
const { base, head, parse, judge, place, ALL, TWO } = require("./lib");
let failures = 0;
const check = (ok, label) => { if (!ok) failures += 1; return `${ok ? "PASS" : "FAIL"} ${label}`; };

// One row per block of the specification's table; inputs are the Verifier's own, not the test file's.
const ROWS = [
  ["list item", "- alpha\n- br‸avo\n- charlie"],
  ["quote with lazy line", "> first qu‸oted\nlazy tail\n> end"],
  ["GitHub alert", "> [!WARNING]\n> mind the g‸ap\n> twice"],
  ["fenced code", "~~~js\nlet a = ‸1;\n\nlet b = 2;\n~~~"],
  ["indented code", "    make al‸l\n    make test"],
  ["{code-block}", "```{code-block} js\n:linenos:\nco‸nst x;\n```"],
  ["{mermaid}", "```{mermaid}\nflowchart LR\n  X--‸>Y\n```"],
  ["$$ math", "$$\ny = m‸x\n+ c\n$$"],
  ["\\begin{align}", "\\begin{align}\nx &= ‸1 \\\\\ny &= 2\n\\end{align}"],
  ["HTML block", "<section>\n<p>bo‸dy</p>\n</section>"],
  ["HTML comment", "<!-- hidden\n\nno‸te -->"],
  ["definition list, term", "Ap‸ple\n: a fruit\n\nPear\n: another"],
  ["definition list, definition", "Apple\n: a fr‸uit\n\nPear\n: another"],
  ["definition list, continuation", "Apple\n: a fruit\n\n  more ab‸out it\n\nPear\n: another"],
  ["pipe table", "| h1 | h2 |\n| --- | --- |\n| c‸1 | c2 |\n| d1 | d2 |"],
  ["footnote definition", "[^n]: the no‸te\n\n    second paragraph"],
];
console.log("== C1: caret in the middle, text after the block; base then head");
for (const [name, marked] of ROWS) {
  const { value: block, start } = parse(marked);
  for (const [id, arg] of TWO) {
    const rest = "\n\nAfter the block.\n";
    const b = judge(base, id, arg, block, rest, start);
    const h = judge(head, id, arg, block, rest, start);
    console.log(check(h.ok && !b.ok, `${name} / ${id}: base ${b.ok ? "after" : "not after"}, head ${h.ok ? "after" : "NOT AFTER"}`));
    if (!h.ok) console.log(JSON.stringify(h.result));
  }
}

console.log("\n== C2: every sample action, caret in a list item; same words selected as in an empty text");
for (const [id, arg] of ALL) {
  const block = "- alpha\n- bravo\n- charlie", caret = 12;
  const b = judge(base, id, arg, block, "\n\nTail.\n", caret);
  const h = judge(head, id, arg, block, "\n\nTail.\n", caret);
  console.log(check(h.ok, `${id} ${arg ?? ""}: base ${b.ok ? "after" : "not after"}, head ${h.ok ? "after, same selection" : "NOT AFTER"}`));
}

console.log("\n== C3: nesting");
const NEST = [
  ["list in a quote", "> - alpha\n> - br‸avo\n> closing"],
  ["quote in a list", "- alpha\n\n  > qu‸oted\n\n- charlie"],
  ["code in a list item", "- alpha\n\n  ```\n  co‸de\n  ```\n\n- charlie"],
  ["table in a list", "- alpha\n\n  | h |\n  | - |\n  | c‸c |\n\n- charlie"],
];
for (const [name, marked] of NEST) {
  const { value: block, start } = parse(marked);
  for (const [id, arg] of name === "table in a list" ? [...TWO, ["table", "2x2"]] : TWO) {
    const h = judge(head, id, arg, block, "\n\nTail.\n", start);
    const b = judge(base, id, arg, block, "\n\nTail.\n", start);
    console.log(check(h.ok, `${name} / ${id}: base ${b.ok ? "after" : "not after"}, head ${h.ok ? "after" : "NOT AFTER"}`));
    if (!h.ok) console.log(JSON.stringify(h.result));
  }
}
console.log("-- table in a list, HTML table (converts) and Table with caption (wraps)");
for (const id of ["htmlTable", "tableCaption"]) {
  const { value, start } = parse(NEST[3][1]);
  for (const [who, side] of [["base", base], ["head", head]]) console.log(who, id, JSON.stringify(side.apply(id, value, start, start).result));
}

console.log("\n== C4: the places from CR-746 (§ = where the edit is written)");
const C4 = [
  ["before the first character of the block", "‸- alpha\n- bravo", "\"§- alpha\\n- bravo\""],
  ["before the first character of the second item", "- alpha\n‸- bravo", "\"- alpha\\n- bravo§\""],
  ["blank line between two items", "- alpha\n‸\n- bravo\n\nTail", "\"- alpha\\n\\n- bravo§\\n\\nTail\""],
  ["blank line in a code block", "```\none\n‸\ntwo\n```\n\nTail", "\"```\\none\\n\\ntwo\\n```§\\n\\nTail\""],
  ["blank line after the block", "- alpha\n‸\n\nTail", "\"- alpha\\n§\\n\\nTail\""],
];
for (const [name, marked, want] of C4) {
  for (const [id, arg] of TWO) {
    const h = place(head, id, arg, marked), b = place(base, id, arg, marked);
    console.log(check(h === want, `${name} / ${id}: base ${b} | head ${h}`));
  }
}

console.log("\n== C5: a selection inside a list item");
const C5 = "- alpha\n- br«av»o\n- charlie";
const { value: v5, start: s5, end: e5 } = parse(C5);
for (const [id, arg] of [["details"], ["admonition", "note"], ["dropdown"], ["deflist"], ["math", "display"], ["math", "aligned"], ["figure", "pic.png"]]) {
  const b = base.apply(id, v5, s5, e5, arg), h = head.apply(id, v5, s5, e5, arg);
  console.log(check(b.result === h.result && b.selected === h.selected, `wrapping ${id} ${arg ?? ""}: same as base -> ${JSON.stringify(h.result).slice(0, 90)}`));
}
const m = head.apply("mermaid", v5, s5, e5), ma = head.apply("mermaid", "", 0, 0);
console.log(check(m.result === v5 + "\n\n" + ma.result, `mermaid after the list, selected text unchanged: ${JSON.stringify(m.result.slice(0, 50))}`));

console.log("\n== C6: heading after a list with an HTML line");
for (const [name, marked] of [["<br>", "- a\n\n  <br>\n# Ti‸tle"], ["<div>", "- a\n\n  <div>\n# Ti‸tle"], ["<br>, underlined heading", "- a\n\n  <br>\nTi‸tle\n==="]]) {
  const { value: block, start } = parse(marked);
  for (const [id, arg] of TWO) {
    const h = judge(head, id, arg, block, "", start), b = judge(base, id, arg, block, "", start);
    console.log(check(h.ok && !b.ok, `${name} / ${id}: base ${place(base, id, arg, marked)} | head ${place(head, id, arg, marked)}`));
  }
}

console.log("\n== C7: the renderer: HTML with the sample == HTML without it + the sample alone before the next heading");
(async () => {
  // The renderer comes from the worktree (its ESM imports resolve only there); src/core is the same at both commits.
  const { renderMyst } = require(require("path").join(require("./lib").W, "out/src/core/render/mystRenderer"));
  const html = async (s) => (await renderMyst(s)).html.replace(/ data-(?:okf-footnote-|end-)?line="\d+"/g, "").replace(/\n+/g, "\n");
  for (const [name, marked] of [...ROWS, ...NEST]) {
    const { value: block, start } = parse(marked);
    const lead = block.startsWith("[^n]") ? "x[^n]\n\n" : "";
    const value = `${lead}${block}\n\n## Marker\n`;
    const without = await html(value);
    for (const [id, arg] of TWO) {
      const sample = await html(head.apply(id, "", 0, 0, arg).result);
      const want = without.replace("<h2>Marker", () => `${sample.trimEnd()}\n<h2>Marker`);
      const got = await html(head.apply(id, value, start + lead.length, start + lead.length, arg).result);
      const before = await html(base.apply(id, value, start + lead.length, start + lead.length, arg).result);
      console.log(check(got === want, `${name} / ${id}: head ${got === want ? "block unchanged, sample apart" : "DIFFERS"}; base ${before === want ? "same" : "differs"}`));
    }
  }
  console.log(`\nfailures: ${failures}`);
})();
