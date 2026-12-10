// The PR's two Known gaps: an image-only passage closing a directive after some neighbours (a), and
// two footnote definition forms followed by an <img> tag (b). Each with the tag alone (offsets, as a
// moved comment) and with words then the tag selected in the preview.
const IMG = '<img src="a.png" alt="alt text">';
const img = (from) => ({ from, img: true });
const note = (b) => "x[^1]\n\n:::{note}\nopening line\n\n" + b + IMG + "\n:::\n\n[^1]: n\n";
const dropdown = (b) => "x\n\n:::{dropdown} T\n:open:\nopening line\n\n" + b + IMG + "\n:::\n";
const card = (b) => "x\n\n:::{card} T\nopening line\n\n" + b + IMG + "\n:::\n";
const out = [];
const neighbours = [
  ["table", "| a | b |\n| --- | --- |\n| 1 | 2 |\n\n"],
  ["rule", "***\n\n"],
  ["percent", "% hidden\n\n"],
  ["target", "(tgt)=\n"],
  ["math-blank", "$$\nx = y\n$$\n\n"],
  ["plain-blank", "plain words\n\n"],
];
for (const [name, b] of neighbours) {
  out.push([`a-note-${name}-alone`, note(b), { offsets: IMG }, ".admonition"]);
}
out.push(["a-dropdown-table-alone", dropdown(neighbours[0][1]), { offsets: IMG }, "details"]);
out.push(["a-card-table-alone", card(neighbours[0][1]), { offsets: IMG }, ".sd-card"]);
out.push(["a-note-table-text", "x[^1]\n\n:::{note}\nopening line\n\n| a | b |\n| --- | --- |\n| 1 | 2 |\n\nlast words here\n\n" + IMG + "\n:::\n\n[^1]: n\n", img("words here"), ".admonition"]);
const defs = [
  ["heading", "[^1]: ## Title\n"],
  ["heading-later", "[^1]: first\n\n    ## Title\n"],
  ["indented-fence", "[^1]: first\n\n        code\n"],
  ["fence-in-def", "[^1]: first\n\n    ```\n    code\n    ```\n"],
  ["rule", "[^1]: first\n\n    ***\n"],
];
for (const [name, d] of defs) {
  const src = "x[^1]\n\n:::{note}\nopening line\n\nsecond words here\n\n" + d + IMG + "\n:::\n";
  out.push([`b-note-${name}-text`, src, img("words here"), ".admonition"]);
  out.push([`b-note-${name}-alone`, src, { offsets: IMG }, ".admonition"]);
  const top = "x[^1]\n\nsecond words here\n\n" + d + IMG + "\n\nafter words\n";
  out.push([`b-top-${name}-text`, top, img("words here")]);
  out.push([`b-top-${name}-alone`, top, { offsets: IMG }]);
}
module.exports = out;
