# CR-566 verification, round 1

Head: 0b2c073cd21d897b8126e36f3e196b95bc4e3836

PR https://github.com/gsemet/markdown-okf-schema-studio/pull/642 (draft), base origin/main
afff57673c3414baa92325b3dd8173770f3a6f06. All claims judged at 0b2c073. Commands run from the
worktree. No build or gate was run there (a `just preflight` of the launcher was running).

Outcome in short: the two documents are right (claims 1 to 9). The PR description is not
(claims 12 and 13): fixing them needs a body edit only, no commit.

## 1. Head, base and scope: PASS (0b2c073)

`git rev-parse HEAD` -> `0b2c073cd21d897b8126e36f3e196b95bc4e3836`; `git status --short` empty at start.
`git rev-parse origin/main` -> `afff57673c3414baa92325b3dd8173770f3a6f06`.
`git diff --name-only origin/main...HEAD` ->
`.agents/guidelines/release-process.guidelines.md`, `CONTRIBUTING.md` (the guideline is in scope:
`02-answers.md`, decision 1). `git diff --check origin/main...HEAD` -> clean.
`git log --merges origin/main..HEAD` -> none.
`git diff --quiet origin/main HEAD -- .github/workflows/ci.yml justfile` -> unchanged.

## 2. Facts of ci.yml at the head: the reference (0b2c073)

`git grep` and a full read of `.github/workflows/ci.yml`:
- heavy `if` (push to main or dispatch heavy) on lines 495 `integration`, 550 `acceptance`,
  615 `stress`, 748 `perf`;
- line 503 `part: [1, 2, 3]`; line 561 `group: [trust-security]`; line 624 `shard: [1, 2]`; `perf` has no matrix;
- line 755 `timeout-minutes: 13` (perf job), line 781 `timeout-minutes: 11` (perf step);
- line 983 `tag-release` needs `[checks, release-check, integration, acceptance, stress, perf]`;
  lines 1003 and 1034 require `needs.perf.result == 'success'`; line 1022 writes `- perf: $PERF`;
- line 954 `checks` does not need `perf`.

## 3. CI jobs paragraph of CONTRIBUTING.md: PASS (0b2c073)

`sed -n '415,425p' CONTRIBUTING.md` -> "the three `ci-integration` parts, the `ci-acceptance`
shards, the two `ci-stress` shards and the `ci-perf` job, `perf`" are heavy; "tagged only when the
four heavy jobs (`integration`, every `acceptance` shard, `stress` and `perf`, ...)". Matches claim 2.

## 4. perf step timeout: PASS (0b2c073)

`git grep -n -e '`perf` step at' -e "13 and 11" HEAD -- CONTRIBUTING.md` ->
line 749 "`perf` step at 11)", line 605 "(13 and 11 minutes)". ci.yml lines 755 and 781: 13 and 11.

## 5. "How to Release" steps 1 and 5 of CONTRIBUTING.md: PASS (0b2c073)

`git diff origin/main...HEAD` and grep: step 1 (lines 813-821) names `perf`, "the three legs of
`integration`, the two of `stress`, every `acceptance` shard and `perf`", command selects `perf`;
step 5 (lines 900-909) names `perf`, "four heavy jobs", summary lists `perf`. Matches claim 2.

## 6. "a `perf` failure fails neither `report` nor `checks`": PASS (0b2c073)

ci.yml line 954: `checks` needs no `perf`. Line 797: `report` runs with `!cancelled()`.
`sed -n '711,737p' justfile` (`ci-report`): the perf block copies the artifact or echoes
"perf stage: no perf artifact" and never sets `failed=1`.
`grep -rn perf scripts/e2e-campaign.mjs scripts/merge-integration-parts.mjs scripts/select-acceptance-attempts.mjs`
-> no match. Read from the code; no run with a red perf was exercised.

## 7. Release guideline: PASS (0b2c073)

`sed -n '56,100p;155,182p' .agents/guidelines/release-process.guidelines.md` -> lines 67 and 168
list `integration (1)`, `(2)`, `(3)`, every `acceptance` shard, `stress (1)`, `stress (2)` and
`perf`; line 74 command selects `perf`. Matches claim 2.

## 8. Stale phrases: PASS (0b2c073)

`git grep -n -e "three heavy jobs" -e 'two `ci-integration`' -e 'both legs of `integration`' -e '`perf` step at 12' HEAD -- CONTRIBUTING.md .agents/guidelines/release-process.guidelines.md`
-> no output, exit 1. The same on origin/main in CONTRIBUTING.md -> lines 415, 424, 749, 814, 905.

## 9. The new gh run view --jq command, from both documents: PASS (0b2c073)

The command line was extracted from each file (grep), `<run-id>` replaced, and evaluated. The two
lines are byte-identical (`diff` -> identical), exit 0.

Run 47771371770 (push, main 0577cefc, latest attempt = 2), same output from both files:

    integration (1) success
    integration (3) success
    integration (2) success
    acceptance (trust-security) success
    perf success
    stress (1) success
    stress (2) success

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
`visual-scope` pass (run 48000562401, headSha 0b2c073); the other jobs skipping.
`chantier handoff CR-566`: no long gate configured; "[ ] long gate passed" unchecked.

## 11. Description against the diff, rendering, known gaps: PASS (0b2c073)

- `gh api .../pulls/642 -H "Accept: application/vnd.github.html+json" --jq .body_html`: sections,
  table, code block and checkboxes render; no image.
- Grep of title and body for CR/batch/role names, STALE, UNVERIFIED -> no match.
- Title is a Conventional Commit subject. Deliverables and Changes match the diff; the "12 minutes
  in one place, 11 in another" before state is origin/main lines 749 and the Performance KPIs section.
- Impacts says "No visual change: documentation only".
- Autonomous decisions match the three decisions of `02-answers.md`.
- Known gaps are true: CONTRIBUTING.md lines 375-393 list no `just ci-perf`; the sentence
  "`ci-visual` (in two jobs:" remains while ci.yml has four visual jobs; `ci.guidelines.md`
  lines 50-55 name only three jobs for the hang dump while ci.yml lines 785-786 run it in `perf`.
- Review box: `chantier log CR-566` has "r1 inspector approved at 0577cefc", "committed as bc4ec7e",
  push 0b2c073 expected bc4ec7e. `git show <c> | git patch-id --stable` for bc4ec7e and 0b2c073 ->
  both `58e8eacccfef2dd9c14fc1df75deab6ac8f1b23d`: "rebased onto main unchanged" is true.
- Earlier preflight statement, content: `work/preflight-bc4ec7e.log` -> `fail 1`, "one search per
  wikilink name runs at a time"; `preflight2-bc4ec7e.log` -> `fail 1`, "a missing source that comes
  back renders again by itself"; `preflight3-bc4ec7e.log` -> `check: passed`, `ci-static: passed`,
  `ci-security: passed`, no recipe error. `work/check-0b2c073.log` -> `check: passed`.

## 12. Test plan: the preflight proof names no SHA: FAIL (0b2c073)

`gh pr view 642 --json body` -> "`just preflight` (static and security stages on Windows) passed
before the last clean rebase onto `main`, on the third run". `grep bc4ec7e` on the body -> no match.
The pass was at bc4ec7e (claim 11). A carried proof has to read "at `0b2c073` (carried from
`bc4ec7e`: clean rebase)" (`help verifier-description`; PR template rule "Each proof names its SHA").
If the preflight now running at 0b2c073 passes, citing it instead also closes this.

## 13. Impacts: the quoted run output is superseded: FAIL (0b2c073)

The body quotes run 47771371770 with `integration (1) failure`. The command on that run now prints
`integration (1) success` (claim 9). The quoted block is attempt 1:
`gh run view 47771371770 --attempt 1` -> run failure, `integration (1) failure`, lines in the quoted
order. `gh api .../actions/runs/47771371770/attempts/2` -> started 2026-12-08T01:27:12Z,
conclusion success, i.e. before the PR was opened (ship 2026-12-08T06:14:26Z). The body names no
attempt, so it reads as a red heavy run of `main`. Fix: quote the current output, or say "attempt 1;
the re-run of the failed job passed".

## Not blocking (outside the specification)

- CONTRIBUTING.md line 895 and release guideline line 96 name the `integration` legs and the
  `acceptance` shards, not `perf`, as the real-window proof when a local preflight stops at a
  locked screen. Unchanged by this PR; not a list of the jobs CI runs or a release waits for.
- The "CI green" box is unchecked while CI is green at 0b2c073 (claim 10).

NOT VERIFIED
