// Known gap 2: table actions on a table with a label line directly under it, one and two columns.
const { base, head, parse } = require("./lib");
const TABLES = [["one column", "| a |\n| - |\n| b‸b |"], ["two columns", "| a | c |\n| - | - |\n| b‸b | d |"]];
for (const [name, table] of TABLES) {
  for (const rest of ["\n(x)=\n# Head\n", "\n(x)=\n\nZed.\n"]) {
    for (const id of ["htmlTable", "tableCaption"]) {
      const { value, start } = parse(table + rest);
      console.log(`${name} [${id}] ${JSON.stringify(table + rest)}`);
      for (const [n, side] of [["base", base], ["head", head]]) {
        const r = side.apply(id, value, start, start);
        const inserted = r.edit && r.edit.start === r.edit.end;
        console.log(`  ${n}: ${inserted ? "inserts a new table" : "replaces " + JSON.stringify(value.slice(r.edit.start, r.edit.end))}\n     ${JSON.stringify(r.result)}`);
      }
    }
  }
}
