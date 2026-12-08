# CR-519 verification

Head: 60ac12b99c8c8b7cea2964102cc4f7a99013c24b

Base: `40c9f4a7ad9b47db53e566c6c4cd617d3bb7fc0d`. `<worktree>` is the CR's worktree, `<work>` this folder.
`git rev-parse HEAD` and `git ls-remote origin <branch>` both give the head above; `git status --short` is empty.
All claims were judged at `60ac12b9` unless a line says otherwise.

## C1. A heavy run takes the scores to the merged reports and to the site (judged at 60ac12b9)

`gh run view 47714382020 --json headSha,conclusion,event,attempt,jobs`

    workflow_dispatch, headSha 60ac12b99c8c..., success, attempt 1
    perf, report, gallery, checks: success; tag-release, release, pages: skipped

Log of job `report` (146290366882), `gh run view --job 146290366882 --log`:

    step "Download the perf stage reports": pattern e2e-perf-attempt-1, path out/ci-artifacts/perf/, merge-multiple true
    2026-12-06T23:19:07.6075618Z perf stage: report of the perf job
    ci-report: passed

Artifacts `studio-reports-attempt-1`, `studio-site-attempt-1`, `e2e-perf-attempt-1` downloaded to
`<work>/scratch/artifacts-47714382020/` (sha256 of each zip equal to GitHub's digest).
`python -I <work>/verifier/check_site.py <work>/scratch/artifacts-47714382020`:

    perf/ files: e2e-perf 17, studio-reports 17, studio-site 17; same names and bytes: True
    studio-reports has a probe/ folder: False
    studio-reports holds e2e/hang-dumps/post-step/ps.txt: True
    pages (outside reports/): 688; with the site header: 687; with a wrong header: 0 []
    pages without the site header: ['requirements.html'] 1
    requirement link requirements/review-annotations/SwRS-MDOKFSTUDIO-REVIEW-231/ -> True (both rows; title "Behaviour SwRS-MDOKFSTUDIO-REVIEW-231: ...")
    comment-selection samples 42 median 17.45 file 17.45 ratio 0.44 file 0.44 met True
    comment-create samples 27 median 485.9 file 485.9 ratio 0.42 file 0.42 met True

`requirements.html` is a meta-refresh redirect. The merged `ps.txt` is not the perf job's one (sha256
e630fa1d... against 76fb9a96...), so the perf hang dump did not overwrite it.

`perf/kpi.json` of the merged reports: schema 1, commit 60ac12b99..., runId 47714382020, startedAt
2026-12-06T23:13:54.403Z, linux, 4 CPUs, launches 3; selection 17.45 / 40 / 0.44 met; create 485.9 / 1170 /
0.42 met.

`performance.html` of `studio-site-attempt-1`:

    Latest heavy run: commit <code>60ac12b</code>, run <a href="https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/47714382020">47714382020</a>, 2026-12-06, linux, 4 CPUs
    Median time of 3 window launches; a ratio of 1 or less meets the maximum.
    (two rows, 8 header links)

`site-manifest.json` lists `performance.html` and has `"performance": true`. The site carries the whole
`perf/` folder under `reports/perf/`.

`just site-run gsemet/markdown-okf-schema-studio 60ac12b99c8c8b7cea2964102cc4f7a99013c24b` (exit 0):

    run_id=47714382020
    artifact=studio-reports-attempt-1

## C2. Reports without a performance run (judged at 60ac12b9)

Shipped site build: `just requirements-report`, then `npm run site` with no `out/reports/perf/`.

    performance.html: <p class="status">No performance run in these reports.</p>
    site-manifest.json: pages lists performance.html, "performance": false

## C3. A KPI over its maximum reads so and is marked (judged at 60ac12b9)

The run's `perf/` folder copied to `out/reports/perf/`; `python -I <work>/verifier/slow_create.py` triples the
create samples; `STUDIO_E2E_RUN_ID=local node out/test/integration/perfKpiCampaign.js`:

    comment-create: median 1457.7 ms, maximum 1170 ms, ratio 1.25 (OVER (CI maximum))

`node --import ./scripts/register-myst-patches.mjs out/test/site/buildSite.js` (exit 0): the row holds
`<td data-met="false">over its maximum</td>`; run "local" is plain text. In Chromium
(`<work>/verifier/shoot.cjs`) that cell is rgb(179, 38, 30), the `--ref` token #b3261e, a met cell
rgb(43, 42, 39), numbers right-aligned.

## C4. A report the page cannot read is refused (judged at 60ac12b9)

Through the real build (command of C3, one prepared `out/reports/perf/kpi.json` each): each exit 1, no
manifest written.

    perf/kpi.json: Expected property name or '}' in JSON at position 2 (line 1 column 3)
    perf/kpi.json: schema is 2, not 1
    perf/kpi.json: unknown KPI comment-delete
    perf/kpi.json: KPI comment-create is missing
    perf/kpi.json: KPI comment-selection: medianMs is not a number
    perf/kpi.json: KPI comment-selection: maximumMs is not a number      (maximumMs null)

The heavy run's own `kpi.json`, built locally, gives a page body identical to the artifact's.

`node <work>/verifier/refusals.cjs <worktree> <the run's kpi.json>` (compiled shipped `perfPageBody`, one
field broken at a time):

    commit is a number -> perf/kpi.json: the report: commit is not a text
    runId is a number -> perf/kpi.json: the report: runId is not a text
    startedAt is absent -> perf/kpi.json: the report: startedAt is not a text
    machine is absent -> perf/kpi.json: machine is not an object
    machine.os is a number -> perf/kpi.json: machine: os is not a text
    machine.cpus is a text -> perf/kpi.json: machine: cpus is not a number
    launches is a text -> perf/kpi.json: the report: launches is not a number
    title is a number -> perf/kpi.json: KPI comment-selection: title is not a text
    requirement is absent -> perf/kpi.json: KPI comment-selection: requirement is not a text
    ratio is a text -> perf/kpi.json: KPI comment-selection: ratio is not a number
    met is a text -> perf/kpi.json: KPI comment-selection: met is not a boolean
    a KPI listed twice -> perf/kpi.json: KPI comment-selection is listed twice
    first row, median 17.456789 and title <b>t</b>: <td>&lt;b&gt;t&lt;/b&gt;</td> ... 17.46, 40, 0.44, met

## C5. Site unit tests (judged at 60ac12b9)

`npm run compile` (exit 0), then `node scripts/node-test.mjs verifier-cr519` on the compiled `perfPage`,
`videoGalleryPage`, `siteTheme`, `siteLinks`, `requirementsViewer/write` and `requirementsViewer/pages` tests:

    tests 50, pass 50, fail 0

`grep -E '^test\(|@tests_req' test/site/perfPage.test.ts`: 7 tests, markers CORE-100#S1 to #S4.

## C6. Wiring of `report`, `ci-report`, `pages` and the selection (judged at 60ac12b9)

`uv run --no-sync --group docs --group release --group requirements pytest -q -p no:cacheprovider -n auto test/build/test_perf_reports.py test/build/test_select_e2e_run.py test/build/test_workflows.py test/build/test_perf_workflows.py`:

    219 passed          (test_perf_reports.py alone: 6 passed)

`git diff 40c9f4a7..60ac12b9 -- .github justfile`: `report` needs gains `perf` and its `if` line is unchanged;
the new step has `if: needs.perf.outputs.artifact != ''`, the same pinned download-artifact commit,
`pattern`, `path: out/ci-artifacts/perf/`, `merge-multiple: true`; `ci-report` copies only
`out/ci-artifacts/perf/perf` and never sets `failed` there; `pages` needs gains `perf` and
`reports_from_caller` gains `needs.perf.result == 'success'`; `pages.yml` changes comments only;
`release-tests` gains `test_perf_reports.py`.

`checks` does not need `perf` (grep of `needs:` in `ci.yml`):

    952: needs: [static, static-windows, security, visual-scope, visual, visual-2, visual-3, visual-4, viewer-graph, report]

A skipped `perf` does not fail `report`, on a real run (pull request run 47714370317, head 60ac12b9):

    step "Download the perf stage reports": skipped
    2026-12-06T23:14:53.7495124Z perf stage: no perf artifact
    ci-report: passed

A red `perf` is covered by the tests and the `if` above only; no real red run was made.

## C7. "They fail on the previous code" (head's tests on base 40c9f4a7)

Head's test files copied into a detached worktree of the base (removed afterwards).

    Python, the four files of C6: 19 failed, 200 passed
      (test_perf_reports 6, test_select_e2e_run 8, test_workflows 4, test_perf_workflows 1)
    Site tests: tsc videoGalleryPage.test.ts(131,118): error TS2554: Expected 4 arguments, but got 5.
                tests 43, pass 38, fail 5

`perfPage.test.ts` cannot run there: `git cat-file -e 40c9f4a7:test/site/perfPage.ts` exits 128. Some changed
fixtures (allow-list of `pages.test.ts`, the legacy selection fixture) also pass on the base.

## C8. Pages reuses a run only with a green `perf` and its artifact (head against base)

`python -I <work>/verifier/select_without_perf.py <head script> <base script> 47714382020` (real jobs and
artifacts of the run, perf removed or reddened):

    head: real artifacts -> studio-reports-attempt-1
    head: without e2e-perf -> missing artifacts: no e2e-perf-attempt-<n> (...)
    head: no perf job, and red perf job -> '... perf ... must succeed; not green: perf'
    base: accepts every one of these

`just site-from-run` goes through `--reports-artifact-of`, the same `reports_artifact` function. The fallback
`just site` is `e2e` plus `site-assemble` and runs no `perf`, so that site has no scores (C2 shows the page).

## C9. Requirements, docs and limits (judged at 60ac12b9)

    just requirements-lint          exit 0 (97 StRS diagrams parse)
    just check-markers              exit 0: 13 companion file(s), 486 in-force SwRS marked, 12 files on the marker baseline
    node scripts/check-file-sizes.mjs   check-limits: passed   (buildSite.ts: 386 lines)

`git diff 40c9f4a7..60ac12b9 -- requirements`: CORE-100 new (`proposed`, derives from CORE-008, S1 to S4, files
as the PR body lists them); CORE-076 normative text, S3, S6, S14 and verification notes; CORE-086 names
eight links with Performance; dated log entry. CORE-076 S1 and S10 are not in the diff and already name
`perf` at the head ("... the `stress` job and the `perf` job ..."; "the four heavy jobs"), so what the
specification asks of them holds.

CI guideline (rule 13, recovery items 3 and 4), CONTRIBUTING.md, glossary and CHANGELOG line are in the diff.

Unchanged: `git diff --stat 40c9f4a7..60ac12b9 -- docs/how-we-test.md skills src test/shared test/integration .github/actions` prints nothing.

## C10. Gates and CI (judged at 60ac12b9)

`<work>/preflight-60ac12b9.log`, first line `rm -rf out .artifacts` (the log opens with the clean step; the
SHA is on its line 200):

    check: passed
    ci-static: passed
    security-scan: passed for commit 60ac12b99c8c8b7cea2964102cc4f7a99013c24b (blocking findings 0, failures 0)
    ci-security: passed
    preflight: visual, viewer-graph, integration, acceptance, perf, report and gallery stages skipped on Windows; CI runs them

`handoff CR-519`: rounds 3 of 3; note "just preflight at 60ac12b9: pass"; unticked gates "long gate passed"
(none in chantier.yaml) and "verdict VERIFIED". Notes: round 3 approved at 1c7e5f37, committed as 60ac12b9.

`gh pr checks 627` (run 47714370317): checks, report, security, static, static-windows, viewer-graph,
visual-scope and the four visual jobs pass; the heavy jobs are skipping. PR 627: draft, base CR-557's branch,
head 60ac12b9, MERGEABLE, CLEAN.

## C11. PR description (`<work>/pr-body.md`; the forge body differs by one blank line)

Summary, Deliverables, Changes, Impacts, Known gaps and the decisions match the diff and C1 to C9. Median and
maximum with at most two decimals: C4. Screenshots and boxes are still to be filled, as announced.

For the Driver, wording only: in Impacts, "For the same reason `just site-from-run` ..." follows the sentence
about the build copying all reports; the reason is that the selection now requires `e2e-perf`.

## Not shown before a release

`pages` reusing the calling run's reports, and the published page. The specification and the PR say so.

## Screenshots

`<work>/verifier/evidence/`, listed with captions in `before-after.md`; each was opened and shows no username
and no home folder.

## C12. The posted description (judged at 60ac12b9; supersedes C11)

C1 to C10 stand, carried from 60ac12b9: same head, code not proven again. `<repo>` is `gsemet/markdown-okf-schema-studio`.

### Failed: proofs that name no SHA

`gh pr view 627 --repo <repo> --json title,body,headRefOid` (head 60ac12b99c8c..., draft, open). The project's template
and PR guideline are silent on naming SHAs, so the chantier rule applies (`pr-template.md`: Test plan items and
screenshot captions, before at the base's SHA, after at the head's; `help verifier-description`).

The six screenshot captions name none:

    Site header before (no Performance link):
    Site header after (Performance between Videos and Requirements):
    The new page, from the site built by a heavy CI run of this branch:
    The same page at 420 px: the header links wrap, ...
    A KPI over its maximum (prepared figures, built locally):
    A site built without a performance run:

Three Test plan items name none: "New or changed tests (they fail on the previous code): on the base, 19 of ..."
(neither base 40c9f4a nor head 60ac12b), "Requirements: ...", "Changelog: ...". Local gates, Review and CI name 60ac12b.

To fix (wording only): the "before" caption says at 40c9f4a, the five others at 60ac12b; the tests item says at
60ac12b, failing on the base 40c9f4a; the Requirements and Changelog items say at 60ac12b.

### Holds

Rendering, `gh api repos/<repo>/pulls/627 -H "Accept: application/vnd.github.html+json" --jq .body_html`:

    h2: Summary, Deliverables, Changes, Impacts, Blast radius, Test plan, Known gaps, Human decisions,
        Autonomous decisions, Internal references
    img: 6  mermaid: 1  checked: 6 of 6 checkboxes

Every section of `.github/PULL_REQUEST_TEMPLATE.md` is filled; one grade (3), explained.

Images: `curl` of the six raw URLs at assets commit 4540d6c4 gives HTTP 200, image/png; `sha256sum` of each equals
the file in `verifier/evidence/`. `git ls-remote origin` has that commit at
`refs/heads/change-requests/519-perf-kpi-pages-assets`. Each downloaded image was opened: it matches its caption
and shows no username and no home folder. Copies: `scratch/pr627-images-60ac12b/`.

Search of title and body (login name, `Users/`, `/home/`, `CR-<n>`, STALE, UNVERIFIED, role names, planning,
scenario ids, round, batch): the only hit is "CR-519 perf-kpi-pages." under "Internal references".

Against the diff and C1 to C10: Summary, Deliverables, Changes, Impacts (the sentence noted in C11 is fixed),
Known gaps (three gaps, C4 and C6) and decisions match. "19 of the 219" and "5 site tests": C7. Local gates: C10.
`gh pr checks 627`: no failing check, heavy jobs skipping. `gh run view 47714382020`: success at 60ac12b9;
skipped only release-check, toc-loop, tag-release, release, pages. Review: `log CR-519` has "r3 approved at
1c7e5f37..., committed as 60ac12b9". `just requirements-update`: `requirements-lint`, which runs
`update-coverage --check`, passed in `preflight-60ac12b9.log`. `git diff 40c9f4a7..HEAD -- CHANGELOG.md`: one
line under Unreleased, naming PR #627. The specification has no `issue:` line, so no `Fixes` line.

Optional wording, not part of the verdict: the Local gates item gives no counts, which the template's comment asks
for; "the change's plan" (Autonomous decisions) points at a document the reader cannot see; "heavy CI run" is not
defined on first use.

NOT VERIFIED

## C13. The posted description, second pass (judged at 60ac12b9; supersedes C12's failure)

Same head: C1 to C10 stand, carried from 60ac12b9: code not proven again. `<repo>` is `gsemet/markdown-okf-schema-studio`.

`gh pr view 627 --repo <repo> --json title,body,headRefOid,baseRefName,isDraft`: head 60ac12b99c8c..., draft, base
CR-557's branch. `git ls-remote origin` has that base branch at 40c9f4a7ad9b..., the SHA the body names as base.

### C12's missing SHAs are there

    Site header before, at 40c9f4a (no Performance link)
    Site header after, at 60ac12b (...)
    The new page, from the site built by a heavy CI run of this branch at 60ac12b
    The same page at 420 px, at 60ac12b
    A KPI over its maximum, at 60ac12b (prepared figures, built locally)
    A site built without a performance run, at 60ac12b
    New or changed tests (...), at 60ac12b: on the base at 40c9f4a, 19 of the 219 ... 
    Requirements: ..., `just requirements-update`, at 60ac12b
    Changelog: ..., at 60ac12b

The SHAs agree with `verifier/evidence/before-after.md` (before at 40c9f4a7, after at 60ac12b9) and with C7.
All six Test plan items name a SHA.

### The rest of the body

`gh api repos/<repo>/pulls/627 -H "Accept: application/vnd.github.html+json" --jq .body_html`:

    h2: Summary, Deliverables, Changes, Impacts, Blast radius, Test plan, Known gaps, Human decisions,
        Autonomous decisions, Internal references
    img: 6  mermaid: 1  checkbox: 6  checked: 6

The six image URLs (assets commit 4540d6c4, still at `change-requests/519-perf-kpi-pages-assets`) give HTTP 200,
image/png; the first 16 hex digits of each sha256 equal those of the file in `verifier/evidence/`. Each of those
files was opened again: it matches its caption and shows no username and no home folder.

Search of the body (login name, `Users/`, `/home/`, `CR-<n>`, STALE, UNVERIFIED, role names, planning, batch,
round, scenario ids): the only hit is "CR-519 perf-kpi-pages." under "Internal references".

`gh pr checks 627`: no failing check, heavy jobs skipping. Runs 47714370317 and 47714382020: success at
60ac12b99c8c...; the heavy one skips only release-check, toc-loop, tag-release, release, pages. `log CR-519`: "r3
approved at 1c7e5f37..., committed as 60ac12b9" (Review box) and "just preflight at 60ac12b9: pass".
`git diff --stat 40c9f4a7..HEAD`: 27 files, the changes C1 to C9 cover. Known gaps: its three bullets are the
limits of C4, C6 and "Not shown before a release".

VERIFIED
