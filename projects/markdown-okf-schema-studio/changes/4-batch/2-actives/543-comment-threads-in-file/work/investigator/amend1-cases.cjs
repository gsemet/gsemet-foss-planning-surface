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

const FENCE_ITEM = "Intro.\n\n- one\n\n  ```\n  code\n  ```\n- two words\n";
const BOLD_ITEM = "Intro.\n\n- **Bold** text\n";
const BARE_FIRST = "Intro.\n\nStep | Time\n--- | ---\nBackend | 120 ms\n";
const NOTE_TICK_FIRST = "Intro.\n\n```{note}\nFirst line.\n```\n";

module.exports = [
  { name: "pipe cell middle", source: PIPE, from: "120" },
  { name: "pipe cell whole (first char of cell)", source: PIPE, from: "120 ms" },
  { name: "pipe first cell of row", source: PIPE, from: "Backend" },
  { name: "pipe across cells", source: PIPE, from: "120", to: "Frontend" },
  { name: "bare-pipe body row first char", source: BARE, from: "Frontend",
    alts: [{ name: "start at end of previous row", text: BARE.replace("120 ms\nFrontend", `120 ms${S}\nFrontend${E}`) }, { name: "leading pipe added on that row", text: BARE.replace("Frontend | 80 ms", `| ${S}Frontend${E} | 80 ms`) }] },
  { name: "bare-pipe header first char", source: BARE, from: "Step",
    alts: [{ name: "leading pipe added on header", text: BARE.replace("Step | Time", `| ${S}Step${E} | Time`) }] },
  { name: "list-table cell middle", source: LISTTABLE, from: "ms" },
  { name: "list-table cell first char", source: LISTTABLE, from: "120 ms" },
  { name: "colon list-table cell first char", source: LISTTABLE_COLON, from: "120 ms",
    alts: [{ name: "block marker before the first cell (first cell)", text: LISTTABLE_COLON.replace("1\n\n* - Step", `1\n\n${S}\n* - Step${E}`) }, { name: "start at end of previous cell", text: LISTTABLE_COLON.replace("Backend\n  - 120 ms", `Backend${S}\n  - 120 ms${E}`) }] },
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
  { name: "note first char of first line", source: NOTE, from: "First",
    alts: [{ name: "block marker line inside the note", text: NOTE.replace("{note}\nFirst", `{note}\n${S}\nFirst${E}`) }] },
  { name: "note first char of later line", source: NOTE, from: "Second" },
  { name: "note first char of second paragraph", source: NOTE, from: "Next",
    alts: [{ name: "block marker line before the paragraph", text: NOTE.replace("\n\nNext", `\n\n${S}\nNext${E}`) }] },
  { name: "backtick note middle", source: NOTE_TICK, from: "text" },
  { name: "alert middle", source: ALERT, from: "body" },
  { name: "alert first char", source: ALERT, from: "Alert",
    alts: [{ name: "block marker line inside the alert", text: ALERT.replace("> [!NOTE]\n> Alert", `> [!NOTE]\n> ${S}\n> Alert${E}`) }] },
  { name: "nested note inner middle", source: NESTED_NOTE, from: "text", fromNth: 1 },
  { name: "nested note inner first char", source: NESTED_NOTE, from: "Inner",
    alts: [{ name: "block marker line inside the inner note", text: NESTED_NOTE.replace("{tip}\nInner", `{tip}\n${S}\nInner${E}`) }] },
  { name: "list in note item middle", source: LIST_IN_NOTE, from: "two" },
  { name: "list in note item first char", source: LIST_IN_NOTE, from: "item two",
    alts: [{ name: "block marker line before the first item (note body start)", text: LIST_IN_NOTE.replace("{note}\n- item one", `{note}\n${S}\n- item one${E}`) }] },
  { name: "table in note cell", source: TABLE_IN_NOTE, from: "y1" },
  { name: "top paragraph first char partial", source: PARA, from: "Second",
    alts: [{ name: "block marker line before the paragraph", text: PARA.replace("\n\nSecond", `\n\n${S}\nSecond${E}`) }] },
  { name: "first block of the document, first char", source: FIRST_DOC, from: "Only",
    alts: [{ name: "block marker line before the list", text: FIRST_DOC.replace("- Only", `${S}\n- Only${E}`) }] },
  { name: "item after an item ending in a fence, first char", source: FENCE_ITEM, from: "two",
    alts: [{ name: "indented block marker inside the previous item", text: FENCE_ITEM.replace("  ```\n- two", "  ```\n  " + S + "\n- two" + E) },
      { name: "block marker at column 0 between items", text: FENCE_ITEM.replace("  ```\n- two", "  ```\n" + S + "\n- two" + E) }] },
  { name: "item starting with strong, first char", source: BOLD_ITEM, from: "Bold" },
  { name: "bare-pipe first body row first char", source: BARE_FIRST, from: "Backend",
    alts: [{ name: "start at end of header row", text: BARE_FIRST.replace("Step | Time\n--- | ---\nBackend", "Step | Time" + S + "\n--- | ---\nBackend" + E) },
      { name: "leading pipe added on that row", text: BARE_FIRST.replace("Backend | 120 ms", "| " + S + "Backend" + E + " | 120 ms") }] },
  { name: "backtick note first char", source: NOTE_TICK_FIRST, from: "First",
    alts: [{ name: "block marker line inside the note", text: NOTE_TICK_FIRST.replace("{note}\nFirst", "{note}\n" + S + "\nFirst" + E) }] },
];

// Second pass: forms for the cases that the first pass left open.
const NOTE_TITLED = "Intro.\n\n:::{note} My title\nFirst line.\n:::\n";
const NOTE_SPACED = "Intro.\n\n:::{note}\n\nFirst line.\n:::\n";
const NOTE_OPTION = "Intro.\n\n:::{note}\n:class: dropdown\nFirst line.\n:::\n";
const NOTE_FIRST = ":::{note}\nFirst line.\n:::\n";
const LT_FIRST = "Intro.\n\n:::{list-table}\n* - Step\n  - Time\n:::\n";
const LT_TITLED = "Intro.\n\n:::{list-table} Timings\n* - Step\n  - Time\n:::\n";
module.exports.push(
  { name: "P2 note first line: block marker before the directive", source: NOTE, from: "First",
    alts: [{ name: "S line before :::{note}", text: NOTE.replace(":::{note}\nFirst", S + "\n:::{note}\nFirst" + E) },
      { name: "S at end of Intro.", text: NOTE.replace("Intro.\n\n:::{note}\nFirst", "Intro." + S + "\n\n:::{note}\nFirst" + E) },
      { name: "S after a space at end of :::{note} line", text: NOTE.replace(":::{note}\nFirst", ":::{note} " + S + "\nFirst" + E) }] },
  { name: "P2 titled note first line", source: NOTE_TITLED, from: "First",
    alts: [{ name: "S at end of the title", text: NOTE_TITLED.replace("My title\nFirst", "My title" + S + "\nFirst" + E) },
      { name: "S line inside the note", text: NOTE_TITLED.replace("My title\nFirst", "My title\n" + S + "\nFirst" + E) }] },
  { name: "P2 note with blank line after opening", source: NOTE_SPACED, from: "First",
    alts: [{ name: "S line after the blank line", text: NOTE_SPACED.replace("\n\nFirst", "\n\n" + S + "\nFirst" + E) }] },
  { name: "P2 note with an option line", source: NOTE_OPTION, from: "First",
    alts: [{ name: "S line after the option", text: NOTE_OPTION.replace("dropdown\nFirst", "dropdown\n" + S + "\nFirst" + E) },
      { name: "S line before the directive", text: NOTE_OPTION.replace(":::{note}", S + "\n:::{note}").replace("First", "First" + E) }] },
  { name: "P2 note first block of document", source: NOTE_FIRST, from: "First",
    alts: [{ name: "S line before the directive", text: S + "\n" + NOTE_FIRST.replace("First", "First" + E) },
      { name: "S line inside the note", text: NOTE_FIRST.replace("{note}\nFirst", "{note}\n" + S + "\nFirst" + E) }] },
  { name: "P2 alert first char", source: ALERT, from: "Alert",
    alts: [{ name: "S line before the alert", text: ALERT.replace("> [!NOTE]\n> Alert", S + "\n> [!NOTE]\n> Alert" + E) }] },
  { name: "P2 list-table first cell", source: LT_FIRST, from: "Step",
    alts: [{ name: "S line before the directive", text: LT_FIRST.replace(":::{list-table}\n* - Step", S + "\n:::{list-table}\n* - Step" + E) },
      { name: "S at end of Intro.", text: LT_FIRST.replace("Intro.\n\n:::{list-table}\n* - Step", "Intro." + S + "\n\n:::{list-table}\n* - Step" + E) }] },
  { name: "P2 titled list-table first cell", source: LT_TITLED, from: "Step",
    alts: [{ name: "S at end of the title", text: LT_TITLED.replace("Timings\n* - Step", "Timings" + S + "\n* - Step" + E) }] },
  { name: "P2 nested note inner first char", source: NESTED_NOTE, from: "Inner",
    alts: [{ name: "S at end of Outer text. (before :::{tip})", text: NESTED_NOTE.replace("Outer text.\n:::{tip}\nInner", "Outer text." + S + "\n:::{tip}\nInner" + E) }] },
);
