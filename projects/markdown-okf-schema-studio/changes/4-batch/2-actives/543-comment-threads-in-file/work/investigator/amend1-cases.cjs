// Cases of the Amendment 1 probe: a source, the selection (from `from` to the end of `to`), and
// hand-written alternative placements (S/E are the markers).
"use strict";
const S = "<!-- COMMENT:t_probe001:start -->";
const E = "<!-- COMMENT:t_probe001:end -->";

const PIPE = "Intro.\n\n| Step | Time |\n| --- | --- |\n| Backend | 120 ms |\n| Frontend | 80 ms |\n";
const BARE = "Intro.\n\nStep | Time\n--- | ---\nBackend | 120 ms\nFrontend | 80 ms\n";
const LISTTABLE = "Intro.\n\n```{list-table}\n:header-rows: 1\n\n* - Step\n  - Time\n* - Backend\n  - 120 ms\n```\n";
const LISTTABLE_COLON = "Intro.\n\n:::{list-table}\n:header-rows: 1\n\n* - Step\n  - Time\n* - Backend\n  - 120 ms\n:::\n";
const TABLEDIR = "Intro.\n\n:::{table} Timings\n| Step | Time |\n| --- | --- |\n| Backend | 120 ms |\n:::\n";
const CSV = "Intro.\n\n```{csv-table}\n:header: Step, Time\n\nBackend, 120 ms\n```\n";
const LIST = "Intro.\n\n- First item\n- Second item text\n- Third\n";
const LOOSE = "Intro.\n\n1. Alpha\n\n2. Beta gamma\n";
const NESTED = "Intro.\n\n- Outer\n  - nested item\n";
const LIST_IN_CELL = "Intro.\n\n:::{list-table}\n* - Cell\n    - inner one\n    - inner two\n  - Other\n:::\n";
const NOTE = "Intro.\n\n:::{note}\nFirst line of note.\nSecond line.\n\nNext paragraph.\n:::\n";
const NOTE_TICK = "Intro.\n\n```{warning}\nBody text here.\n```\n";
const ALERT = "Intro.\n\n> [!NOTE]\n> Alert body text.\n> More text.\n";
const NESTED_NOTE = "Intro.\n\n::::{note}\nOuter text.\n:::{tip}\nInner text.\n:::\n::::\n";
const LIST_IN_NOTE = "Intro.\n\n:::{note}\n- item one\n- item two\n:::\n";
const TABLE_IN_NOTE = "Intro.\n\n:::{note}\n| A | B |\n| --- | --- |\n| x1 | y1 |\n:::\n";
const PARA = "Intro.\n\nSecond paragraph here.\n";
const FIRST_DOC = "- Only item text\n";

module.exports = [
  { name: "pipe cell middle", source: PIPE, from: "120" },
  { name: "pipe cell whole (first char of cell)", source: PIPE, from: "120 ms" },
  { name: "pipe first cell of row", source: PIPE, from: "Backend" },
  { name: "pipe across cells", source: PIPE, from: "120", to: "Frontend" },
  { name: "bare-pipe body row first char", source: BARE, from: "Frontend",
    alts: [{ name: "leading pipe added on that row", text: BARE.replace("Frontend | 80 ms", `| ${S}Frontend${E} | 80 ms`) }] },
  { name: "bare-pipe header first char", source: BARE, from: "Step",
    alts: [{ name: "leading pipe added on header", text: BARE.replace("Step | Time", `| ${S}Step${E} | Time`) }] },
  { name: "list-table cell middle", source: LISTTABLE, from: "ms" },
  { name: "list-table cell first char", source: LISTTABLE, from: "120 ms" },
  { name: "colon list-table cell first char", source: LISTTABLE_COLON, from: "120 ms",
    alts: [{ name: "start at end of previous cell", text: LISTTABLE_COLON.replace("Backend\n  - 120 ms", `Backend${S}\n  - 120 ms${E}`) }] },
  { name: "colon list-table cell middle", source: LISTTABLE_COLON, from: "ms" },
  { name: "colon list-table across rows", source: LISTTABLE_COLON, from: "Time", to: "Backend" },
  { name: "table directive cell", source: TABLEDIR, from: "120" },
  { name: "table directive first cell", source: TABLEDIR, from: "Backend" },
  { name: "csv-table cell", source: CSV, from: "120" },
  { name: "list item middle", source: LIST, from: "item text" },
  { name: "list item first char", source: LIST, from: "Second" },
  { name: "list across items", source: LIST, from: "item text", to: "Third" },
  { name: "list across items from first char", source: LIST, from: "Second", to: "Third" },
  { name: "loose ordered item first char", source: LOOSE, from: "Beta" },
  { name: "nested item first char", source: NESTED, from: "nested" },
  { name: "list in list-table cell first char", source: LIST_IN_CELL, from: "inner two" },
  { name: "list in list-table cell middle", source: LIST_IN_CELL, from: "two" },
  { name: "note middle", source: NOTE, from: "line of" },
  { name: "note first char of first line", source: NOTE, from: "First" },
  { name: "note first char of later line", source: NOTE, from: "Second" },
  { name: "note first char of second paragraph", source: NOTE, from: "Next" },
  { name: "backtick note middle", source: NOTE_TICK, from: "text" },
  { name: "alert middle", source: ALERT, from: "body" },
  { name: "alert first char", source: ALERT, from: "Alert" },
  { name: "nested note inner middle", source: NESTED_NOTE, from: "text", fromNth: 1 },
  { name: "nested note inner first char", source: NESTED_NOTE, from: "Inner" },
  { name: "list in note item middle", source: LIST_IN_NOTE, from: "two" },
  { name: "list in note item first char", source: LIST_IN_NOTE, from: "item two" },
  { name: "table in note cell", source: TABLE_IN_NOTE, from: "y1" },
  { name: "top paragraph first char partial", source: PARA, from: "Second" },
  { name: "first block of the document, first char", source: FIRST_DOC, from: "Only" },
];
