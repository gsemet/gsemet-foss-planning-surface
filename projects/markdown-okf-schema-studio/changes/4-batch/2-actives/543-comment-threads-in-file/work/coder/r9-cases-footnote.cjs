// Round 9: a footnote definition whose whole body has no space reads as a link reference definition
// in a plain CommonMark reader; with a space it does not. Plain text and images, both ways.
"use strict";
module.exports = [
  { name: "one word", source: "x[^1]\n\n[^1]: Plain.\n", from: "Plain." },
  { name: "two words", source: "x[^1]\n\n[^1]: Plain text.\n", from: "Plain text." },
  { name: "image, alt without space", source: "x[^1]\n\n[^1]: ![alt](a.png)\n", from: "alt" },
  { name: "image, alt with a space", source: "x[^1]\n\n[^1]: ![alt text](a.png)\n", from: "alt text" },
  { name: "autolink alone", source: "x[^1]\n\n[^1]: <https://example.com/x>\n", from: "example" },
];
