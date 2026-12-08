# CR-562 verification (second pass: the posted PR description)

Head: dc5db8eed702b5f767966bb451b13c5ff5bd6c92

Verdict: NOT VERIFIED. The code claims hold at that head (carried). The description now renders and
all it says is true, but one checked Test plan box still names no commit (claim 9). One body edit
fixes it.

This pass judged the description alone, with no new VS Code run, no build and no code edit. Claims
1 to 7 are carried from the first pass at the same head; its whole text is kept in
`verifier/verify-pass1-dc5db8e.md`, the run lines in `verifier/evidence/variant-runs.txt`.

    git rev-parse HEAD                  -> dc5db8eed702b5f767966bb451b13c5ff5bd6c92
    git status --porcelain              -> (empty)
    git ls-remote origin main <branch>  -> main 0577cefc, branch dc5db8ee
    git diff --numstat origin/main...HEAD -> 60  10  test/integration/realInput/qa210Replays.ts

## 1. The replay passes unpatched: VERIFIED

SHA: dc5db8e, carried from dc5db8e: same head, same base.

    just compile -> exit 0
    $env:STUDIO_REAL_INPUT_SCENARIO = "qa210-replays"; fnm exec -- npm.cmd run test:integration -- --trusted-only
    passed: real-input/qa210-replays (21247 ms)   Exit code: 0

## 2. Font 12 px, font 18 px, theme white, theme dark pass: VERIFIED

SHA: dc5db8e plus the temporary, uncommitted `verifier/probe_patch.py`, carried from dc5db8e: same
head. Same command with `STUDIO_VERIFY_VARIANT=<variant>`: default, font12, font18, white, dark each
"passed, exit 0".

## 3. With the clearance float hidden, the replay fails on the wrap wait: VERIFIED

SHA: dc5db8e plus the patch, carried from dc5db8e: same head. nofloat (14 px) and nofloat18:

    failed: real-input/qa210-replays: Timed out waiting for the first heading and paragraph to wrap around the unrolled toolbar.
    Exit code:   1

## 4. No coverable text beside the toolbar fails on the new precondition: VERIFIED

SHA: dc5db8e plus the patch, carried from dc5db8e: same head. nobeside and allbelow:

    failed: real-input/qa210-replays: Timed out waiting for the first paragraph, or else a first heading the float narrows, to start beside the toolbar, where it could be covered.
    Exit code:   1

## 5. One test file, no temporary code, markers kept: VERIFIED

SHA: dc5db8e, carried from dc5db8e: same head. numstat above (run again in this pass);

    git diff origin/main...HEAD | grep -nE "^\+.*(console\.|debugger|STUDIO_|PROBE|process\.env|\.only|adoptedStyleSheets|TODO|display: none)"
    (no match, exit 1)
    git grep -n "SwRS-MDOKFSTUDIO-LAYOUT-043#" HEAD -- test/integration/realInput/qa210Replays.ts
    579: ...#S1   580: ...#S4

## 6. `just requirements-update` changes no file: VERIFIED

SHA: dc5db8e, carried from dc5db8e: same head.

    just requirements-update -> exit 0, "0 indexes updated", "0 requirement OKF projections updated"
    git status --porcelain (empty); git diff --stat (empty)

## 7. Local gate and CI at the head: VERIFIED

SHA: dc5db8e, judged again in this pass.

`work/gates/preflight-dc5db8e.log` (first line `rm -rf out .artifacts`; a run outside
`chantier gate`, so `handoff CR-562` shows no long gate pass):

    line 41  check: passed
    line 72  ci-static: passed
    line 200 security-scan: passed for commit dc5db8eed702b5f767966bb451b13c5ff5bd6c92 (blocking findings 0, failures 0)
    line 201 ci-security: passed
    line 202 preflight: visual, viewer-graph, integration, acceptance, perf, report and gallery stages skipped on Windows; CI runs them
    line 203 preflight-exit 0

    gh pr checks 639 -> checks, security, static, static-windows, viewer-graph, visual-scope pass; the rest skipping
    gh run view 47955457989 --json headSha,event,conclusion,jobs
      headSha dc5db8eed702b5f767966bb451b13c5ff5bd6c92, workflow_dispatch, conclusion success
      success: integration (1)(2)(3), acceptance (trust-security), perf, stress (1)(2), visual, visual-2..4,
               static, static-windows, security, viewer-graph, report, gallery, checks
      skipped: release-check, toc-loop, release, tag-release, pages

## 8. The PR description as posted renders: VERIFIED

SHA: dc5db8e, body `updatedAt` 2026-12-08T00:57:13Z.

    gh api graphql ... pullRequest(number:639) { bodyHTML updatedAt headRefOid }

Headings Summary, Deliverables, Changes, Impacts, Blast radius, Test plan, Autonomous decisions,
Known gaps, Internal references each render as `<h2>`. Both tables render as `<table>`, the variants
table included (no `<pre>` left). Six `task-list-item` checkboxes, all checked. The commit links
and the run link resolve to dc5db8eed7... and run 47955457989. No image, no fold (the project's
template has none). Aside, not counted: hard-wrapped source lines show as `<br>` breaks.

## 9. Each checked box says only what is true, with its commit: NOT VERIFIED

SHA: dc5db8e. Same `gh pr view 639 --json body` and `bodyHTML`.

| Box | True | Names dc5db8e | Proof |
| --- | --- | --- | --- |
| New or changed tests | yes | yes | claims 1 to 4 |
| Requirements | yes | yes | claim 6 |
| Changelog | yes | **no** | numstat: only the test file changes |
| Local gates | yes | yes | claim 7, log lines 41 to 203 |
| Review | yes | yes | `log CR-562`, below |
| CI green | yes | yes | claim 7 |

The failing line, as posted:

    - [x] Changelog: no user-facing change

The project's template is silent on commits, so the default rule applies: each Test plan item names
its SHA. Fix: `- [x] Changelog: no user-facing change at dc5db8e`. The first pass did not list this
box among those without a SHA; that was a miss of that pass, not a change of the body's meaning.

Review box:

    2026-12-08T00:30:33Z driver note: r2 inspector approved at 8239070ed6d0fb28feb963c4eba2c4ad1734f9e1
    2026-12-08T00:56:55Z driver note: r2 approved at 8239070, committed as dc5db8e (rebased onto 0577cef)

## 10. The rest of the description: VERIFIED

SHA: dc5db8e.

- The variants table's rows match claims 1 to 4.
- Deliverables, Changes, Impacts, Blast radius, Autonomous decisions, Known gaps: the statements
  judged true in the first pass are still the ones posted (carried from dc5db8e: same head, claim 10
  of `verifier/verify-pass1-dc5db8e.md`).
- No `STALE` or `UNVERIFIED` mark; no role name as the doer of the work; the internal id appears
  only under Internal references, which is last before the Claude Code line.

NOT VERIFIED
