// SwRS-TABLE-015 S4 (the table actions used to move past the table with afterTable, now removed):
// pipe, list-table and HTML tables in several shapes, base against head. § = where the edit is written.
const { base, head, place } = require("./lib");
const CASES = [
  ["pipe, no outer pipes", "a | b\n--|--\n1‸ | 2\n\ntail"],
  ["pipe, directly under text", "text\n| a |\n| - |\n| 1‸ |\n\ntail"],
  ["pipe, text directly after", "| a |\n| - |\n| 1‸ |\nmore\n\ntail"],
  ["pipe, caret in the header", "| a‸ |\n| - |\n| 1 |\n\ntail"],
  ["pipe, in a quote", "> | a |\n> | - |\n> | 1‸ |\n\ntail"],
  ["pipe, in a note", ":::{note}\n| a |\n| - |\n| 1‸ |\n:::\n\ntail"],
  ["pipe, in {table}", ":::{table} T\n\n| a |\n| - |\n| 1‸ |\n:::\n\ntail"],
  ["pipe, on the line of a list marker", "- | a |\n  | - |\n  | 1‸ |\n\ntail"],
  ["pipe, in a definition", "Term\n: | a |\n  | - |\n  | 1‸ |\n\ntail"],
  ["list-table", "```{list-table}\n* - a‸\n  - b\n\n* - c\n  - d\n```\n\ntail"],
  ["list-table in a list", "- x\n\n  ```{list-table}\n  * - a‸\n  ```\n\ntail"],
  ["list-table colon fence", ":::{list-table}\n* - a‸\n\n* - c\n:::\n\ntail"],
  ["HTML table, no blank line", "<table>\n<tr><td>a‸</td></tr>\n<tr><td>b</td></tr>\n</table>\n\ntail"],
  ["HTML table with a blank line, caret above it", "<table>\n<tr><td>a‸</td></tr>\n\n<tr><td>b</td></tr>\n</table>\n\ntail"],
  ["HTML table with a blank line, caret below it", "<table>\n<tr><td>a</td></tr>\n\n<tr><td>b‸</td></tr>\n</table>\n\ntail"],
  ["HTML table with a blank line, in a list", "- x\n\n  <table>\n  <tr><td>a‸</td></tr>\n\n  <tr><td>b</td></tr>\n  </table>\n\ntail"],
  ["HTML table indented cells and blank line", "<table>\n  <thead>\n    <tr><th>a‸</th></tr>\n  </thead>\n\n  <tbody>\n    <tr><td>b</td></tr>\n  </tbody>\n</table>\n\ntail"],
];
for (const [name, marked] of CASES) {
  for (const id of ["table", "htmlTable", "tableCaption", "mermaid"]) {
    const arg = id === "table" ? "2x2" : undefined;
    const b = place(base, id, arg, marked), h = place(head, id, arg, marked);
    console.log(`${b === h ? "same" : "DIFF"} ${name} [${id}]\n  base ${b}\n  head ${h}`);
  }
}
