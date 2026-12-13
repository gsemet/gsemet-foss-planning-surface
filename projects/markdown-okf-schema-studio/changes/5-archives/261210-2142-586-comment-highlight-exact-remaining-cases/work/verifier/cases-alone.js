// The passage is the <img> tag alone (a source range), in the places the documented limit names.
const IMG = '<img src="a.png" alt="alt text">';
const places = require("./cases-limits.js").filter(([name]) => name.startsWith("img-") && !name.includes("quote-end"));
const a = places.map(([name, source, , scope]) => [name, source, { offsets: IMG }, scope]);
a.push(["img-end-note-plain", ":::{note}\nwords first\n\n" + IMG + "\n:::\n", { offsets: IMG }, ".admonition"]);
a.push(["img-end-note-comment", ":::{note}\nwords first\n\n<!-- c -->\n" + IMG + "\n:::\n", { offsets: IMG }, ".admonition"]);
a.push(["img-end-note-math", ":::{note}\nwords first\n\n$$\nx = 1\n$$\n" + IMG + "\n:::\n", { offsets: IMG }, ".admonition"]);
a.push(["img-only-note", ":::{note}\n" + IMG + "\n:::\n\nAfter.\n", { offsets: IMG }, ".admonition"]);
a.push(["img-only-alert", "> [!NOTE]\n> " + IMG + "\n\nAfter.\n", { offsets: IMG }, ".markdown-alert, .admonition"]);
a.push(["img-end-note-after-math-blank", ":::{note}\nwords first\n\n$$\nx = 1\n$$\n\n" + IMG + "\n:::\n", { offsets: IMG }, ".admonition"]);
a.push(["img-end-note-after-percent", ":::{note}\nwords first\n\n% c\n" + IMG + "\n:::\n", { offsets: IMG }, ".admonition"]);
a.push(["img-end-note-after-target", ":::{note}\nwords first\n\n(tgt)=\n" + IMG + "\n:::\n", { offsets: IMG }, ".admonition"]);
a.push(["img-end-dropdown-after-rule", ":::{dropdown} T\n:open:\nwords first\n\n***\n" + IMG + "\n:::\n", { offsets: IMG }, "details"]);
a.push(["img-end-card-after-table", ":::{card}\n| a |\n| - |\n| b |\n\n" + IMG + "\n:::\n", { offsets: IMG }, ".sd-card, .myst-card"]);
a.push(["img-end-def-heading", ":::{note}\n[^1]: first\n\n    ## H\n" + IMG + "\n:::\n\nx[^1]\n", { offsets: IMG }, ".admonition"]);
a.push(["img-end-def-fence", "x[^1]\n\n:::{note}\nwords first\n\n[^1]: first\n\n    ```\n    code\n    ```\n" + IMG + "\n:::\n", { offsets: IMG }, ".admonition"]);
a.push(["img-end-def-rule", "x[^1]\n\n:::{note}\nwords first\n\n[^1]: first note\n\n    ***\n" + IMG + "\n:::\n", { offsets: IMG }, ".admonition"]);
module.exports = a;
