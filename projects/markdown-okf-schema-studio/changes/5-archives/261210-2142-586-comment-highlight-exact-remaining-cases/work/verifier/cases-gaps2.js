// Gap (b) with a selection that starts on the image and runs into the words after it.
const IMG = '<img src="a.png" alt="alt text">';
const how = { from: null, to: "after" };
const out = [];
const defs = [
  ["heading", "[^1]: ## Title\n"],
  ["indented-fence", "[^1]: first\n\n        code\n"],
  ["rule", "[^1]: first\n\n    ***\n"],
];
for (const [name, d] of defs) {
  out.push([`b-top-${name}-img-then-text`, "x[^1]\n\nsecond words here\n\n" + d + IMG + "\n\nafter words\n", how]);
  out.push([`b-note-${name}-img-then-text`, "x[^1]\n\n:::{note}\nopening line\n\n" + d + IMG + "\n:::\n\nafter words\n", how]);
}
module.exports = out;
