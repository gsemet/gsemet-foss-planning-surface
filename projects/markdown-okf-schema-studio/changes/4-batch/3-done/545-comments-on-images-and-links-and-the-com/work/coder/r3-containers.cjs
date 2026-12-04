// Which containers widen a comment on words of a list-table written inside them (real selection).
const run = require("./r2-harness.cjs");
const LT = ":::{list-table}\n* - Alpha\n  - Beta\n* - Gamma\n  - Delta words\n:::";
const wrap = (open, close = "::::") => `Intro.\n\n${open}\n${LT}\n${close}\n\nAfter.\n`;
const names = ["note", "tip", "hint", "important", "warning", "caution", "danger", "error", "attention", "seealso"];
const cases = names.map((n) => [n, wrap(`::::{${n}}`)]);
cases.push(
  ["admonition", wrap("::::{admonition} T")],
  ["admonition-class-dropdown", wrap("::::{admonition} T\n:class: dropdown")],
  ["dropdown", wrap("::::{dropdown} T\n:open:")],
  ["versionadded", wrap("::::{versionadded} 1.0")],
  ["versionchanged", wrap("::::{versionchanged} 1.0")],
  ["deprecated", wrap("::::{deprecated} 1.0")],
  ["topic", wrap("::::{topic} T")],
  ["sidebar", wrap("::::{sidebar} T")],
  ["margin", wrap("::::{margin}")],
  ["div", wrap("::::{div}")],
  ["container", wrap("::::{container}")],
  ["card", wrap("::::{card} T")],
  ["grid-item", wrap(":::::{grid} 1\n::::{grid-item}", "::::\n:::::")],
  ["grid-item-card", wrap(":::::{grid} 1\n::::{grid-item-card} T", "::::\n:::::")],
  ["tab-item", wrap(":::::{tab-set}\n::::{tab-item} One", "::::\n:::::")],
  ["figure", `Intro.\n\n::::{figure}\n${LT}\n\nCap.\n::::\n`],
  ["epigraph", wrap("::::{epigraph}")],
  ["pull-quote", wrap("::::{pull-quote}")],
  ["highlights", wrap("::::{highlights}")],
  ["compound", wrap("::::{compound}")],
  ["exercise", wrap("::::{exercise}")],
  ["solution", wrap("::::{solution} x")],
  ["prf-theorem", wrap("::::{prf:theorem} T")],
  ["prf-proof", wrap("::::{prf:proof}")],
  ["list-item", `Intro.\n\n- item\n\n  :::{list-table}\n  * - Alpha\n    - Delta words\n  :::\n`],
  ["definition", `Intro.\n\nTerm\n: Def.\n\n  :::{list-table}\n  * - Alpha\n    - Delta words\n  :::\n`],
  ["footnote", "x[^1]\n\n[^1]: Note text.\n\n    :::{list-table}\n    * - Alpha\n      - Delta words\n    :::\n"],
  ["quote", `Intro.\n\n> :::{list-table}\n> * - Alpha\n>   - Delta words\n> :::\n\nAfter.\n`],
  ["alert", `Intro.\n\n> [!NOTE]\n> :::{list-table}\n> * - Alpha\n>   - Delta words\n> :::\n\nAfter.\n`],
  ["top-level", `Intro.\n\n${LT}\n`],
);
run(cases.map(([name, source]) => [name, source, "words"]));
