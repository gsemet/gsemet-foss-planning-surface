// A sample of each limit that came with the cut (Known gaps of the PR body, "Known limits" of the user
// documentation). Names: W-* must widen to the block, E-* is said to take exact markers.
"use strict";
const forms = [];
const add = (name, source, text, to) => forms.push({ name, source, from: { t: text, o: 0 }, to: to ?? { t: text, o: text.length } });
const after = (def) => `x[^1]\n\nMiddle text.\n\n${def}\n`;
const dl = (def) => `Middle text.\n\nTerm\n${def}\n`;
add("W-later-heading-fn", after("[^1]: First note.\n\n    ## Head title"), "Head title");
add("W-later-heading-dl", dl(": First.\n\n    ## Head title"), "Head title");
add("W-later-para-dl", dl(": First.\n\n    Second plain words here"), "plain words");
add("W-fn-words", after("[^1]: The first note."), "first note");
add("W-tight-two-lines", "Intro.\n\n- first line words\n  second line words\n- other\n", "line words");
add("W-tight-two-lines-quote", "Intro.\n\n> - first line words\n>   second line words\n> - other\n", "line words");
add("W-table-no-pipes", "Intro.\n\nAlpha | Beta\n--- | ---\nbravo | charlie\n", "charlie");
add("W-table-quote", "Intro.\n\n> | alpha | bravo |\n> | --- | --- |\n> | charlie | delta |\n", "charlie");
add("W-table-alert", "Intro.\n\n> [!NOTE]\n> | alpha | bravo |\n> | --- | --- |\n> | charlie | delta |\n", "charlie");
add("W-math-top", "Intro.\n\nplain words\n$$\nx = 1\n$$\n", "plain words");
add("W-math-quote", "Intro.\n\n> plain words\n> $$\n> x = 1\n> $$\n", "plain words");
for (const k of ["note}", "warning}", "dropdown} T\n:open:"]) {
  add(`W-math-${k.split("}")[0]}`, `Intro.\n\n:::{${k}\nplain words\n$$\nx = 1\n$$\n:::\n`, "plain words");
}
add("W-math-dl", dl(": plain words\n  $$\n  x = 1\n  $$"), "plain words");
add("W-math-fn", after("[^1]: plain words\n    $$\n    x = 1\n    $$"), "plain words");
add("W-math-loose", "Intro.\n\n- plain words\n  $$\n  x = 1\n  $$\n\n- other\n", "plain words");
add("W-math-second-para", "Intro.\n\n- first\n\n  plain words\n  $$\n  x = 1\n  $$\n", "plain words");
add("E-math-tight", "Intro.\n\n- plain words\n  $$\n  x = 1\n  $$\n- other\n", "plain words");
add("E-math-tight-nested", "Intro.\n\n- top\n  - plain words\n    $$\n    x = 1\n    $$\n  - other\n", "plain words");
add("E-math-tight-quote", "Intro.\n\n> - plain words\n>   $$\n>   x = 1\n>   $$\n> - other\n", "plain words");
add("W-heading-after-item", "Intro.\n\n1. item\n\n    ## Head title\n", "Head title");
add("W-target-item", "Intro.\n\n- one\n\n  (tgt)=\n  alpha words\n", "alpha words");
add("W-target-quote", "Intro.\n\n> one\n>\n> (tgt)=\n> alpha words\n", "alpha words");
add("W-target-note", "Intro.\n\n:::{note}\none\n\n(tgt)=\nalpha words\n:::\n", "alpha words");
add("W-backslash-line", "Intro.\n\nplain words\\\n\nAfter.\n", "words\\", { t: "words\\", o: 6 });
add("W-div-across", "Intro.\n\n<div>hello world</div>\n\nAfter.\n", "Intro.", { t: "After.", o: 5 });
add("W-lt-backslash-other-cell", "Intro.\n\n:::{list-table}\n* - x\n  - y\\\n* - two words\n  - z\n:::\n", "two words");
const tick = (name, body, text, to, kind = "note") => forms.push({ name, source: `Intro.\n\n\`\`\`{${kind}}\n${body}\n\`\`\`\n`, from: text, to });
tick("W-tick-url-inside", "see https://e.org/x now words", { t: "see", o: 0 }, { t: "https://e.org", o: 8 });
tick("W-tick-url-from", "see https://e.org/x now words", { t: "https://e.org", o: 8 }, { t: "now words", o: 3 });
tick("W-tick-img-own", "![x](a.png)\n\nafter words", { img: 0, side: "before" }, { t: "after words", o: 5 });
tick("W-tick-img-title-wrapped", "see ![x](a.png\n\"t\") now words", { t: "now words", o: 0 }, { t: "now words", o: 9 });
tick("E-tick-plain-words", "alpha beta gamma", { t: "alpha beta", o: 6 }, { t: "alpha beta", o: 10 });
add("W-html-table", "Intro.\n\n<table><tr><td>alpha beta</td></tr></table>\n\nAfter.\n", "alpha beta");
module.exports = forms;
