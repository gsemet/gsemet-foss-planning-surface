# GFM gaps, last leftovers: digit after @, Strikethrough on glued tildes

Leftovers of CR-639 (gfm-gaps-follow-up, merged): the owner's answers and the spec critic's points that arrived after it merged. Check each against main first; one already met is recorded as met.

Owner's answers (2026-12-18):
- Domains starting with a digit: "Garder la règle stricte": never an e-mail link when a digit follows the `@`, real addresses such as `ana@163.com` and `x@1password.com` included. A deviation from GitHub, declared with an example on the CFM page.
- Strikethrough button on text between two glued single tildes (`5~10~20`, caret in 10): "Paires : 5~~10~~20": the two tildes become pairs and 10 is struck; a press always strikes. A row in GFM-014 or EDIT-129.
- One of the nine disallowed tags inside a removed container (`<object>`, `<svg>`...) written inside a paragraph, or with a blank line inside the container: "Garder, déclarer": as today, the container's tags go and the nine tags show as text, never run; the specification states this limit and a test pins it (expandRawHtmlElements tokenizes each html node apart, mystRawHtml.ts:361).

Critic points (no behaviour choice):
- Quote BLOCKED_HTML_TABLE_TAGS as it is (embed, form, iframe, object, script, style, svg); the evidence of "removed container" names svg, form, embed, object.
- Ctrl+E in a table cell: prove it in the real-window cell scenario (as scenarioTableCellBold) or say in TABLE-012's note that only the simulation proves the cell row.
- A tilde glued on one side of a pair (`~x~y`, `a~x~ b`): as written, no strike; rows in GFM-014 S3 and a test.
- TABLE-012 S3 title: "Cmd or Ctrl with B, I, K or E", and the notes quoting it.
