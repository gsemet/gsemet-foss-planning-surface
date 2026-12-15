Short name: `studio-import`

# Answers

1. studio-import-Q1: **Source.** A: the OKF Studio project is C:/Users/gaeta/Projets/markdown-okf-schema-studio; the investigator locates the generator there.
2. studio-import-Q2: **Port.** A: rewrite in Python, no Node dependency, rendering faithful to the Studio.
3. studio-import-Q3: **Entry.** A: `okfreq report --html`, a self-contained HTML file.
Destination: running batch batch-02.
4. studio-import-Q4: **Command.** The user: "why change report? can't we augment it?" Augment the existing `okfreq generate-report` with HTML outputs; no new `report` command.
5. studio-import-Q5: **Outputs.** The user wants two HTML reports: a single-page one with little detail, and a complete multi-page output.
6. studio-import-Q6: **Diagrams.** A: embed Mermaid's browser script.
7. studio-import-Q8: **Option names.** `--html-single FILE` writes the single-page, low-detail report; `--html-site DIR/` writes the complete multi-page site. Both are options of the existing `okfreq generate-report` (answers the spec's open questions 1 and 2).
8. studio-import-Q9: **Home page.** A: neutral words, example taken from the project (spec's open question 4).
9. studio-import-Q10: **Source links.** A: GitHub links when `origin` is on github.com, plain paths otherwise (spec's open question 5).
10. studio-import-Q11: **Areas.** A: the okfreq scope identifier, no new configuration key (spec's open question 6).
11. studio-import-Q12: **Main paths citing no behaviour.** B: drawn on the map like the Studio (spec's open question 7); the writer says how piled circles are avoided.
12. studio-import-Q13: **Implemented in / Tested by.** A: live markers (spec's open question 8).
Q6 above (Mermaid embedded) answers the spec's open question 3.
13. studio-import-Q15 (spec's open question 2): **Existing site folder.** C: overwrite everything in the `--html-site` folder, no warning.
14. studio-import-Q16 (spec's open question 5): **Other requirement tiers.** A: a page like a behaviour's, listed under the tier's name; nothing goes missing silently.
15. studio-import-Q17 (spec's open questions 3 and 4): **Defaults.** A: `generate-report` with no option writes no HTML; the example's HTML reports are not checked in under `examples/okfreq-examples/dist/`; `showcase.py` proves the options.
Q14 (single-page content), the user: wants several options; the levels (SwRS, StRS, ...) and their links defined, ideally by a simple drawn SVG diagram; the goal is that a quality auditor understands at once what they see without knowing okfreq's details.
16. studio-import-Q14 (spec's open question 1): **Single page content.** C: a fixed SVG diagram first (the levels StRS, SwRS, code, tests with named links and counts), a sentence per box, the table per area, one line per requirement with implemented and tested state, and a "how to read this page" panel of about five lines. Goal: a quality auditor understands at once what they see without knowing okfreq.
17. studio-import-Q18: **Folder contents.** A: files the new site does not generate stay; the command deletes nothing; the documentation tells the user to empty the folder first for a clean site.
18. studio-import-Q19: **Retired requirements on the single page.** A: only active requirements are listed, with one sentence giving the number of retired ones; coverage figures count the active ones only.
19. studio-import-Q20: **Retired behaviours and a use case's state.** A: both HTML reports ignore retired behaviours when deciding a use case's state (so they may differ from the JSON and Markdown reports).
20. studio-import-Q21 (from okf-03-Q21): `okfreq`'s JSON report `format_version` becomes 3 in `okf-03`, with `superseded_by` as one ID and a new `replaced_by`. This CR lands after `okf-03` and reads both; the statement "`format_version` 2 does not change" no longer holds.
