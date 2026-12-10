// The places the documented <img> limit names after a blank line or a link definition: is a passage
// of text then the image, or the image alone, really widened or badged there?
const IMG = '<img src="a.png" alt="alt text">';
const img = (from) => ({ from, img: true });
const before = [
  ["linkdef", "[l]: https://e.org\n"],
  ["linkdef-blank", "[l]: https://e.org\n\n"],
  ["fn-blank", "[^1]: first\n\n"],
  ["raw-blank", "<div>raw</div>\n\n"],
];
const wraps = [
  ["note", (b) => "x[^1]\n\n:::{note}\nopening line\n\nsecond words here\n\n" + b + IMG + "\n:::\n", ".admonition"],
  ["dropdown", (b) => "x[^1]\n\n:::{dropdown} T\n:open:\nopening line\n\nsecond words here\n\n" + b + IMG + "\n:::\n", "details"],
  ["item", (b) => "x[^1]\n\n- opening line\n\n  second words here\n\n" + b.replace(/^(?=.)/gm, "  ") + "  " + IMG + "\n\n- next\n", undefined],
];
const out = [];
for (const [bname, b] of before) {
  for (const [wname, wrap, scope] of wraps) {
    out.push([`${wname}-${bname}-text`, wrap(b), img("words here"), scope]);
    out.push([`${wname}-${bname}-alone`, wrap(b), { offsets: IMG }, scope]);
  }
}
module.exports = out;
