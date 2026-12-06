# Evidence plan, CR-525 (investigation only: no PR, no repository change)

Worktree: `batch-11-CR-525`, at `e9223d00f41b53b715ccad61ad6372981fde107f` (head of CR-524's
branch, PR #559 still open; it is `origin/main` 011f0f5e plus two files of `requirements/`).

The Verifier must show, at that commit, by the real flow (the bundled engine in headless Chromium):

1. The probe under `work/coder/` runs again from the commands the record names, and gives the same
   result for each candidate and the same verdict.
2. The corpus covers every S8 row of SwRS-MDOKFSTUDIO-DIAG-032 and every case of its Known issues
   on the word count, as that commit words them (checked row by row against the file, not against
   the record's own list), every fixture entry, every source of the Chromium test, one drawn
   diagram per `@start` kind, and every theme of `PLANTUML_THEMES` in both modes, counts included.
3. At least two sources of its own per kind (banner, unsupported, JSON/YAML, EBNF), failed and
   drawn, not in the corpus, reported against the verdict. For a claimed signal these try to break
   R1 (a failure without it) and R2/R3 (a drawing that carries it, built from the source).
4. For a claimed signal: both R4 quotes at their byte offsets in
   `node_modules/@plantuml/core/plantuml.js` 1.2026.9, and the call path; R3 covers each way listed
   in the specification; R5 includes the HTML export receiving the same SVG as the preview; R6.
5. For a rejected candidate (verdict "partial" or "none"): the failing criterion is true on the case
   shown, and no candidate the specification lists was skipped (root and element attributes,
   comments and processing instructions, `<defs>`, group structure and element order).
6. `git status` of the worktree shows no tracked change and no untracked file after the probe ran.
7. The record names the engine version and the commit, and holds no user name or home path.
