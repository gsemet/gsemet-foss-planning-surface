# Verification of CR-524, first judgment

Head: e9223d00f41b53b715ccad61ad6372981fde107f

Base: origin/main 011f0f5e5e3aa9209214e4da637013e15b5a064c. Pull request 559 (draft).
Every claim below was judged at e9223d0. No claim is carried from an earlier judgment.

Paths: `<WT>` is this change's worktree, `<CR>` this change's folder, `<521>` the `work/` folder of
`changes/4-batch/3-done/521-remove-diagram-source-disclosure`. Logs without a folder are in
`<CR>/work/verifier/`. `DIAG-032` is `requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-032.md`.

## How the runtime claims were run

Command, from `<WT>`, after `fnm exec -- npm run compile` and `fnm exec -- npm run bundle` at e9223d0:

    fnm exec -- node --import ./scripts/register-myst-patches.mjs <CR>/work/verifier/harness.cjs <WT> <CR>/work/scratch/verifier <set>
    fnm exec --using=24 -- node <CR>/work/verifier/summary.cjs <CR>/work/scratch/verifier neg chars trim nul kind inc27 more ctl ctl2

Flow: Markdown and `.puml` files, real preview renderer and webview page with the built bundles, headless
Chromium with a stand-in for the VS Code webview API, real `PlantUmlController` for includes, real built-in
engine, then the real HTML export read with scripts off. Light and dark. It is not a real VS Code window.
`src` is identical to origin/main (claim 1), so this is main's behaviour. The cases are in `cases.cjs`.
The picture's message class is read by the harness, not by the page's check.

Output (`run-summary.log`), every set with
`mismatching=0 light!=dark=0 rendered-with-engine-message=0 failed-with-source-hidden=0 drawn-with-source-shown=0`:

    neg:   cases=164 {"error/banner":328}
    chars: cases=219 {"error/json":228,"rendered/none":140,"error/yaml":16,"error/ebnf":16,"error/banner":38}
    trim:  cases=326 {"rendered/none":216,"error/json":164,"error/yaml":130,"error/ebnf":132,"error/banner":10}
    nul:   cases=50  {"error/json":48,"rendered/none":32,"error/yaml":8,"error/ebnf":8,"error/banner":4}
    kind:  cases=29  {"error/json":28,"error/ebnf":10,"error/yaml":14,"error/banner":6}
    inc27: cases=27  {"error/banner":34,"error/json":10,"rendered/none":4,"error/yaml":2,"error/page-message":2,"error/unsupported":2}
    more:  cases=53  {"error/banner":82,"error/page-message":14,"error/yaml":2,"error/ebnf":2,"error/json":6}
    ctl:   cases=5   {"rendered/none":8,"error/banner":2}
    ctl2:  cases=38  {"error/banner":12,"rendered/none":40,"error/json":12,"error/yaml":10,"error/ebnf":2}
    figure runs (light+dark): 1822

Each `run-<set>.log` also shows, per theme, `export ok=true scripts=0` and `pageErrors=[]`.

## Claim 1: only the two documents change, as the patch says; the requirement stays proposed. PROVEN (e9223d0)

    git rev-parse HEAD; git status --short; git merge-base HEAD origin/main; git rev-parse origin/main
      e9223d00f41b53b715ccad61ad6372981fde107f / (empty) / 011f0f5e... / 011f0f5e...
    git diff --name-status 011f0f5e e9223d00
      M requirements/tiers/log.md
      M requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-032.md      (14 insertions, 2 deletions)
    git diff 011f0f5e e9223d00 | cmp - <CR>/round-8-9-fixes.patch
      identical
    git diff -U0 hunks: DIAG-032 "@@ -127 +127,3" and "@@ -145 +147"; log.md "@@ -2,0 +3,10"
    diff <(git show 011f0f5e:DIAG-032 | sed -e 127d -e 145d) <(git show e9223d00:DIAG-032 | sed -e 127,129d -e 147d)
      identical (front matter included)
    diff <(git show 011f0f5e:requirements/tiers/log.md | tail -n +3) <(git show e9223d00:requirements/tiers/log.md | tail -n +13)
      identical
    git show e9223d00:DIAG-032 | grep -n -m1 req_lifecycle
      14:req_lifecycle: proposed
    git diff --name-only 011f0f5e e9223d00 -- src test tests sphinx scripts justfile package.json package-lock.json uv.lock .github skills CHANGELOG.md docs
      (empty)
    marker lines (@implements_req, @tests_req) in the diff: 0

Evidence: `evidence/before-after-011f0f5-e9223d0.diff`.

## Claim 2: the requirement targets pass and regenerate nothing. PROVEN (e9223d0)

    just requirements-update        (just-requirements-update.log) 0 files updated; tree clean afterwards
    just requirements-lint          (just-requirements-lint.log) exit 0
    okf-schema --version            (requirements-checks.log) 0.18.1
    okfreq validate --check-links --project-root .      1231 requirements, 0 errors, 26 warnings; exit 0
    okfreq update-coverage requirements --check         0 files would change; exit 0

CI's version is the same: the static job's log at this head
(`<CR>/work/scratch/artifacts-46674455690/static.log`) shows `+ okf-schema==0.18.1`,
`1231 requirements, 0 errors, 26 warnings`, `0 files would change`, `ci-static: passed`.

## Claim 3: the forms and characters the row refuses give the banner. PROVEN (e9223d0)

Set `neg`: `\start`, `@START`, `@ start`; U+200B and U+0085; U+0000 typed in a fenced block; U+2003, U+3000,
U+FEFF and U+202F under a comment; at block start and under comments as the row says, JSON, YAML, EBNF and
sequence bodies, some from `.puml` files. 164 cases: all `error`, banner, source disclosure shown and closed,
preview and export.

    run-neg.log
      ok c046 error msg=banner prev=block exp=block | U+200B badJson at block start | held[U+200B U+0040]
      ok c072 error msg=banner prev=block exp=block | typed U+0000 plantuml badJson at block start | held[U+FFFD U+0040]
      ok c121 error msg=banner prev=block exp=block | U+FEFF badJson under ' comment | held[... U+000A U+FEFF U+0040]

## Claim 4: a start line is found after U+0001 to U+0020 and no-break spaces. PROVEN (e9223d0)

Set `chars`: each of U+0001 to U+0020 and U+00A0 before `@startjson` (block start, `'` comment, `/' '/`
comment) ends `error` under the JSON message; each before a sequence is drawn; all together also with YAML,
EBNF and drawn bodies.

    run-chars.log
      ok c001 error msg=json | U+0001 badJson at block start | held[U+0001 U+0040]
      ok c153 error msg=json | U+001F badJson under /' '/ comment
      ok c164 rendered msg=none | U+00A0 seq at block start | held[U+00A0 U+0040] trim[U+0040]

Line breaks: U+000A makes a blank line and Markdown turns U+000D into U+000A; the start line is still found,
so the sentence holds. 19 other characters the row does not name (U+007F, U+0080, U+0084, U+0086, U+009F,
U+00AD, U+1680, U+180E, U+2000, U+2007, U+2009, U+200A, U+200C, U+200D, U+2028, U+2029, U+205F, U+2060,
U+FFFD), each under a comment, gave the banner.
Note, not a failure: "no-break spaces" is true of U+00A0; U+202F and U+FEFF, also called no-break spaces by
Unicode, are excluded by the same table cell.

## Claim 5: the row on the four trimmed characters. PROVEN (e9223d0)

Set `trim`: each of U+2003, U+3000, U+FEFF, U+202F alone and after other white space (a blank line included)
at the very start of the block. Valid diagrams are `rendered` with the disclosure hidden; JSON, YAML and EBNF
that do not parse are `error`, disclosure shown, each under its own message.

    run-trim.log
      ok c001 rendered msg=none | U+2003 alone, seq | held[U+2003 U+0040] trim[U+0040]
      ok c002 error msg=json    | U+2003 alone, badJson
      ok c007 error msg=yaml    | U+2003 after a space, badYaml
      ok c008 error msg=ebnf    | U+2003 after a space, badEbnf

The trim is the page's, before both readers (`src/page/modules/plantumlDiagram.ts`):

    460: const source = sources.get(diagram) ?? diagram.textContent?.trim() ?? "";
    397: source.split(/\r\n|\r|\n/u),                  (the lines given to the engine)
    492: showImage(diagram, result.svg, source);        (the same source goes to the error-picture check)

Edges (information, banner): U+3000 preceded by U+0085, U+001C, U+200B or U+0001, and U+3000 followed by
U+200B. Note, not a failure: U+0085 is white space to Unicode but not to the page's trim, and the row on the
start line says on its own that `@start` after U+0085 gives the banner.

## Claim 6: U+0000 before @start in a .puml file. PROVEN (e9223d0)

Set `nul`: U+0000 at the file start and under comments of `.puml` files; unparsable JSON ends `error` under
the JSON message with its source shown (YAML and EBNF end `error` too; sequence and valid data are drawn).

    run-nul.log
      == nul: ... NUL in rendered html={"rawNul":112,...} in page html={"rawNul":0,...}
      ok c001 error msg=json | puml:{uml} U+0000 at the file start, badJson | held[U+0040]
      ok c003 error msg=json | puml:{uml} U+0000 under ' comment, badJson | held[U+0027 ... U+000A U+0040]
      ok c049 error msg=banner | contrast: fenced U+0000 at block start, badJson | held[U+FFFD U+0040]

The page's text holds neither U+0000 nor U+FFFD for the file.

## Claim 7: the include statement is gone and the two remaining sentences are true. PROVEN (e9223d0)

    git show 011f0f5e:DIAG-032 | grep -c 'reached only through an include'    1
    git show e9223d00:DIAG-032 | grep -c 'reached only through an include'    0

The three lines at head that still say "counts as drawn" (144, 145, 148) are unchanged and speak of a YAML
flow left open, an empty diagram and messages the source writes; none speaks of includes.

First remaining sentence (kind read from the start line of the diagram's own source): `startWord(source)`,
lines 182-206, reads only that source; set `more` x15 to x19 (own start line, failing data included) end
`error` under that kind's message. Second (the row follows what the engine was seen to do with the start-line
forms it names): the named forms were all run, `@startJSON5`, `@startjson_x`, `@startjsonyaml`,
`@startEBNF123` with and without `@end` in `run-kind.log` (all `error` under their message), the refused ones
in claim 3, the characters in claims 4 to 6. No named form behaved otherwise.

Include forms run: the 27 of the earlier round (`inc27`), 53 more (`more`), 43 controls (`ctl`, `ctl2`).
No figure ended `rendered` with an engine error picture. In `inc27`, 25 ended `error`; every one the engine
answered with an error picture did. These figures with a failing included file ended `rendered`:

- i2: `@startuml`, `@enduml`, then `!include` of a whole failing JSON file. An empty picture, the same one
  (image hash 8829ec28f1f0) as with a good file there and as with plain words after `@enduml` and no include:
  the file has no effect on the picture (`run-ctl.log` c001, c002; `run-ctl2.log` c002).
- j2: `@startyaml` around `!include` of a whole failing JSON file. The engine draws the file's text as YAML;
  a good JSON file there is drawn as YAML text too (`run-ctl.log` c004, c005).
- `ctl2`, failing include before an own block (12 cases: c003, c006, c009, c012, c015, c018, c021, c024,
  c027, c030, c033, c036) or after an own uml or EBNF block (6: c004, c013, c016, c025, c028, c037): only the
  own diagram is drawn.
- `ctl2` c011: only a failing JSON file included, under a commented `@startyaml` line: drawn as YAML text.

Reading of these: none shows an included diagram failing in a figure that counts as drawn. If "fails" meant
"the included file alone would not parse", i2, j2 and c011 (and the cases with an own block, which are not
reached only through an include) are where the removed sentence would have held; as a general statement it was
false (`inc27` g1 and g1b, `ctl2` c008, c023 and c038: only an include brings the failing diagram, and
the figure ends `error`). The file now asserts neither.

## Claim 8: the log entry. PROVEN (e9223d0)

`requirements/tiers/log.md` lines 3 to 11, read against the runs and DIAG-032:

- Reason, two statements of the proposed requirement not borne out: `<521>/verify.md` claim 11 found both
  false (verdict NOT VERIFIED there); claims 5 and 7 above agree.
- Corrected: trimmed characters (claim 5), banner under a comment, U+200B, U+0085 and typed U+0000 (claim 3),
  U+0000 in a `.puml` file (claim 6), "U+0001 to U+0020 and no-break spaces" (claim 4). "Not after every
  control character as the entry of the fourth verification says": line 26 says "after any control characters,
  spaces and no-break spaces", and U+007F to U+009F controls gave the banner.
- It names the start-line row, the new row on the trimmed characters and the new row on U+0000: lines 127,
  128, 129 of DIAG-032.
- Removed: "of the 27 include forms run, each one the engine answered with an error picture ended in the state
  `error`": the earlier record (`<521>/verify.md` claim 10; `mx-gaps.log`, `mx-include.log`,
  `mx-include2.log` under `<521>/scratch/v3/`) bears it out, and so does the rerun `run-inc27.log`.
- Changed (wording only): matches DIAG-032 line 147.
- 2026-11-27 and older entries unchanged (claim 1).

## Claim 9: the pull request description. PROVEN (e9223d0)

    gh pr view 559 --json ... ; node prcheck.cjs      (run-prcheck.log)
      posted body equals work/pr-body.md: true
      state: OPEN draft: true  base: 011f0f5e...  head: e9223d00...  one commit, the two files of claim 1
      internal references found in the body: none; in the title: none
    gh api repos/<owner>/<repo>/pulls/559 (HTML form): headings, both tables and the task list render
    gh pr view 559 --json body | grep -c STALE        0

- Summary: pull request 553 is MERGED, its merge commit is the base (`gh pr view 553`;
  `git merge-base --is-ancestor` exit 0). Both base statements do not match the page (claims 5, 7).
  Documents only (claim 1). Note: "four kinds of space" counts U+FEFF as a space.
- Deliverables: each "Before" cell matches base line 127 or 145, each "After" cell head lines 127 to 129 and
  147 and the runs of claims 3 to 7.
- Changes and Impacts: match the diff. "No visual change" with its reason; `.vscodeignore` leaves
  `requirements/**` out of the package. Blast radius grade 1 with its reason.
- Tests box unchecked, "none": no file under `test` changes. Changelog box: `CHANGELOG.md` unchanged.
- Requirements box: `grep -E '@(implements|tests)_req.*SwRS-MDOKFSTUDIO-DIAG-032'` over src, test, sphinx,
  scripts lists exactly the two source and four test files the body names; claims 1 and 2.
- Local gates box: `<CR>/work/gates/preflight-e9223d00.log`, first line
  `just preflight at e9223d00f41b53b715ccad61ad6372981fde107f`; `tests 5584 / pass 5576 / fail 0 /
  skipped 8`, `298 passed`, `1231 requirements, 0 errors, 26 warnings`, `ci-static: passed`, `exit 0`,
  `HEAD after: e9223d00...`; `chantier handoff CR-524` shows the same last gate log. The two okfreq commands:
  claim 2.
- Review box: `chantier log CR-524` has `r1 inspector approved at 011f0f5e...` and `r1 approved at
  011f0f5e..., committed as e9223d00f41b...`; the committed diff is the specified patch (claim 1).
- CI box: `gh pr checks 559`: checks, report, static, static-windows, viewer-graph, visual, visual-2 pass;
  acceptance, gallery, integration, pages, perf-547, release, release-check, stress, tag-release, toc-loop
  skipped. Their conditions in `.github/workflows/ci.yml` need a push to main or a manual run.
- Known gaps: no match under `test` for U+2003, U+3000, U+FEFF, U+202F or U+0000 (literal or escaped) before
  `@start`; the same search for U+00A0 finds the existing no-break space case
  (`test/page/plantumlErrorPicture.test.ts:77`). No `.puml` fixture holds one of them.

## Outside this change's claims (information)

Seen while running include forms, on code identical to origin/main: an `!include` inside a diagram read from a
`.puml` file is refused with "PlantUML file X could not be read." and the figure ends `error`
(`run-more.log` x13, x14). By reading the code, the host refuses a parent path it never issued
(`src/session/features/plantUml.ts` line 138) while the page sends the `.puml` file's path as the parent
(`src/page/modules/plantumlDiagram.ts` line 312). This seems to contradict SwRS-MDOKFSTUDIO-DIAG-068 and
DIAG-074 (includes resolved next to that file). Seen with the real controller in this harness, not in a real
VS Code window; included Markdown documents were not run. This change neither causes it nor states anything
about it.

Verdict of the first judgment: VERIFIED (replaced by the second pass below).

## Second pass: the posted description alone (e9223d0)

Judged at e9223d00f41b53b715ccad61ad6372981fde107f, the description of pull request 559 as read from the forge
at 2026-12-01T15:51Z. Claims 1 to 8 above stand as judged at e9223d0; the runtime cases were not run again.
This pass replaces the verdict of claim 9, which did not check D6 and D7. Logs: `<CR>/work/verifier/description/`.
Commands are run from `<WT>`.

### D1: head and posted body. PROVEN (e9223d0)

    git rev-parse HEAD; git status --short; git ls-remote origin <main> <branch>
      e9223d00f41b53b715ccad61ad6372981fde107f / (empty) / main 011f0f5e..., branch e9223d00...
    gh pr view 559 --json ... ; compared with work/pr-body.md        (body-facts.log, posted-body.md)
      posted body equals work/pr-body.md: true
      state: OPEN draft: true  mergeStateStatus: CLEAN  mergeable: MERGEABLE  updatedAt: 2026-12-01T15:12:43Z
      base: main 011f0f5e...  head: e9223d00...  commits: e9223d0 docs: correct when a failed PlantUML figure shows its source

### D2: it renders; no image, no stale mark, no internal reference or role name. PROVEN (e9223d0)

    gh api -H "Accept: application/vnd.github.full+json" repos/<owner>/<repo>/pulls/559     (render.log, posted-body.html)
      h2: Summary / Deliverables / Changes / Impacts / Blast radius / Test plan / Known gaps
      tables: 2 rows: 10 task items: 6 checked: 5 images: 0; literal markdown left over: 0
    body-facts.log
      "STALE" 0, "UNVERIFIED" 0, "![" 0, "<img" 0
      internal references or role names in body: none

### D3: it matches the diff. PROVEN (e9223d0)

    git diff --stat 011f0f5e e9223d00
      requirements/tiers/log.md +10; .../SwRS-MDOKFSTUDIO-DIAG-032.md +4 -2   (2 files, 14 insertions, 2 deletions)
    git diff --name-only ... -- src test tests sphinx scripts justfile package.json ... CHANGELOG.md docs .vscodeignore | wc -l     0
    git diff 011f0f5e e9223d00 | cmp - <CR>/round-8-9-fixes.patch         identical
    git show e9223d00:DIAG-032 | grep -n -m1 req_lifecycle                14:req_lifecycle: proposed
    git grep -E '@(implements_req|tests_req).*DIAG-032' e9223d00 -- src test tests sphinx scripts
      source: contentBlockStyles.markers.ts, plantumlDiagram.ts; tests: diagReq.styles.requirements.test.ts,
      plantumlDiagram.test.ts, plantumlErrorPicture.test.ts, scenarioDefinitions2.ts  (the six files the body names)
    git diff -U0 ... | grep -c -E '@(implements_req|tests_req)'           0
    grep -n requirements .vscodeignore                                    3:requirements/**
    gh pr view 553 --json state,mergeCommit        MERGED, 011f0f5e... (the base)

Read in the `git diff`: each "Before" cell matches a removed line and each "After" cell an added line (both
quoted phrases of the second table are word for word); Changes and Impacts claim nothing more or less than the
two files. The truth of the "After" cells against the page: claims 3 to 7.

### D4: the checked boxes with a proof. PROVEN (e9223d0)

    head -n 1 <CR>/work/gates/preflight-e9223d00.log; grep ...
      just preflight at e9223d00f41b53b715ccad61ad6372981fde107f
      tests 5584 / pass 5576 / fail 0 / skipped 8; 298 passed; 1231 requirements, 0 errors, 26 warnings;
      0 files would change; ci-static: passed; exit 0; HEAD after: e9223d00...
    chantier log CR-524
      r1 inspector approved at 011f0f5e...
      r1 approved at 011f0f5e..., committed as e9223d00f41b53b715ccad61ad6372981fde107f
      (the Review box names e9223d0; the committed diff is the patch the coder report says the tree held, D3)
    gh pr checks 559; gh api .../commits/e9223d00.../check-runs       (checks.log)
      checks, report, static, static-windows, viewer-graph, visual, visual-2: pass, at e9223d0
      acceptance, gallery, integration, pages, perf-547, release, release-check, stress, tag-release, toc-loop: skipped
    .github/workflows/ci.yml: each skipped job's `if` needs a push to main or a manual run

### D5: Known gaps. PROVEN (e9223d0)

    node <CR>/work/verifier/description/gaps.cjs                      (gaps.log)
      files searched: 976
      U+2003/U+3000/U+FEFF/U+202F/U+0000 before @start: 0 matching lines
      contrast: U+00A0 before @start: 2 matching lines (syntax-error-pictures.json:446, plantumlErrorPicture.test.ts:77)

The section exists with that one bullet. The notes of the change record no unproven claim, no uncaptured evidence
and no accepted failed claim. The `.puml` include defect noted above is code identical to main, not a gap left by
this change.

### D6: "Autonomous decisions" exists. FAILED (e9223d0)

    git grep -n -F 'Autonomous decisions' e9223d00 -- .agents .github AGENTS.md        (autonomous.log)
      change-requests-lifecycle.guidelines.md:158:  holds the images or the "no visible change" line, "Autonomous decisions" exists).
      pull-request.guidelines.md:40:- A decision an agent took without the user is listed in the PR body under "Autonomous decisions".
    gh pr view <n> --json body | count of "## Autonomous decisions"
      559  0
      553  1    555  1    554  1
    body-facts.log
      "Autonomous decisions" occurrences: 0
      autonomous/decision/decided matches (any case): null

The project's Verify rule (lifecycle guideline, line 152 onwards) requires the section in the posted body, and no
project guideline says otherwise. The posted body has neither the section nor a "None" under it.

### D7: each proof names its SHA. FAILED (e9223d0)

    gh pr view 559 --json body --jq .body | the "Requirements" item of the test plan   (requirements-item.log)
      - [x] Requirements: SwRS-MDOKFSTUDIO-DIAG-032 corrected, ... `just requirements-update` regenerated nothing
      SHA tokens in that item: 0

"`just requirements-update` regenerated nothing" is the result of a run and its item names no SHA (the other run
results, Local gates, Review and CI, name e9223d0). The statement itself holds at e9223d0 (claim 2).

Both fixes are in the description only; no new commit is needed.

Verdict of the second pass: NOT VERIFIED (replaced by the third pass below).

## Third pass: the description as posted again (e9223d0)

Judged at e9223d00f41b53b715ccad61ad6372981fde107f, the whole description of pull request 559 as read from the
forge (updatedAt 2026-12-01T15:53:50Z, unchanged at 15:56:54Z). No new commit. Claims 1 to 8 stand as judged at
e9223d0; the runtime cases were not run again. This pass replaces the verdicts of claim 9, D6 and D7. Logs:
`<CR>/work/verifier/description2/`. Commands are run from `<WT>`.

### E1: head and posted body. PROVEN (e9223d0)

    git rev-parse HEAD; git status --short; git ls-remote origin <main> <branch>; gh pr view 559 --json ...   (head.log)
      e9223d00... / (empty) / main 011f0f5e..., branch e9223d00...
      state: OPEN draft: true  mergeStateStatus: CLEAN  mergeable: MERGEABLE  base: main 011f0f5e...
      title: docs: correct when a failed PlantUML figure shows its source
      one commit: e9223d00... (same subject)
    node: posted-body.md against work/pr-body.md and the second pass's copy                      (body-equal.log)
      posted body equals work/pr-body.md (line endings and final blank lines apart): true
      posted body equals the one judged in the second pass: false
    diff --strip-trailing-cr ../description/posted-body.md posted-body.md                        (body-delta.diff)
      "regenerated nothing"  ->  "regenerated nothing at e9223d0"
      added: "## Autonomous decisions" / "None"; one final blank line

### E2: it renders; no image, no stale mark, no internal reference or role name. PROVEN (e9223d0)

    gh api -H "Accept: application/vnd.github.full+json" repos/<owner>/<repo>/pulls/559 --jq .body_html
    node over posted-body.html and posted-body.md                              (body-facts.log, sections.log)
      h2: Summary / Deliverables / Changes / Impacts / Blast radius / Test plan / Autonomous decisions / Known gaps
      tables: 2 body rows: 6+2  task items: 6  checked: 5  images: 0; literal markdown left over: 0
      STALE: 0  UNVERIFIED: 0  image markup: 0  template comment: 0  home or user path: 0
      internal references or role names: none
      last non-empty line starts with the generator mark: true

All sections of the project's template are present and filled; Impacts is "No visual change" with its reason.

### E3: it matches the diff. PROVEN (e9223d0)

    git diff --stat 011f0f5e e9223d00; git diff 011f0f5e e9223d00 | cmp - <CR>/round-8-9-fixes.patch     (diff-facts.log)
      requirements/tiers/log.md +10; .../SwRS-MDOKFSTUDIO-DIAG-032.md +4 -2 (2 files, 14 insertions, 2 deletions)
      files outside requirements: 0; patch: identical; 14:req_lifecycle: proposed; marker lines in the diff: 0
      markers of DIAG-032 at e9223d0: contentBlockStyles.markers.ts, plantumlDiagram.ts;
      diagReq.styles.requirements.test.ts, plantumlDiagram.test.ts, plantumlErrorPicture.test.ts,
      scenarioDefinitions2.ts (the six files the body names)
      .vscodeignore:3: requirements/**; pull request 553 MERGED, merge commit 011f0f5e... (the base)
      phrase counts base -> head: "the start-line forms the verification lists" 1 -> 0;
      "the start-line forms it names" 0 -> 1; "from U+0000 to U+0020" 1 -> 0; "from U+0001 to U+0020" 0 -> 1;
      "counts as drawn when it fails" 1 -> 0; "U+2003, U+3000, U+200B, U+FEFF, U+0085, U+202F" 1 -> 0

Read in `git diff`: each "Before" cell follows from a removed line (the base row named U+2003, U+3000, U+200B,
U+FEFF, U+0085 and U+202F as giving the banner, and read the start line after U+0000 to U+0020), each "After"
cell from an added line; Changes names the one corrected row, the two new rows, the shortened known issue and
the log entry, which is all the diff does; Impacts and Blast radius claim nothing the two files contradict.

### E4: what Summary and Deliverables say of the page. PROVEN (e9223d0)

Carried from e9223d0: same head, the runtime cases are not run again. Claims 3 to 7 above prove each "After"
cell and both statements the Summary calls wrong (claim 7 holds the reading of the include statement).

### E5: each proof names its SHA and has its proof. PROVEN (e9223d0)

    SHA tokens per test-plan item                                                               (body-facts.log)
      Requirements e9223d0; Local gates e9223d0; Review e9223d0, 011f0f5; CI green e9223d0
      the unchecked tests item and the Changelog item report no run
    head -n 1 and counts of <CR>/work/gates/preflight-e9223d00.log; verifier/just-requirements-update.log  (gates.log)
      just preflight at e9223d00f41b53b715ccad61ad6372981fde107f
      tests 5584 / pass 5576 / fail 0 / skipped 8; 298 passed; 1231 requirements, 0 errors, 26 warnings;
      0 files would change; ci-static: passed; exit 0; HEAD after: e9223d00...
      requirements-update: head e9223d00...; 0 files updated, 0 indexes updated, 0 projections updated; exit 0;
      git status empty
    The two okfreq commands: claim 2 (carried from e9223d0: same head).
    chantier log CR-524                                                                          (cr-log.log)
      r1 inspector approved at 011f0f5e...
      r1 approved at 011f0f5e..., committed as e9223d00f41b53b715ccad61ad6372981fde107f
      ("committed unchanged": the committed diff is the patch the coder report says the reviewed tree held, E3)
    gh pr checks 559; gh api .../commits/e9223d00.../check-runs                                  (checks.log)
      checks, report, static, static-windows, viewer-graph, visual, visual-2: pass, at e9223d0
      acceptance, gallery, integration, pages, perf-547, release, release-check, stress, tag-release, toc-loop:
      skipped
    .github/workflows/ci.yml conditions                                                          (ci-jobs.log)
      release-check and tag-release need a push to main; integration, acceptance and stress need that or a
      manual heavy run; toc-loop, perf-547 and gallery need a manual run; release and pages need tag-release

### E6: "Autonomous decisions" exists and says "None". PROVEN (e9223d0)

    sections.log: Autonomous decisions: "None"
    grep -n -i -E 'autonom|without the user|decided|decision|waiv|accepted rather' cr-log.log work/coder/r1.md
      02-answers.md 03-change-spec.md                                                            (decisions.log)
      2 lines: the note of this description's own fix; the specification heading "Decisions (from 02-answers.md)"

Read in full: `02-answers.md`, `work/coder/r1.md` and the log record no decision about the change taken without
the user. The content is the recorded answer (the patch as it is, no code change), and the diff equals that patch.
`02-answers.md` also records "Spec critic: no" with its reason, a step of the specification and not a choice in
what the pull request delivers; it is not recorded as taken without the user.

### E7: Known gaps. PROVEN (e9223d0)

    node <CR>/work/verifier/description/gaps.cjs                                                 (description2/gaps.log)
      files searched: 976
      U+2003/U+3000/U+FEFF/U+202F/U+0000 before @start: 0 matching lines
      contrast: U+00A0 before @start: 2 matching lines (syntax-error-pictures.json:446, plantumlErrorPicture.test.ts:77)

The one bullet holds. The notes record no unproven claim, no uncaptured evidence and no failed claim accepted.
The `.puml` include defect of "Outside this change's claims" is code identical to main and no gap of this change.

Verdict of the third pass, on the whole change at e9223d0:

VERIFIED
