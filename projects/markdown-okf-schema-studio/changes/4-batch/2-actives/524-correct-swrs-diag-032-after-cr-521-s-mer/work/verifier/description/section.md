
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

NOT VERIFIED
