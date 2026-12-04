// CR-543 Amendment 1: what Studio's table edits (src/page/modules/markdownTable.ts, the model the
// cell editor and the table menu use) do today with comment markers in a cell, and the state the
// document reader gives the thread after each edit. Reads only.
// Usage: node --import file:///<wt>/scripts/register-myst-patches.mjs amend1-table.cjs <worktree>
"use strict";
const path = require("node:path");
const WT = path.resolve(process.argv[2]);
const out = (p) => require(path.join(WT, "out", p));
const { createMarkdownTableTools } = out("src/page/modules/markdownTable.js");
const { readThreadSource } = out("src/core/comments/inFileSource.js");

const S = "<!-- COMMENT:t_a:start -->";
const E = "<!-- COMMENT:t_a:end -->";
const BLOCK = "<!-- COMMENT:t_a:thread\n<comment id=\"c_1\" name=\"Ada\" date=\"2026-12-04T10:00:00.000Z\">\nWhy?\n</comment>\n-->\n";
const TABLE = `| Step | Time |\n| --- | --- |\n| Backend | ${S}120${E} ms |\n| Frontend | 80 ms |\n`;
const ACROSS = `| Step | Time |\n| --- | --- |\n| Backend | ${S}120 ms |\n| Frontend${E} | 80 ms |\n`;
const tools = createMarkdownTableTools();

async function state(table) {
  const doc = `Intro.\n\n${table}\n${BLOCK}`;
  const { threads } = await readThreadSource(doc);
  const t = threads.find((x) => x.id === "t_a");
  return t ? (t.reason ? `orphaned: ${t.reason}` : "anchored") : "no thread";
}

async function run(name, base, edit) {
  const model = tools.parse(base);
  const result = edit(model);
  const text = typeof result === "string" ? result : tools.serialize(model);
  console.log(`--- ${name}\n${text.trimEnd()}\n  => ${await state(text)}`);
}

(async () => {
  console.log(`cell value the cell editor shows (model.rows[2][1]): ${JSON.stringify(tools.parse(TABLE).rows[2][1])}`);
  await run("cell edit keeping the markers (120 -> 150)", TABLE, (m) => { m.rows[2][1] = m.rows[2][1].replace("120", "150"); });
  await run("cell edit that retypes the visible text (cell = '150 ms')", TABLE, (m) => { m.rows[2][1] = "150 ms"; });
  await run("insert row after row 1", TABLE, (m) => { tools.insertRowAfter(m, 1); });
  await run("insert row before row 1", TABLE, (m) => { tools.insertRowBefore(m, 1); });
  await run("insert column after column 0", TABLE, (m) => { tools.insertColumnAfter(m, 0); });
  await run("insert column before column 1", TABLE, (m) => { tools.insertColumnBefore(m, 1); });
  await run("move row 1 to 2", TABLE, (m) => { tools.moveRow(m, 1, 2); });
  await run("move column 1 to 0", TABLE, (m) => { tools.moveColumn(m, 1, 0); });
  await run("delete row 1 (holds both markers)", TABLE, (m) => { tools.deleteRow(m, 1); });
  await run("delete column 1 (holds both markers)", TABLE, (m) => { tools.deleteColumn(m, 1); });
  await run("range over two rows: move row 2 above row 1", ACROSS, (m) => { tools.moveRow(m, 2, 1); });
  await run("range over two rows: delete row 2 (end marker)", ACROSS, (m) => { tools.deleteRow(m, 2); });
  await run("range over two rows: move column 1 to 0", ACROSS, (m) => { tools.moveColumn(m, 1, 0); });
  await run("convert to list-table", TABLE, () => { const c = tools.convertTable(TABLE, "list-table"); return c?.ok ? c.text : `refused: ${c?.reason}`; });
  await run("convert to HTML table (toHtmlTable)", TABLE, (m) => tools.toHtmlTable(m) + "\n");
  const lt = tools.convertTable(TABLE, "list-table");
  if (lt?.ok) {
    const withHeader = lt.text.replace("{list-table}\n", "{list-table}\n:header-rows: 1\n");
    console.log(`\nlist-table source:\n${withHeader}`);
    const m = tools.parseListTable(withHeader);
    console.log(`parseListTable: ${m ? "model" : "no model (edited as text)"}`);
    if (m) {
      m.rows[2][1] = m.rows[2][1].replace("120", "150");
      const text = tools.serialize(m);
      console.log(`--- list-table cell edit\n${text.trimEnd()}\n  => ${await state(text)}`);
    }
    const moved = tools.moveListTableRow(withHeader, 1, 2);
    console.log(`--- list-table move row 1 to 2\n${(moved ?? "refused").trimEnd()}\n  => ${moved ? await state(moved) : ""}`);
    const movedColumn = tools.moveListTableColumn(withHeader, 1, 0);
    console.log(`--- list-table move column 1 to 0\n${(movedColumn ?? "refused").trimEnd()}\n  => ${movedColumn ? await state(movedColumn) : ""}`);
  }
})().catch((error) => { console.error(error); process.exit(1); });
