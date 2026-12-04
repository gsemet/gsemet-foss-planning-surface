// Round 11, minor: bracketed words after "!" with and without a reference definition, as page selections.
"use strict";
const t = (text, n, at) => ({ t: text, n, at });
const cases = [];
const add = (name, source, from, to) => cases.push({ name, source, from, to });
add("ref undefined: to the last word", "Really![citation needed] ok.\n", t("Really"), t("needed"));
add("ref undefined: from the last word", "Really![citation needed] ok.\n", t("needed"), t("ok"));
add("ref undefined: the words", "Really![citation needed] ok.\n", t("citation"), t("needed"));
add("ref undefined, collapsed", "Wow![sic][] more.\n", t("Wow"), t("sic"));
add("ref undefined in a list item", "- Really![citation needed] ok.\n- two\n", t("Really"), t("needed"));
add("ref undefined in a table", "| A | B |\n| --- | --- |\n| Really![citation needed] ok. | z |\n", t("Really"), t("needed"));
add("ref defined: over the image", "See ![the pic] now.\n\n[the pic]: a.png\n", t("See"), t("now"));
module.exports = cases;
