// Markdown images at the edges of a block, selected with a real drag: where does the base differ?
"use strict";
const c = (name, source, from, to) => ({ name, source, from, to });
const forms = [];
const img = { img: 0, side: "after" };
const imgS = { img: 0, side: "before" };
const I = "![load graph](a.png)";
const rows = [
  ["lineend", `Intro.\n\nsee ${I}\n\nAfter.\n`], ["linestart", `Intro.\n\n${I} now\n\nAfter.\n`], ["alonepara", `Intro.\n\n${I}\n\nAfter.\n`],
  ["alonecell", `Intro.\n\n| Step | Look |\n| --- | --- |\n| Weekly | ${I} |\n\nAfter.\n`],
  ["aloneitem", `Intro.\n\n- first\n- ${I}\n- last\n\nAfter.\n`], ["alonenote", `Intro.\n\n:::{note}\n${I}\n:::\n\nAfter.\n`],
  ["alonequote", `Intro.\n\n> ${I}\n\nAfter.\n`],
];
for (const [k, source] of rows) {
  forms.push(c(`${k}-endsOnImage`, source, { t: "Intro.", o: 0 }, img));
  forms.push(c(`${k}-startsOnImage`, source, imgS, { t: "After.", o: 5 }));
}
// A drag that ends in the middle of the picture, as a hand does.
forms.push(c("middle-right-end", `Intro.\n\nsee ${I} now\n`, { t: "see ", o: 0 }, { img: 0, side: "midright" }));
forms.push(c("middle-left-start", `Intro.\n\nsee ${I} now\n`, { img: 0, side: "midleft" }, { t: " now", o: 4 }));
module.exports = forms;
