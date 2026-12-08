# CR-566 verification, round 1, second pass

Head: 0b2c073cd21d897b8126e36f3e196b95bc4e3836

PR https://github.com/gsemet/markdown-okf-schema-studio/pull/642 (draft), base origin/main
afff57673c3414baa92325b3dd8173770f3a6f06. Commands run from the worktree.

Second pass at the same head: no commit since the first, only the PR body was edited
(`gh pr view 642 --json updatedAt` -> `2026-12-08T06:26:51Z`). The two claims that failed (12, 13)
and the posted title and description (11) are judged again, and CI (10). Claims 1 to 9 are carried.

Checked again at the start: `git rev-parse HEAD` -> `0b2c073cd21d897b8126e36f3e196b95bc4e3836`;
`git status --porcelain` empty; `git rev-parse origin/main` -> `afff57673c3414baa92325b3dd8173770f3a6f06`,
equal to `git merge-base origin/main HEAD`; `gh pr view 642 --json headRefOid` -> `0b2c073c...`.

## 1. Head, base and scope: PASS (0b2c073)

carried from 0b2c073: same head, first pass; diff names and stat re-read now.

`git diff --name-only origin/main...HEAD` ->
`.agents/guidelines/release-process.guidelines.md`, `CONTRIBUTING.md` (the guideline is in scope:
`02-answers.md`, decision 1). `git diff --check origin/main...HEAD` -> clean.
`git log --merges origin/main..HEAD` -> none.
`git diff --quiet origin/main HEAD -- .github/workflows/ci.yml justfile` -> unchanged.

## 2. Facts of ci.yml at the head: the reference (0b2c073)

carried from 0b2c073: same head, first pass.

`git grep` and a full read of `.github/workflows/ci.yml`:
- heavy `if` (push to main or dispatch heavy) on lines 495 `integration`, 550 `acceptance`,
  615 `stress`, 748 `perf`;
- line 503 `part: [1, 2, 3]`; line 561 `group: [trust-security]`; line 624 `shard: [1, 2]`; `perf` has no matrix;
- line 755 `timeout-minutes: 13` (perf job), line 781 `timeout-minutes: 11` (perf step);
- line 983 `tag-release` needs `[checks, release-check, integration, acceptance, stress, perf]`;
  lines 1003 and 1034 require `needs.perf.result == 'success'`; line 1022 writes `- perf: $PERF`;
- line 954 `checks` does not need `perf`.

## 3. CI jobs paragraph of CONTRIBUTING.md: PASS (0b2c073)

carried from 0b2c073: same head, first pass.

`sed -n '415,425p' CONTRIBUTING.md` -> "the three `ci-integration` parts, the `ci-acceptance`
shards, the two `ci-stress` shards and the `ci-perf` job, `perf`" are heavy; "tagged only when the
four heavy jobs (`integration`, every `acceptance` shard, `stress` and `perf`, ...)". Matches claim 2.

## 4. perf step timeout: PASS (0b2c073)

carried from 0b2c073: same head, first pass.

`git grep -n -e '`perf` step at' -e "13 and 11" HEAD -- CONTRIBUTING.md` ->
line 749 "`perf` step at 11)", line 605 "(13 and 11 minutes)". ci.yml lines 755 and 781: 13 and 11.

## 5. "How to Release" steps 1 and 5 of CONTRIBUTING.md: PASS (0b2c073)

carried from 0b2c073: same head, first pass.

`git diff origin/main...HEAD` and grep: step 1 (lines 813-821) names `perf`, "the three legs of
`integration`, the two of `stress`, every `acceptance` shard and `perf`", command selects `perf`;
step 5 (lines 900-909) names `perf`, "four heavy jobs", summary lists `perf`. Matches claim 2.

## 6. "a `perf` failure fails neither `report` nor `checks`": PASS (0b2c073)

carried from 0b2c073: same head, first pass.

ci.yml line 954: `checks` needs no `perf`. Line 797: `report` runs with `!cancelled()`.
`sed -n '711,737p' justfile` (`ci-report`): the perf block copies the artifact or echoes
"perf stage: no perf artifact" and never sets `failed=1`.
`grep -rn perf scripts/e2e-campaign.mjs scripts/merge-integration-parts.mjs scripts/select-acceptance-attempts.mjs`
-> no match. Read from the code; no run with a red perf was exercised.

## 7. Release guideline: PASS (0b2c073)

carried from 0b2c073: same head, first pass.

`sed -n '56,100p;155,182p' .agents/guidelines/release-process.guidelines.md` -> lines 67 and 168
list `integration (1)`, `(2)`, `(3)`, every `acceptance` shard, `stress (1)`, `stress (2)` and
`perf`; line 74 command selects `perf`. Matches claim 2.

## 8. Stale phrases: PASS (0b2c073)

carried from 0b2c073: same head, first pass; the head grep run again now, same result.

`git grep -n -e "three heavy jobs" -e 'two `ci-integration`' -e 'both legs of `integration`' -e '`perf` step at 12' HEAD -- CONTRIBUTING.md .agents/guidelines/release-process.guidelines.md`
-> no output, exit 1. The same on origin/main in CONTRIBUTING.md -> lines 415, 424, 749, 814, 905.

## 9. The new gh run view --jq command, from both documents: PASS (0b2c073)

carried from 0b2c073: same head, first pass; run 47771371770 run again now (claim 13).

The command line was extracted from each file (grep), `<run-id>` replaced, and evaluated. The two
lines are byte-identical (`diff` -> identical), exit 0.

Run 47998954342 (push, main afff5767 = the PR's base, same ci.yml as the head), same from both:

    perf success
    stress (1) success
    integration (1) success
    integration (2) success
    stress (2) success
    acceptance (trust-security) success
    integration (3) success

The command of origin/main on run 47771371770 prints the six other lines and no `perf` line.

## 10. CI at the head: PASS (0b2c073)

`gh pr checks 642` -> `checks`, `static`, `static-windows`, `security`, `viewer-graph`,
`visual-scope` pass (run 48000562401); every other job `skipping`.
`gh run list --commit 0b2c073cd21d897b8126e36f3e196b95bc4e3836` -> that one run, `pull_request`,
attempt 1, `completed`, `success`. The body's "CI green at `0b2c073`" line says the same.
`chantier handoff CR-566`: no long gate configured; "[ ] long gate passed" unchecked.

## 11. Posted title and description: PASS (0b2c073)

- `gh api repos/gsemet/markdown-okf-schema-studio/pulls/642 -H "Accept: application/vnd.github.html+json" --jq .body_html`
  -> the headings, the table, the lists, the `text` block and six task items render; no image.
- Sections follow `.github/PULL_REQUEST_TEMPLATE.md` (it has no fold), plus "Autonomous decisions"
  and "Known gaps".
- Title `docs: list the performance job among the CI jobs a release waits for` is a Conventional
  Commit subject. Title and body grepped for
  `CR-?[0-9]|batch|round|driver|coder|inspector|verifier|foreman|chief of staff|STALE|UNVERIFIED|\.agents/changes`
  -> no match, exit 1.
- Summary, Deliverables and Changes read against `git diff origin/main...HEAD`
  (`--stat`: 2 files, 17 insertions, 16 deletions): nothing claimed is missing, nothing delivered is
  unmentioned. "A red `perf` stops a release from being tagged": claim 2.
- Impacts says "No visual change: documentation only".
- Autonomous decisions match the three decisions of `02-answers.md`.
- Known gaps are true: `grep -n "ci-perf\|two jobs" CONTRIBUTING.md` and `sed -n '370,395p'` -> the
  target list names no `just ci-perf`; line 395 "`ci-visual` (in two jobs:" while ci.yml has four
  visual jobs. The `ci.guidelines.md` hang dump gap: carried from 0b2c073: same head, first pass
  (lines 50-55 name three jobs, ci.yml lines 785-786 run the dump in `perf` too).
- Requirements "No behaviour change" and Changelog "No user-facing change": the diff holds the two
  documents only (claim 1).
- Review line: `chantier log CR-566` -> "r1 inspector approved at 0577cefc", "committed as
  bc4ec7e", `push ... head=0b2c073 expected=bc4ec7e`. `git show <c> | git patch-id --stable` for
  bc4ec7e and 0b2c073 -> both `58e8eacccfef2dd9c14fc1df75deab6ac8f1b23d`: "rebased onto `main`
  unchanged, as `0b2c073`" is true.

## 12. Test plan: local gates name their SHA, and the pass exists: PASS (0b2c073)

Failed in the first pass; the line was rewritten. The posted body now says: "Local gates:
`just check` and `just preflight` (static and security stages on Windows) passed at `0b2c073`."

- `work/preflight-0b2c073.log`, first line `rm -rf out .artifacts`; line 6
  `check-no-merge-commits: passed (1 commits since origin/main, ...)`; line 41 `check: passed`;
  line 72 `ci-static: passed`; line 200 `security-scan: passed for commit
  0b2c073cd21d897b8126e36f3e196b95bc4e3836 (blocking findings 0, failures 0)`; line 201
  `ci-security: passed`; line 202: visual, viewer-graph, integration, acceptance, perf, report and
  gallery stages skipped on Windows; last line `exit 0`.
- `work/check-0b2c073.log` -> every step `passed`, `check: passed`.
- `chantier log CR-566` -> "before first push at 0b2c073: just check: pass", "just preflight at
  0b2c073: pass (first run)".
- `chantier handoff CR-566` -> no gate named in chantier.yaml; preflight was run by hand, not by
  `chantier gate`. This pass did not run it again.

## 13. Impacts: the quoted run output is current and names its attempt: PASS (0b2c073)

Failed in the first pass (attempt 1 output, no attempt named). The posted body now quotes run
47771371770 "second attempt; `integration (1)` failed on the first attempt and passed on the
second", on `main` at `0577cefc`.

- `gh run view 47771371770 --json headSha,headBranch,event,attempt,conclusion` -> `0577cefc20b2...`,
  `main`, `push`, attempt 2, `success`.
- `gh run view 47771371770 --attempt 1 --json jobs` -> run `failure`, `integration (1) failure`, the
  six other heavy jobs `success`. `--attempt 2` -> run `success`, `integration (1) success`.
- The `gh run view` line of each of the two documents at HEAD, with `<run-id>` = 47771371770, `diff`
  against the body's `text` block -> identical for both:

      integration (1) success
      integration (3) success
      integration (2) success
      acceptance (trust-security) success
      perf success
      stress (1) success
      stress (2) success

## Not blocking (outside the specification)

- CONTRIBUTING.md line 895 and release guideline line 96 name the `integration` legs and the
  `acceptance` shards, not `perf`, as the real-window proof when a local preflight stops at a
  locked screen. Unchanged by this PR; not a list of the jobs CI runs or a release waits for.

No background task was started. No image was captured or carried (documentation only).

VERIFIED
