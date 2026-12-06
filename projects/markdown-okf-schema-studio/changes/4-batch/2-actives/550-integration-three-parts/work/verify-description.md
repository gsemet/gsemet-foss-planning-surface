# Verify CR-550 PR description (posted, PR #613), pass 3

Head: 85c757fca7d87ca07c1b7c989f595bd5002dab8b

Only the posted description was judged, at 85c757fc (`gh pr view 613 --json title,body,headRefOid,commits,baseRefName` -> head 85c757fc, base main, draft). The code verdict in verify.md is not reopened. All rules were applied in this pass; each failure below has replacement text.

## Failed

1. Blast radius, a false claim. 85c757fc.
   - Body: "rolling back is a revert, but runs made in between are refused by the site selection."
   - `python work/verifier/rollback_probe.py <e0349df3:scripts/select_e2e_run.py>` on the three-part run 47692771922 -> integration jobs (1), (2), (3) and artifacts `e2e-integration-1/2/3-attempt-1`; `old jobs_problem: None`; `old validate_run: (None, 'studio-reports-attempt-1')`. The selection that a revert brings back ACCEPTS such a run.
   - Fix: "rolling back is a plain revert; the earlier selection still accepts the reports of a three-part run (it ignores the third part)."

2. Test plan, repeated runs: wrong history. 85c757fc.
   - Body: "on the same two commits before the last rebase (head 4dc0835)".
   - `chantier log CR-550`: 20:03:53 push 4dc0835 -> b9affae; 21:24:03 push b9affae -> 85c757f. Two rebases follow 4dc0835; the head before the last one is b9affae, whose only heavy run was red (`gh run view 47695277946 --json headSha,conclusion` -> b9affae, failure).
   - Fix: "at 85c757f (carried from 4dc0835: identical patches, two clean rebases since)". Same in Known gaps ("before the last two rebases").

3. Test plan, repeated runs: leg durations missing. 85c757fc.
   - The specification ("In CI only") requires, for each run, its id, the duration of each integration leg and of part 1's trusted launch. The body gives no leg duration for the three runs.
   - Fix, from verify.md claim 15: 47692771922 7m59/7m53/3m31, 424 s; 47692781064 8m12/8m52/3m21, 423 s; 47692790566 7m59/8m18/3m28, 423 s (keep each trusted-launch figure with its run as verify.md lists them: 424/423/423).

4. Test plan, local gates and SHAs. 85c757fc.
   - Project template: "Local gates: targets run and their counts". No count is given.
   - "(Windows: static and security stages only)" is the AGENTS.md note on `just preflight`, not on `just check`: `just check` at this head ran the unit tests (`out/reports/check/unit.log`: tests 6021, pass 6014, fail 0, skipped 7) and the release tests (`release-tests.log`: 585 passed). `just preflight` is not claimed and was not run at this head (coder/r1.md ran it before the first commit).
   - The "New or changed tests" and "Requirements" boxes name no SHA.
   - Fix: "Local gates: `just check` passed at 85c757f: 6014 unit tests passed, 7 skipped, 0 failed; 585 release tests passed. `just preflight` was not run at this head." and add "at 85c757f" to the two boxes (preflight may also go in Known gaps).

5. A delivered change is not mentioned. 85c757fc.
   - `git diff e0349df3..HEAD -- test/integration/run-tests.ts`: `mainAcceptance(...)....finally(finishProcess)`. The acceptance runner now also exits explicitly and logs leftover handles; the body speaks of the integration runner only.
   - Fix: in Summary and Changes, "the integration and acceptance runners exit once their run is over".

6. Known gaps: "unrelated" stated as fact with no proof. 85c757fc.
   - Body: "red on unrelated step failures (`preview-editing`, `checkbox-toggle`, `stock-coexistence`, one `static-windows` job with no message)". verify.md proves no cause for any of them and says of `static-windows` "cause not proven" (claim 15).
   - Fix: "red on other step failures whose cause is not established (...)".

7. Autonomous decisions is incomplete. 85c757fc.
   - Rule: every decision an agent took without the user. `02-answers.md` answer 2 (an agent's answer) is missing: repeated heavy runs without the gallery are the proof that the launch timeout is gone, and a red run on `main` after the merge becomes a new change.
   - Fix: add that bullet; after the rebases, also say that one run at the current head plus the three carried runs were taken as enough.

## Holds

- New or changed tests fail on the previous code (now run; earlier passes did not): head's tests over `git archive e0349df3` -> pytest `test_ci_parts.py`, `test_select_e2e_run.py`: 11 failed, 59 passed; `runnerArgs`: 4 of 16 fail; `mergeIntegrationParts`: 6 of 10 fail; `integrationRunEnd`: does not build (`Could not resolve "../shared/runnerExit"`, `realInputNames`).
- Runner claims: `test/shared/runnerExit.ts`, `launchWatchdog.ts` (two polls), `reload-suite.ts` (steps), `scenarioLog.ts` (line format) match the body. `hangWatchdog.ts` is not in the diff ("No threshold is raised").
- Report and selection bullet: matches `scripts/select_e2e_run.py` and `merge-integration-parts.mjs`. `ci.yml` and justfile bullets match the diff.
- Heavy dispatch box (47703676643): verify.md claims 6-13. CI green box: `gh pr checks 613` -> 11 pass, 10 skipping.
- Review box: log 19:39:11, move approved at 4dc0835; patches identical (verify.md claim 1).
- Changelog box: no `CHANGELOG.md` in the diff. Requirements: CORE-076 and `requirements/tiers/log.md` in the diff.
- Stacking statement: carried from pass 2 (same head). Template sections all present and filled, Autonomous decisions now present, "No visual change" with its reason, no image, no internal id or role name, title in Conventional Commit form, no UNVERIFIED or STALE mark.

NOT VERIFIED
