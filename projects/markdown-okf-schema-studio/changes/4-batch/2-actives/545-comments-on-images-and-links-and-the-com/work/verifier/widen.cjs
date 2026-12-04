// Variants of the fixed forms that no limit names: is the highlight still the selection, or wider?
"use strict";
const c = (name, source, from, to) => ({ name, source, from, to });
const forms = [];
const img = { img: 0, side: "after" };
const imgS = { img: 0, side: "before" };
const see = { t: "see ", o: 0 };
const toNow = { t: " now", o: 4 };
const both = (name, source) => {
  forms.push(c(`${name}-end`, source, see, img));
  forms.push(c(`${name}-start`, source, imgS, toNow));
};
both("img-title", 'Intro.\n\nsee ![alt](a.png "A title") now\n');
both("img-ref", "Intro.\n\nsee ![alt][pic] now\n\n[pic]: a.png\n");
both("img-linked", "Intro.\n\nsee [![alt](a.png)](https://example.com) now\n");
both("img-strong", "Intro.\n\nsee **![alt](a.png)** now\n");
both("img-heading", "## see ![alt](a.png) now\n\nText.\n");
both("img-emptyalt", "Intro.\n\nsee ![](a.png) now\n");
both("img-bracketalt", "Intro.\n\nsee ![a [b] c](a.png) now\n");
both("img-angledest", "Intro.\n\nsee ![alt](<a.png>) now\n");
both("img-parendest", "Intro.\n\nsee ![alt](a.png?x=(1)) now\n");
both("img-wrapped", "Intro.\n\nsee ![load\ngraph](a.png) now\n");
both("htmlimg-gt", 'Intro.\n\nsee <img src="a.png" alt="a > b"> now\n');
both("htmlimg-selfclose", 'Intro.\n\nsee <img src="a.png" /> now\n');
both("htmlimg-upper", 'Intro.\n\nsee <IMG SRC="a.png"> now\n');
both("htmlimg-wrapped", 'Intro.\n\nsee <img src="a.png"\nalt="x"> now\n');
both("img-alert", "Intro.\n\n> [!NOTE]\n> see ![alt](a.png) now\n");
both("img-nestedquote", "Intro.\n\n> > see ![alt](a.png) now\n");
both("img-quotelist", "Intro.\n\n> - see ![alt](a.png) now\n> - other\n");
both("img-nestedlist", "Intro.\n\n- top\n  - see ![alt](a.png) now\n  - other\n");
both("img-tasklist", "Intro.\n\n- [ ] see ![alt](a.png) now\n- [x] other\n");
both("img-dropdown", "Intro.\n\n:::{dropdown} T\nsee ![alt](a.png) now\n:::\n");
both("img-tabitem", "Intro.\n\n::::{tab-set}\n:::{tab-item} A\nsee ![alt](a.png) now\n:::\n::::\n");
both("img-deflist", "Term\n: see ![alt](a.png) now\n");
both("img-fnfirst", "x[^1]\n\nMiddle.\n\n[^1]: see ![alt](a.png) now\n");
both("img-baretable", "Intro.\n\nStep | Look\n--- | ---\nWeekly | see ![alt](a.png) now\n");
both("img-quotedtable", "Intro.\n\n> | Step | Look |\n> | --- | --- |\n> | Weekly | see ![alt](a.png) now |\n");
both("img-listtable", ":::{list-table}\n* - Step\n  - Look\n* - Weekly\n  - see ![alt](a.png) now\n:::\n");
both("img-crlf", "Intro.\r\n\r\n- see ![alt](a.png) now\r\n- other\r\n");
const U = "https://example.com/a_b?x=1&y=2#z";
for (const [name, source, shown] of [
  ["url-query", `see ${U} now\n`, U], ["url-period", "see https://example.com/x. now\n", "https://example.com/x"],
  ["url-parens", "see (https://example.com/x) now\n", "https://example.com/x"],
  ["url-strong", "see **https://example.com/x** now\n", "https://example.com/x"],
  ["url-linktext", "see [https://example.com/x](doc.md) now\n", "https://example.com/x"],
  ["url-heading", "## see https://example.com/x now\n", "https://example.com/x"],
  ["url-mailto", "see <mailto:ada@example.com> now\n", "mailto:ada@example.com"],
  ["url-bare-email", "see ada@example.com now\n", "ada@example.com"],
  ["url-www-path", "see www.example.com/a_b now\n", "www.example.com/a_b"],
  ["url-unicode", "see https://example.com/café now\n", "https://example.com/caf"],
  ["url-listtable", ":::{list-table}\n* - Step\n  - Look\n* - Weekly\n  - see https://example.com/x now\n:::\n", "https://example.com/x"],
  ["url-fnfirst", "x[^1]\n\nMiddle.\n\n[^1]: see https://example.com/x now\n", "https://example.com/x"],
  ["url-baretable", "Step | Look\n--- | ---\nWeekly | see https://example.com/x now\n", "https://example.com/x"]]) {
  forms.push(c(`${name}-end`, source, see, { t: shown.startsWith("mailto") ? "ada@" : shown.slice(0, 7), o: 6 }));
}
// words in later indented paragraphs that the limits do not name
const fn = (body) => `x[^1]\n\nMiddle.\n\n[^1]: First note.\n\n${body}\n`;
const dl = (body) => `Term\n: First text.\n\n${body}\n`;
const words = (name, source, t = "plain words") => forms.push(c(name, source, { t, o: 0 }, { t, o: 5 }));
const mid = (name, source, t) => forms.push(c(name, source, { t, o: 6 }, { t, o: 11 }));
for (const [host, wrap] of [["fn", fn], ["dl", dl]]) {
  mid(`later-bold-${host}`, wrap("    Some **bold** and plain words here"), " and plain words here");
  mid(`later-afterlink-${host}`, wrap("    A [link](x.md) then plain words here"), " then plain words here");
  mid(`later-code-${host}`, wrap("    A `code` then plain words here"), " then plain words here");
  mid(`later-twolines-${host}`, wrap("    First line of it\n    again plain words here"), "again plain words here");
  mid(`later-third-${host}`, wrap("    Second one.\n\n    Third plain words here"), "Third plain words here");
  mid(`later-list-${host}`, wrap("    - item plain words here\n    - other"), "item plain words here");
  mid(`later-quote-${host}`, wrap("    > quote plain words here"), "quote plain words here");
  mid(`later-table-${host}`, wrap("    | H | I |\n    | - | - |\n    | cell plain words here | y |"), "cell plain words here");
  mid(`later-eight-${host}`, wrap("        verbatim code words here"), "verbatim code words here");
}
words("backslash-before-div", "Intro.\n\nends with plain words\\\n<div>raw</div>\n\nAfter.\n");
words("csvtable", "```{csv-table}\nplain words, b\n```\n");
words("csvtable-topic", ":::{topic} T\n```{csv-table}\nplain words, b\n```\n:::\n");
words("lt-topic", ":::::{topic} T\n:::{list-table}\n* - plain words\n  - b\n:::\n:::::\n");
words("lt-sidebar", ":::::{sidebar} T\n:::{list-table}\n* - plain words\n  - b\n:::\n:::::\n");
words("lt-griditem", ":::::{grid} 1\n::::{grid-item}\n:::{list-table}\n* - plain words\n  - b\n:::\n::::\n:::::\n");
words("lt-card", "::::{card} T\n:::{list-table}\n* - plain words\n  - b\n:::\n::::\n");
words("lt-tabitem", "::::{tab-set}\n:::{tab-item} A\n```{list-table}\n* - plain words\n  - b\n```\n:::\n::::\n");
words("lt-inlist", "- item\n\n  :::{list-table}\n  * - plain words\n    - b\n  :::\n");
module.exports = forms;
