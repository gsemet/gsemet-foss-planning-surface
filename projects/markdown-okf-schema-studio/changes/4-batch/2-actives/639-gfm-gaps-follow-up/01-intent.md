# Intent

Finish what CR-635 left open: its specification missed two owner answers and the spec critic's first pass, because the CR joined batch-15 and merged before they reached it.

The Studio must:
- never turn into an e-mail link an address where a version number follows the `@` (`react@19.0.0-rc`, `pkg@1.x`, `lodash@4.17.21`);
- not strike text between two tildes glued between characters ("5~10 and 20~30"), while `~x~` stays struck;
- declare both as deviations from GitHub/GFM on the CFM 0.1 page;
- close the critic's remaining points, each checked first against main: the nine disallowed tags inside a removed container or directly in a raw `<table>`, the inline code shortcut in a table cell, table alignments when a table sits inside one of the nine tags, the user docs (`docs/user/slash-menu.md`), the changelog and the CFM page's wording.

Sources: `4-batch/3-done/635-close-the-gfm-gaps/02-answers.md` (series 4) and `work/spec-critique-1.md` of the same folder.
