# Spec critic, batch-11 (CR `ci-split`)

Checked: `03-change-spec.md` against `01-intent.md`, `02-answers.md` (item 8) and `origin/main`
0e7bcf5f (fetched 2026-12-01, no change since the spec was written). Also read CR-529's branch
`chantier/batch-11/cr-529-fix-the-hol-scan-findings-and-add-a-secu` at 3aa38348, because this CR
now goes above it.

Verdict: not ready. One blocking finding (1), and it is a text-only fix. Findings 2 to 4 are
should-fix and take the same edit pass.

## What holds (checked on main 0e7bcf5f)

- ci.yml: `integration` 318-362 (output 326, step 349/350, upload 360), `stress` 426-465
  (continue-on-error 433, step 453, upload 463), `report` 591-662 (downloads 639-645, comment
  619-624), `heavy` input line 10, `tag-release` gates 759/788. All match. The pattern
  `e2e-integration-*-attempt-*` does not match a pre-change `e2e-integration-attempt-<n>`, and it
  does not collide with any other upload name.
- `STUDIO_E2E_RUN_ID` is pinned per run (ci.yml line 55). So the earliest-part alignment of the
  campaign (`_align_campaign`) applies to the integration parts. `validateReviewEvidence` needs
  `scope: all` and `status: passed`, and the merged manifest gives both.
- justfile: `ci-visual PART` 328, `ci-integration` 373, `ci-stress` 436 (comment 426-435),
  `ci-report` 494 (503/505/506), `preflight` 528/544. All match.
- run-tests.ts: `main` order 229-235 and parse at 268 match. `trustedLaunches` is at
  trustedParts.ts line 83 (spec: "line 146"; the file has fewer lines). `TRUSTED_PART_STEPS` part 2
  is `real-input`, `preview-editing`. The no-scenario log lines are at run.ts 128 and
  untrusted-suite.ts 52.
- Stress arithmetic: 21 trusted scenarios give 11 and 10 by position parity. A shard deadline is
  2 min + 121 x 6 s, about 14 min, under the 30-min job timeout. Count of `PASS stress` lines:
  21 x 11 + 11 = 242. All correct. `stressDeadlinePlan` reads `hostStressPlan`, so it follows the
  shard.
- `select_e2e_run.py` 47/52 and docstring, CORE-076 lines 82/88/120/121/125/172/192,
  `req_lifecycle: proposed` / `status: stable`, release-process line 73 and CONTRIBUTING line 670:
  all as the spec says.
- The invariants of the intent are kept: the same tests and rounds, the same gates and the same
  local targets (no part means today's run).

## Findings

1. **Blocking. The spec still carries the open points that item 8 settled, and one of them
   contradicts the ruling.**
   - "Decisions" item 3 says "At most 6 rounds (item 3; see open point 1)". Item 8 says that
     batch-11's `max_rounds` 3 applies and that the 6-round limit does not carry over. A Coder or
     Foreman reading Decisions gets the wrong limit.
   - "Place" ends "Rounds: see open point 1".
   - The section "Open points (not settled here; for the Chief of Staff)" is still open.
   - "Overlap with CR-529" ends "Neither CR depends on the other: in the stack, either order works".
     Its `AGENTS.md` row says "the second to land keeps both words".

   Fix:
   - Decisions 3 becomes "At most 3 rounds (batch-11 `max_rounds`, item 8)".
   - Drop "Rounds: see open point 1".
   - Replace "Open points" with the two rulings of item 8 (in "Settled questions").
   - State the stack order: above CR-529. This CR writes the `AGENTS.md` CI-jobs bullet on
     CR-529's wording, which now reads "`just ci-security` (job `security` ...)", "A pull request
     runs only the simulated jobs and `security`;", "stress with `just ci-stress [REPEAT]`".

2. **Should-fix. The line anchors are main's, but the Coder's base is now CR-529's head.** On
   3aa38348:
   - ci.yml gains the `security` job at lines 131-155 before `integration`, so every ci.yml line in
     the spec moves by about +26.
   - The justfile gains about 70 lines before `ci-integration` (new recipes up to and after
     `ci-static`). The `preflight` hunk adds `just ci-security` and changes the Windows comment.
   - The AGENTS.md CI-jobs bullet moves (about lines 90-98) and is reworded.
   - `docs/how-we-test.md` and `CONTRIBUTING.md` shift.
   - The overlap table calls the CONTRIBUTING edits "separate passages". In fact CR-529 adds a
     `just ci-security` line inside the same paragraph as line 294 (`just ci-integration`).

   Fix: one sentence under "Written against": "lines are those of main 0e7bcf5f. The base is
   CR-529's head, so find each place by its job, recipe or heading name". Also correct the
   CONTRIBUTING row: same paragraph, adjacent lines, edit on CR-529's wording.

3. **Should-fix. Existing CORE-076 workflow tests must change, and the spec does not name them.**
   The Evidence says that the existing tests of tag-release, pages, gallery and checks pass
   unchanged. That is right, but three other tests break by design, and an Inspector could read
   their edits as weakening:
   - `test_a_consumed_artifact_is_announced_by_its_job` (test_workflows.py 1159-1179). For a matrix
     job it hard-codes `matrix.group` in the upload name, and it asserts
     `"e2e-integration" in REQUIRED_ARTIFACTS`.
   - `test_report_merges_each_stage_from_the_attempt_that_produced_it` (1208-1247). It asserts that
     the integration download has `merge-multiple: true`, path `out/reports/`, no `*` in the
     pattern, and the `e2e-integration-attempt-<n>` re-run cases.
   - The `test_select_e2e_run.py` fixtures `GOOD_JOBS` (line 20) and `ATTEMPT_1` (line 252) with
     bare names.

   Fix: list these three under Evidence as "changed, with the same intent: the integration download
   moves to the per-artifact-folder form that the acceptance assertions already use, and each part
   keeps its newest attempt", and keep the pre-change run cases in `test_select_e2e_run.py`.

4. **Minor. Wrong line references.**
   - `hostStressPlan` is at `test/shared/stressPlan.ts` line 116, not 265 (the file has 129 lines).
   - `trustedLaunches` is at `test/shared/trustedParts.ts` line 83, not 146.

## Note (no change asked)

- Shard 1 still opens the `--untrusted-only` window, which logs "no scenario ... asked for"
  (about 20 s of VS Code launch). This is harmless and keeps `ci-stress` unchanged. The Coder may
  skip that launch when the shard owns no untrusted scenario, but the spec need not ask for it.
