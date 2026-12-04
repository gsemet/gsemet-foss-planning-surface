// A matrix of an `<img>`, an image or a URL alone in a cell, an item, a note, an alert, a definition.
const run = require("./r2-harness.cjs");
const L = (...lines) => lines.join("\n") + "\n";
const I = '<img src="a.png">';
const forms = { img: [I, "img#0|after"], md: ["![alt](a.png)", "img#0|after"], url: ["https://e.org/x", "https://e.org/x"], auto: ["<https://e.org/x>", "https://e.org/x"], imgA: ['<a href="b.md"><img src="a.png"></a>', "img#0|after"] };
const places = {
  lt: (v) => L("Intro.", "", ":::{list-table}", "* - A", "  - lead", "* - D", "  - " + v, ":::", "", "After."),
  ltHead: (v) => L("Intro.", "", ":::{list-table}", ":header-rows: 1", "", "* - lead", "  - " + v, "* - D", "  - C", ":::", "", "After."),
  ltQuote: (v) => L("Intro.", "", "> :::{list-table}", "> * - lead", ">   - " + v, "> :::", "", "After."),
  ltNote: (v) => L("Intro.", "", "::::{note}", ":::{list-table}", "* - lead", "  - " + v, ":::", "::::", "", "After."),
  ltNestedList: (v) => L("Intro.", "", ":::{list-table}", "* - lead", "    - " + v, "  - C", ":::", "", "After."),
  ltTwoBlocks: (v) => L("Intro.", "", ":::{list-table}", "* - lead", "  - top", "", "    " + v, ":::", "", "After."),
  pipe: (v) => L("Intro.", "", "| lead | B |", "| --- | --- |", "| " + v + " | C |"),
  item: (v) => L("Intro.", "", "- lead", "- " + v, "- three"),
  num: (v) => L("Intro.", "", "1. lead", "2. " + v, "3. three"),
  nested: (v) => L("Intro.", "", "- lead", "  - " + v, "- three"),
  quoteItem: (v) => L("Intro.", "", "> - lead", "> - " + v, "> - three"),
  note: (v) => L("Intro.", "", ":::{note}", "lead", "", v, ":::", "", "After."),
  noteTitled: (v) => L("lead.", "", ":::{admonition} T", v, ":::", "", "After."),
  alert: (v) => L("lead.", "", "> [!NOTE]", "> " + v, "", "After."),
  alertItem: (v) => L("> [!NOTE]", "> - lead", "> - " + v, "", "After."),
  def: (v) => L("lead", ": " + v, "", "After."),
};
const cases = [];
for (const [place, source] of Object.entries(places)) {
  for (const [form, [text, to]] of Object.entries(forms)) cases.push([`${place}-${form}`, source(text), "lead", to]);
}
run(cases.filter(([name]) => !process.env.ONLY || name.match(process.env.ONLY)));
