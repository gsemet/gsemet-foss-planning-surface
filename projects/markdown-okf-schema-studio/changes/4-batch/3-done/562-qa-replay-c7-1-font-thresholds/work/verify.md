# CR-562 verification (third pass: the reposted PR description)

Head: dc5db8eed702b5f767966bb451b13c5ff5bd6c92

Verdict: VERIFIED. The code claims hold at that head (carried), and the description as reposted
passes: the one failure of the second pass (the Changelog box named no commit) is fixed.

This pass judged the description, with no new VS Code run, no build and no code edit. Earlier notes
are kept: `verifier/verify-pass1-dc5db8e.md`, `verifier/verify-pass2-dc5db8e.md`. Run lines of the
variants: `verifier/evidence/variant-runs.txt`; temporary patch: `verifier/probe_patch.py`.

    git rev-parse HEAD                    -> dc5db8eed702b5f767966bb451b13c5ff5bd6c92
    git status --short --branch           -> branch line only (clean)
    git ls-remote origin main <branch>    -> main 0577cefc, branch dc5db8ee
    git diff --stat origin/main...HEAD    -> test/integration/realInput/qa210Replays.ts, 60+ 10-

## 1. The replay passes unpatched: VERIFIED

SHA: dc5db8e, carried from dc5db8e: same head, same base.

    just compile -> exit 0
    $env:STUDIO_REAL_INPUT_SCENARIO = "qa210-replays"; fnm exec -- npm.cmd run test:integration -- --trusted-only
    passed: real-input/qa210-replays (21247 ms)   Exit code: 0

## 2. Font 12 px, font 18 px, theme white, theme dark pass: VERIFIED

SHA: dc5db8e plus the temporary, uncommitted patch, carried from dc5db8e: same head.

    same command with STUDIO_VERIFY_VARIANT=default|font12|font18|white|dark
    each: passed: real-input/qa210-replays ...   Exit code: 0

## 3. With the clearance float hidden, the replay fails on the wrap wait: VERIFIED

SHA: dc5db8e plus the patch, carried from dc5db8e: same head.

    STUDIO_VERIFY_VARIANT=nofloat (14 px) and nofloat18:
    failed: real-input/qa210-replays: Timed out waiting for the first heading and paragraph to wrap around the unrolled toolbar.
    Exit code:   1

## 4. No coverable text beside the toolbar fails on the new precondition: VERIFIED

SHA: dc5db8e plus the patch, carried from dc5db8e: same head.

    STUDIO_VERIFY_VARIANT=nobeside and allbelow:
    failed: real-input/qa210-replays: Timed out waiting for the first paragraph, or else a first heading the float narrows, to start beside the toolbar, where it could be covered.
    Exit code:   1

## 5. One test file, markers kept: VERIFIED

SHA: dc5db8e. The diff was read again in this pass.

    git diff --stat origin/main...HEAD -> 1 file changed, 60 insertions(+), 10 deletions(-)
    git grep -n "SwRS-MDOKFSTUDIO-LAYOUT-043#" HEAD -- test/integration/realInput/qa210Replays.ts
    579: // @tests_req ...#S1    580: // @tests_req ...#S4

No temporary code, carried from dc5db8e: same head (claim 5 of the first pass, grep of the added
lines with no match).

## 6. `just requirements-update` changes no file: VERIFIED

SHA: dc5db8e, carried from dc5db8e: same head.

    just requirements-update -> exit 0, "0 indexes updated", "0 requirement OKF projections updated"
    git status --porcelain (empty); git diff --stat (empty)

## 7. Local gate and CI at the head: VERIFIED

SHA: dc5db8e, read again in this pass.

`work/gates/preflight-dc5db8e.log`, first line `rm -rf out .artifacts` (a run outside
`chantier gate`: `handoff CR-562` shows no long gate pass, none is named in `chantier.yaml`):

    41:  check: passed
    72:  ci-static: passed
    200: security-scan: passed for commit dc5db8eed702b5f767966bb451b13c5ff5bd6c92 (blocking findings 0, failures 0)
    201: ci-security: passed
    203: preflight-exit 0

    gh pr checks 639 -> checks, security, static, static-windows, viewer-graph, visual-scope pass; the rest skipping
    gh run view 47955457989 --json headSha,event,conclusion,jobs
      headSha dc5db8eed702b5f767966bb451b13c5ff5bd6c92, workflow_dispatch, conclusion success
      success: integration (1)(2)(3), acceptance (trust-security), perf, stress (1)(2), visual, visual-2..4,
               static, static-windows, security, viewer-graph, report, gallery, checks
      skipped: release-check, toc-loop, release, tag-release, pages

## 8. The description as reposted renders: VERIFIED

SHA: dc5db8e, body `updatedAt` 2026-12-08T00:59:00Z.

    gh api graphql ... pullRequest(number:639) { bodyHTML updatedAt headRefOid }

Summary, Deliverables, Changes, Impacts, Blast radius, Test plan, Autonomous decisions, Known gaps,
Internal references are each an `<h2>`; both tables are `<table>`; six `task-list-item` boxes, all
checked; the commit links point to dc5db8eed7...; the run link is run 47955457989. No image, no
fold. Aside, not counted: hard-wrapped source lines show as `<br>` breaks.

## 9. Each checked box is true and names its commit: VERIFIED

SHA: dc5db8e.

    gh pr view 639 --json body --jq '... select(startswith("- ["))'
    - [x] New or changed tests: at dc5db8e, ...
    - [x] Requirements: no behaviour change; at dc5db8e ...
    - [x] Changelog: at dc5db8e no user-facing change
    - [x] Local gates: at dc5db8e `just preflight` passed on Windows (its static and security stages)
    - [x] Review: independent review approved the change committed as dc5db8e
    - [x] CI green: at dc5db8e the pull request checks and a run with the real VS Code jobs

| Box | Proof |
| --- | --- |
| New or changed tests | claims 1 to 4 (real VS Code window, Windows, unpatched and variants) |
| Requirements | claim 6 |
| Changelog | claim 5: only a test file changes |
| Local gates | claim 7, log lines 41 to 203 |
| Review | `log CR-562`, below |
| CI green | claim 7 |

    log CR-562
    2026-12-08T00:30:33Z driver note: r2 inspector approved at 8239070ed6d0fb28feb963c4eba2c4ad1734f9e1
    2026-12-08T00:56:55Z driver note: r2 approved at 8239070, committed as dc5db8e (rebased onto 0577cef)

Aside, not counted: the template's comment on "Local gates" suggests counts; the box names the
target and its stages, without counts.

## 10. The rest of the description against the diff, the runs and the rules: VERIFIED

SHA: dc5db8e.

    git diff origin/main...HEAD   (read in this pass)

- Deliverables table and Changes match the diff: floor measured before the click, wait for the rows
  to be rolled up, `>= floor`, first line box of the paragraph or of a narrowed heading inside a
  `waitFor`, float height set to 0 for one read and restored, wrap wait unchanged.
- `git grep -n "const margin\|toolbar-float-height" HEAD -- src/page/modules/firstClearance.ts src/core/preview/styles/contentLayoutStyles.ts`
  -> `contentLayoutStyles.ts:62: height: var(--sphinx-preview-toolbar-float-height, 0px);`,
  `firstClearance.ts:48: const margin = 8;` (the float and the 8 px margin of Known gaps).
- Variants table: the rows are claims 1 to 4. "163 px", "146 px" and the second heading line:
  `verifier/evidence/variant-runs.txt`, font18 `pTop` 163.39, `bar.bottom` 146, heading height
  101.8, against 56.8 in nofloat18.
- Autonomous decisions covers the three answers of `02-answers.md`. Impacts says "No visual change"
  with its reason. Known gaps: two are marked as read from the code, not reproduced; no
  `**UNVERIFIED:**` claim, no pair to capture, no accepted failed claim.
- Scan of the posted body for `CR-n|c7-1|STALE|UNVERIFIED|Fixes #|<img|<details|role names`
  -> hits `CR-562`, `c7-1` only, both on the Internal references line, last before the Claude Code
  line. Title: `test: measure the toolbar test's thresholds instead of fixed pixels`, no id.

No background task was started in this pass.

VERIFIED
