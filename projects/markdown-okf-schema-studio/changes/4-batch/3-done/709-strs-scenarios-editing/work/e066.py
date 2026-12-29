D = "requirements/tiers/swrs/editing/SwRS-MDOKFSTUDIO-EDIT-"
EDITS = [
 (D + "129.md", "not refused: the markers are handled as usual (this input is untested)", "not refused: the markers are handled as usual"),
 (D + "129.md", "- Untested: the Bold press on a selection that includes a whole run (`[*foo*]`) and Key (MyST) on text that already has markup have no test row.\n", "- Method: test/page/modules/inlineMarkerRefusals.test.ts (Italic between two spaces, a selection that includes its whole run, the backtick and line break refusals of the roles, Key (MyST) on text that already has the role)\n"),
 (D + "125.md", "Insert writes the card, Escape leaves the text unchanged)", "Insert writes the card, Escape or Cancel leaves the text unchanged, typing in the text box closes the form)"),
 (D + "131.md", "test/page/modules/slashMenu.test.ts (/vega and /vega-lite find the commands in Full, none in MyST)", "test/page/modules/slashMenu.test.ts (/vega and /vega-lite find the commands in Full, none in MyST; a mode that does not list a starter block offers neither its button nor its slash command)"),
 (D + "132.md", "- Criteria: The page scroll offset", "- Method: test/session/toolbarReq.requirements.test.ts (the editor's scroll is ignored during the guard and followed after it)\n- Criteria: The page scroll offset"),
]
