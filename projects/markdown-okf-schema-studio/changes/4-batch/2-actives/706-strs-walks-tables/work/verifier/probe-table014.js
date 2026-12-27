// Usage: node probe-table014.js <worktree>. Calls the compiled product table module.
const path = require("node:path");
const { createMarkdownTableTools } = require(path.join(process.argv[2], "out/src/page/modules/markdownTable.js"));
const tools = createMarkdownTableTools();
function edit(line, column, value) {
  const source = "| a | b |\n| --- | --- |\n" + line;
  const model = tools.parse(source);
  model.rows[2][column] = value;
  return tools.serialize(model).split("\n")[2];
}
for (const [line, column, value] of [
  ["| c | d |", 1, ""], ["| c | d |", 0, ""], ["| c | abc |", 1, ""], ["| c |   |", 1, "x"],
  ["| c |      |", 1, "x"], ["| c |  |", 1, "x"], ["| c | |", 1, "x"], ["| c |   |", 1, "longer value"],
  ["|   | d |", 0, "x"],
]) console.log(JSON.stringify(line), `column ${column} <- ${JSON.stringify(value)} =>`, JSON.stringify(edit(line, column, value)));
