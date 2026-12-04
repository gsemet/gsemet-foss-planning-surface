// Round 5: the balance quirk seen in one Copy as Markdown difference, with and without a lazy line.
"use strict";
module.exports = [
  ["plain-quote", "Intro.\n\n- > deeper words\n  > like this.\n\nAfter.\n", [["this.", "After."]]],
  ["lazy-quote", "Intro.\n\n- > deeper words\n[^1]: like this.\n\nAfter.\n", [["this.", "After."]]],
  ["lazy-plain", "Intro.\n\n- > deeper words\nlike this.\n\nAfter.\n", [["this.", "After."]]],
];
