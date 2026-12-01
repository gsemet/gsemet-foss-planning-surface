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
