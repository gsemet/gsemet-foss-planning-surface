R = "C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/markdown-okf-schema-studio/changes/4-batch/2-actives/709-strs-scenarios-editing/work/coder/r1.md"
PASTE = r"""## Paste: done (12 scenarios)

| Scenario | How | Test | Break -> failing assertion |
|---|---|---|---|
| 111 S1 | written | page/paletteReq.requirements "a pasted screenshot goes over the selection of the paste..." | live selection used -> "'Replace this. Keep.\n\n![image.png]..."; status not restored -> "'Saving image…'" |
| 111 S2 | written + 2 existing tests marked (10 MB message now asserted whole) | page/paletteReq.requirements, runtimePaletteActions T38 | last file sent instead of first -> deepEqual fails; limit 512 KB -> nothing posted for 1 MB |
| 112 S2 | written | session/paletteReq.requirements | reason: String(error) -> deepEqual fails |
| 112 S4 | written (3 tests) | page/paletteReq.requirements | no plain fallback -> "'say this now' !== 'say plain now'"; isCurrent removed -> "finishing"; position beyond the text sent to the start -> "'**rich**' !== 'cut**rich**'" |
| 113 S1, S2, S3, S4, S7 | section 3 repair (one marker per row) + rows added | core/paste/htmlToMarkdown | heading keeps markers / empty heading written / no default alt / empty link written / unchecked box dropped / never numbered / one indent only / rowspan ignored / nested table ignored / header needs th: each row fails |
| 113 S6, S8, 114 S1 (left partly without a test by the repair) | rows and test added | core/paste/htmlToMarkdown, .holes | empty quote written -> "'>\n\nx' !== 'x'"; list marker not escaped; media kept -> "<audio>s</audio>"; hidden attribute kept -> "<span hidden>s</span>" |
| 114 S2 | written row + existing row marked | core/paste/htmlToMarkdown | title read -> both rows fail |
| 114 S3 | written (+ holes:27 repaired to S3) | core/paste/htmlToMarkdown.holes | tel refused -> "tel:+331"; ftp accepted -> "ftp://a.b/" |

Section 3 repairs done: htmlToMarkdown rows (113 S8 -> one marker per row), holes :12, :19, :27, :39.

"""
EDITS = [
    (R, "## Requirement notes corrected (section 4)", PASTE + "## Requirement notes corrected (section 4)"),
    (R, "083, 100, 101, 102, 105, 108, 109.", "083, 100, 101, 102, 105, 108, 109, 111, 112, 114."),
    (R, "Result: in progress (blocks, raw copy, palette and pickers written; paste next)", "Result: in progress (blocks, raw copy, palette and pickers, paste written; slash menu next)"),
    (R, "- EDIT-102 S2: no test reads the dialog options (folder, md filter, label Link document).\n", "- EDIT-102 S2: no test reads the dialog options (folder, md filter, label Link document).\n- EDIT-111 S3: the rows \"refusal without a reason\" and \"editor closed or finishing when the answer arrives\" have no test.\n- EDIT-112 S3: the row of 1,000,001 characters of html has no page test.\n"),
]
