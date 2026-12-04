// Probe gaps and follow-ups of widen.cjs: open dropdown, scripted ranges on images, mid-line words.
"use strict";
const c = (name, source, from, to) => ({ name, source, from, to });
const p = (name, source, from, to) => ({ ...c(name, source, from, to), prog: true });
const forms = [];
const img = { img: 0, side: "after" };
const lt = ":::{list-table}\n* - Step\n  - Look\n* - Login\n  - here now\n:::";
const lt2 = "```{list-table}\n* - Step\n  - Look\n* - Login\n  - here now\n```";
const sel = [{ t: "here now", o: 0 }, { t: "here now", o: 4 }];
forms.push(c("G-open-dropdown-img", "Intro.\n\n:::{dropdown} T\n:open:\nsee ![alt](a.png) now\n:::\n", { t: "see ", o: 0 }, img));
forms.push(c("G-open-dropdown-url", "Intro.\n\n:::{dropdown} T\n:open:\nsee https://example.com/x now\n:::\n", { t: "see ", o: 0 }, { t: "https:/", o: 6 }));
forms.push(c("G-open-dropdown-lt", `Intro.\n\n::::{dropdown} T\n:open:\n${lt}\n::::\n`, ...sel));
forms.push(c("G-open-dropdown-tabitem-lt", `Intro.\n\n:::::{dropdown} T\n:open:\n::::{tab-set}\n:::{tab-item} A\n${lt2}\n:::\n::::\n:::::\n`, ...sel));
forms.push(p("G-dl-htmlimg-later", 'Middle text.\n\nTerm\n: First.\n\n    <img src="a.png">\n', { t: "Middle text.", o: 0 }, { img: 0 }));
forms.push(p("G-fn-htmlimg-later", 'x[^1]\n\nMiddle text.\n\n[^1]: First.\n\n    <img src="a.png">\n', { t: "Middle text.", o: 0 }, { img: 0 }));
forms.push(c("G-p-center-end-inside", 'Intro.\n\n<p align="center">hello world</p>\n\nAfter.\n', { t: "Intro.", o: 0 }, { t: "hello world", o: 5 }));
forms.push(c("G-p-center-alone", 'Intro.\n\n<p align="center">hello world</p>\n\nAfter.\n', { t: "hello world", o: 6 }, { t: "hello world", o: 11 }));
// words that do not start a block, in containers
for (const [k, open] of [["topic", "topic} T"], ["sidebar", "sidebar} T"], ["card", "card} T"]]) {
  forms.push(c(`G-lt-${k}`, `Intro.\n\n:::::{${open}\n${lt}\n:::::\n`, ...sel));
}
forms.push(c("G-lt-tabitem", `Intro.\n\n::::{tab-set}\n:::{tab-item} A\n${lt2}\n:::\n::::\n`, ...sel));
forms.push(c("G-lt-griditem", `Intro.\n\n:::::{grid} 1\n::::{grid-item}\n${lt}\n::::\n:::::\n`, ...sel));
forms.push(c("G-img-tabitem-second", "Intro.\n\n::::{tab-set}\n:::{tab-item} A\nfirst words\n\nsee ![alt](a.png) now\n:::\n::::\n", { t: "see ", o: 0 }, img));
const mid = (name, source) => forms.push(c(name, source, { t: "plain words", o: 6 }, { t: "plain words", o: 11 }));
mid("G-backslash-para-div", "Intro.\n\nends with plain words\\\n<div>raw</div>\n\nAfter.\n");
mid("G-backslash-para", "Intro.\n\nends with plain words\\\n\nAfter.\n");
mid("G-para-div", "Intro.\n\nends with plain words\n<div>raw</div>\n\nAfter.\n");
mid("G-backslash-row", ":::{list-table}\n* - x\n  - with plain words\\\n* - two\n  - z\n:::\n");
// blocks inside a later indented part of a footnote
mid("G-fn-later-table-mid", "x[^1]\n\nMiddle.\n\n[^1]: First note.\n\n    | H | I |\n    | - | - |\n    | y | cell plain words |\n");
mid("G-fn-later-table-twotoken", "x[^1]\n\nMiddle.\n\n[^1]: First note here.\n\n    Between.\n\n    | H | I |\n    | - | - |\n    | y | cell plain words |\n");
mid("G-fn-later-listtable", "x[^1]\n\nMiddle.\n\n[^1]: First note.\n\n    :::{list-table}\n    * - y\n      - cell plain words\n    :::\n");
mid("G-fn-later-note", "x[^1]\n\nMiddle.\n\n[^1]: First note.\n\n    :::{note}\n    cell plain words\n    :::\n");
mid("G-fn-first-table", "x[^1]\n\nMiddle.\n\n[^1]: | H | I |\n    | - | - |\n    | y | cell plain words |\n");
mid("G-list-later-table", "- item first\n\n    | H | I |\n    | - | - |\n    | y | cell plain words |\n");
module.exports = forms;
