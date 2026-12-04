// A list-table that a tab item holds inside each container that widens one written in it.
const run = require("./r2-harness.cjs");
const LT = ["```{list-table}", "* - Alpha", "  - Delta words", "```"];
const TABBED = [":::::{tab-set}", "::::{tab-item} One", ...LT, "::::", ":::::"];
const wrap = (open) => `Intro.\n\n:::::::${open}\n${TABBED.join("\n")}\n:::::::\n`;
const quoted = (head) => `Intro.\n\n${[...head, ...TABBED].map((l) => `> ${l}`).join("\n")}\n\nAfter.\n`;
run([
  ["tab-in-note", wrap("{note}"), "words"],
  ["tab-in-seealso", wrap("{seealso}"), "words"],
  ["tab-in-admonition", wrap("{admonition} T"), "words"],
  ["tab-in-dropdown", wrap("{dropdown} T\n:open:"), "words"],
  ["tab-in-versionadded", wrap("{versionadded} 1.0"), "words"],
  ["tab-in-quote", quoted([]), "words"],
  ["tab-in-alert", quoted(["[!NOTE]"]), "words"],
]);
