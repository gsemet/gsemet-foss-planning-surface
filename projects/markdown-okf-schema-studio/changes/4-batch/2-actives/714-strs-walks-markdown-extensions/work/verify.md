# CR-714 delta verification (from fbb2a7e to 7f437c17)

Result: VERIFIED (C1 to C17 hold; some proofs carried, see C3, C6, C8, C9)
Head: 7f437c17c60ebf99e5430b9cfe04c77fce412e35
PR: 852, base main at db8e5200; PR run 52303470047 green at this head; heavy run 52287026757 green at 6e1d577
open: none
Limits: real VS Code and the Windows walks were not re-run at this head (C3, C8). Description of PR 852 not judged.

## The move

`git range-diff f341e19..fbb2a7e db8e5200..7f437c17`: the two commits keep their added and removed lines (context differs, in log.md and bench.ts); a third commit adds one blank line to requirements/tiers/log.md. `git diff db8e5200 7f437c17`: 28 files, none under src/. Own files that differ from fbb2a7e as whole blobs are those main also changed (log.md, five tests, checkboxToggle.test.ts, bench.ts). Per `help verifier-delta-matrix`, what the base changed alone touches no claim. Claims that could be counted or read at this head were judged again anyway.

## Claims

C1: PASS, judged at 7f437c17. `python -I verifier/counts-delta.py <worktree> 03-change-spec.md` (verifier/counts-delta.log).
    Base db8e520: 184 paths, without Tested by 13, without Accepted by 11. Head: 184, 11, 10 (2 and 1 fewer). markdown-extensions: 2 paths, 2 with tests_req in test/walks/, 2 with accepts_req.

C2: PASS, carried from fbb2a7e: the two StRS pages and the marked test files of the paths are the same blobs, and `git diff f341e19 db8e5200` shows no change to requirements/config.yml or sphinx/ (main only moved okf-schema to 0.22.0 and edited scripts/marker-baseline.json). The markers were recounted at head (C1).

C3: PASS. CI half judged at 7f437c17: PR run 52303470047, job visual-3, success: "legacy bold alerts read as panels, ..." (867 ms) and "a click on a radio choice moves the x ..." (375 ms) pass; tests 159, pass 159, fail 0, skipped 0.
    Windows local half carried from fbb2a7e (36 pass, 0 skipped): walk, shared reading and fixtures are the same blobs; bench.ts took main's changes and was not re-run on Windows (no heavy local run: low memory).

C4: PASS, carried from fbb2a7e: the walk file and shared reading are the same blobs. Of the five broken files, `git diff --stat f341e19 db8e5200` shows a change in mystGithubAlerts.ts only (main's tag handling; the bold marker pattern the break edited is not in that diff). The walks pass at head (C3).

C5: PASS, judged at 7f437c17. Same `grep -nE` as at fbb2a7e over the walk, the shared reading and gfm.acceptance.ts: 4 hits (two `.evaluate` readings, `__dirname`, the `fetch` made on purpose). None is an act on the product. The added bench member `appliedEdits()` is a reading.

C6: PASS. Bench, judged at 7f437c17 (visual-3 log): coloured rgb(176, 0, 32) on rgb(255, 243, 205), guarded rgb(26, 127, 55) on rgba(0, 0, 0, 0); the walk, which asserts no request to example.invalid and then records the one made on purpose, passes.
    Real VS Code, judged on heavy run 52287026757 at 6e1d577 (job acceptance (gfm)): the same four colours. Same limit as before: the acceptance probe is sent from the workbench page.

C7: PASS, judged at 7f437c17. The walk asserts the whole document, `appliedEdits().length` 1 and `ownUndoStep` true; it passes in visual-3 (C3).

C8: PASS, carried from 6e1d577: `gh run view 52287026757`: success; acceptance (gfm) and integration (1), (2), (3) success. Logs: "STEP done: mdext-001-s1-bold-alerts-and-colours (1950 ms)", "STEP done: radio-choice (2909 ms)".
    Not run at this head. Main has since changed src/ (mystGithubAlerts.ts and host-vscode/documents.ts among others), which the move rule does not count against the claim. Cover for it: (a) the MDEXT-001 fixture renders at head in the bench with the same reading (C3); its spans are inline and apart from the quotes, so main's new tag-line cases do not apply to them; (b) main's push run 52303464492 at db8e520, whose src/ equals the head's, passed integration (1), (2), (3) with radio-choice (2754 ms) and acceptance (gfm). That run does not hold the new MDEXT-001 acceptance, which has not run on that src/ in real VS Code.
    That main run is red in `static` and `acceptance (layout-width)`: not this CR's files.

C9: PASS, carried from fbb2a7e: evidence/mdext-001-s1-preview-ci.png (sha256 57cca420...) is byte-identical to gfm/mdext-001-s1.png of run 52287026757, downloaded this pass. Not reopened (unchanged image).

C10: PASS, judged at 7f437c17. `git diff db8e5200 7f437c17`: radioChoice.test.ts +2 marker lines, checkboxToggle.test.ts +1 marker line, nothing else. "PASS checkbox screenshot: gfm/r01..r04" in integration (1) of run 52287026757 (6e1d577) and of main's run 52303464492 (db8e520).

C11: PASS, judged at 7f437c17 (verifier/counts-delta.log): 6 SwRS, 22 scenarios, 0 with no marker.

C12: PASS, judged at 7f437c17. alertTitle.test.ts:99-105 renders `**note**` and `**WARNING**` and checks title and body; job static-unit success in PR run 52303470047.

C13: PASS, judged at 7f437c17. Main paths of MDEXT-001 == section 5 (True, 757 characters, 9 lines, 4 SwRS citations). `uv run --no-sync --group requirements python scripts/check_main_paths.py requirements`: "main paths: 108 StRS checked, 754 SwRS citations, all valid". CI static at head: "check: requirements-lint passed". The page's three steps: carried from fbb2a7e (C2 reason).

C14: PASS, judged at 7f437c17. `gh pr view 852`: body holds "Approved requirements changed", MDEXT-001, before and after, "Please review this text", the owner's agreement of 2026-12-26. StRS blob unchanged (approved_at 2026-12-28T05:21:43+01:00); the log entry names walks-markdown-extensions-Q1.

C15: PASS. PR run 52303470047 at 7f437c17: static (check-markers and requirements-lint "passed"), static-unit, static-windows, static-windows-unit, security success. The diff holds no baseline file. Driver's "before first push at 4d591a0: just check": carried from fbb2a7e: an earlier tree, superseded here by CI.

C16: PASS, judged at 7f437c17. PR run 52303470047 success, no failed job. visual-3: 379 s (13:24:14 to 13:30:33), against 400 s on main at db8e520 (run 52303464492); under 540 s. Walk times: 0.87 s and 0.38 s.

C17: PASS, judged at 7f437c17 (verifier/counts-delta.log): no file under src/; StRS changed: MDEXT-001 only; no `acceptance_exemption: true`.

## Notes for the closing (not claims)

- The posted body still names 3902dd0 and fbb2a7e. At this head: 159 walk-job tests pass, 0 skipped (not 36); walks 0.9 s and 0.4 s; visual-3 379 s, main db8e520 400 s; real VS Code proof is run 52287026757 at 6e1d577, to be stated as such.
- `$CHANTIER log CR-714` records an inspector approval at 2d75031, none at 7f437c17 (one blank line later): the Review box needs "carried from 2d75031" with that reason.
- The specification (section 1) says a bench reading added by another walk change is reused, not doubled. Main added `documentChanges()` (a count) since; this CR's `appliedEdits()` also gives the count, and is the only reading of `ownUndoStep`. Judged no failure: C7 holds and no existing reading gives the option.
- The first two commits fail the log format check on their own; the third fixes it (work/conflict-resolver/conflicts.md). Head passes.
- No background task started. Worktree clean. No heavy local run.
