// A line written directly under a block: block x line x indent x what follows. Caret in the block.
// "keeps" = the HTML with the sample, the sample's own HTML taken out, equals the HTML without it
// (no block cut, no id moved). Head and base.
const { base, head, parse, place } = require("./lib");
const { renderMyst } = head.m("core/render/mystRenderer");
const html = async (s) => (await renderMyst(s)).html.replace(/ data-(?:okf-footnote-|end-|okf-label-)?line="\d+"/g, "").replace(/\n+/g, "\n");
const BLOCKS = [
  ["list", "- a‸a"], ["ordered", "1. a‸a"], ["nested list", "- aa\n  - b‸b"], ["quote", "> a‸a"],
  ["alert", "> [!NOTE]\n> a‸a"], ["table", "| a |\n| - |\n| b‸b |"], ["footnote", "[^1]: n‸n"],
  ["table in list", "- | a |\n  | - |\n  | b‸b |"], ["list+table", "- x\n\n  | a |\n  | - |\n  | b‸b |"],
  ["list in quote", "> - a‸a"], ["quote in list", "- > a‸a"], ["list with lazy", "- a‸a\nlazy"],
  ["quote with lazy", "> a‸a\nlazy"], ["definition list", "Term\n: de‸f"],
  ["list in note", ":::{note}\n- a‸a"], ["table in note", ":::{note}\n| a |\n| - |\n| b‸b |"],
];
const LINES = ["(x)=", "(x)=  ", "(a|b)=", "(x@y.z/w:q+r)=", "(x y)=", "(x, y)=", "(été)=", "()="];
const FOLLOW = [["heading", "\n# Head\n"], ["blank, text", "\n\nZed.\n"], ["text", "\nZed.\n"], ["end", "\n"]];
const IDS = [["mermaid"], ["math", "display"]];
(async () => {
  const sampleHtml = {};
  for (const [id, arg] of IDS) sampleHtml[id] = (await html(head.apply(id, "", 0, 0, arg).result)).trim();
  let total = 0;
  const bad = [];
  for (const [name, block] of BLOCKS) {
    for (const line of LINES) {
      const target = /^\([a-zA-Z0-9|@<>*./_\-+:]+\)=/.test(line);
      for (let indent = 0; indent <= (line === "(x)=" ? 4 : 0); indent += 1) {
        for (const [fname, follow] of FOLLOW) {
          const marked = `${block}\n${" ".repeat(indent)}${line}${follow}` + (name.endsWith("in note") ? ":::\n" : "") + (name === "footnote" ? "\nx[^1]\n" : "");
          const { value, start } = parse(marked);
          const without = await html(value);
          for (const [id, arg] of IDS) {
            total += 1;
            const keeps = async (side) => (await html(side.apply(id, value, start, start, arg).result))
              .replace(sampleHtml[id], "").replace(/\n+/g, "\n").trim() === without.trim();
            if (!(await keeps(head))) {
              bad.push({ name, line, indent, fname, id, target, base: (await keeps(base)) ? "keeps" : "changes", to: place(head, id, arg, marked) });
            }
          }
        }
      }
    }
  }
  console.log(`cases: ${total}, head changes the old content in ${bad.length}`);
  for (const b of bad) if (b.id === "mermaid") console.log(`${b.target ? "TARGET" : "non-target"} | ${b.name} | ${JSON.stringify(b.line)} indent ${b.indent} | ${b.fname} | base ${b.base} | head ${b.to}`);
  console.log("done");
})();
