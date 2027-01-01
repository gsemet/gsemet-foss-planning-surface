# CR-705 verification: VERIFIED
Head: dbfd71f26cd67b965310e6a10f42aef69f4f6d27
- R1 of the last pass: fixed.
- UNVERIFIED: C3 (before and after captures): the Chief of Staff's, on the user's word.
- UNVERIFIED: C7 (the Driver ran on mediacenter), in part: hand-back not reached, real Board's card not seen.
- UNVERIFIED: C8 (check-changed, CI, long gate), in part: two CI checks at the head still pending.
- UNVERIFIED: C9 (long gate on Windows): the steering session's run.

Repeat pass on the interdiff `3cb41f22..dbfd71f2` (`status/away.py`, `tests/test_remote_brief.py`).
Host `mediacenter` (Linux, `LANG=fr_FR.UTF-8`, git 2.56.1). Base `78bc076449d59460ab9d0433ffebe0bf5d2f02b3`. Worktree clean.
PR https://github.com/gsemet/chantier/pull/768 (draft, open, head read equal to the head above). Its description was not judged.

## R1: fixed, judged at dbfd71f2

Real flow: `work/verifier/c6_probe_r4.py` (scratch Board at dbfd71f, logged-in clone with its own plugin copy, 12 CRs filed), output `work/verifier/c6-run-r5.txt` (paths under `work/scratch/r5v` shortened to `<r5v>`):

```text
$ [mac] chantier status -> 0
  got: and 2 more arrivals: uvx --from "<r5v>/mac-plugin" chantier --skill "<r5v>/mac-plugin/skills/chantier" watch --once --after 11
  the quoted command, run as printed in the logged-in clone: exit 1
    error: watch: --after 11 is past the journal's end (0)
```

The command is now the logged-in machine's own and starts (at 3cb41f22 it read `<main machine>`, exit 2: `work/verifier/c6-run-r4.txt`).

The new test, in a planning surface, plugin and dev mode, with the C6 test, in a scratch clone at the head:
- at the head: `3 passed, 6 deselected` (`work/gates/verifier-r5-new-test.txt`);
- with 3cb41f22's `away.py` put back: `2 failed, 1 passed`, both new cases quoting `<main machine>` (`work/gates/verifier-r5-new-test-old-away.txt`).

The exit 1 that remains is not held against the CR: the same at c6a96285 (`work/verifier/c6-run-r4-previous-head.txt`, the run before the rewrite of this line came in), `watch` reads the clone's own journal, no claim of the specification covers it, and the PR's Known gaps names it.

## Claims

C1 PASS, judged c6a9628, carried from c6a9628: the interdiff touches no Board row. `test_a_board_row_names_the_other_machine_its_cr_runs_or_ran_on` passed then and failed with the base's code; it is in the full run at dbfd71f2 (C10).

C2 PASS, judged c6a9628, carried from c6a9628: no web file changed. `test_the_card_names_its_other_machine_last_in_its_band` passed then and failed with the base's code; in the full run at dbfd71f2.

C3 UNVERIFIED, judged dbfd71f2: no capture made by this pass; the Chief of Staff makes them on the main machine. No image looked at.

C4 PASS, judged c6a9628, carried from c6a9628: no guide, topic or help file changed. `help add-machine` gave the same text on `claude`, `copilot` and `t3code`, each exit 0; `help --for` of both steering roles lists it.

C5 PASS, judged c6a9628, carried from c6a9628: the guide did not change. The four T3 Code pages were read on 2026-12-30, all HTTP 200, and hold what the guide names from them. Only from the mediacenter set-up or this repository, on none of the pages: the "Linked machines" label; `claude` in `~/.local/bin`, outside the background service's PATH; distribution packages too old; the git 2.39 floor; plain sign-ins per Linux account.

C6 PASS, judged dbfd71f2.
- Real run at the head (`work/verifier/c6-run-r5.txt`): `status`, `status CR-101`, the seven briefs and `rules` from the logged-in clone, a Board running: `lines holding a main-machine path: none`.
- The `status` that quotes the arrivals command, read whole (`work/verifier/r5_full_status.py`, output `work/verifier/r5-full-status.txt`, Board key masked): `lines holding a main-machine path or `<main machine>`: none`; its `server:` line names no source folder.
- The main machine is unchanged: its `batch:` line names the floor path, its `server:` line the source folder, its arrivals and watch lines its own command (same two files).
- The planning surface: `test_a_logged_in_machine_is_told_no_path_of_the_main_one` passes at the head (R1's runs).
- Fails on the base for `status`: carried from 3cb41f2: the test's checks are unchanged, only its login moved to a helper (`work/gates/verifier-r4-base-c6-test.txt`).

C7 UNVERIFIED in part, judged dbfd71f2. `status CR-705`: `CR-705 working on mediacenter, heard 0 min ago r5/5`; `handoff CR-705`: `elsewhere: its Driver runs on mediacenter`. Not proved: the record through to hand-back (not reached), and the real Board's card showing the name.

C8 UNVERIFIED in part, judged dbfd71f2. CI at the head, `gh pr checks 768` at 10:54 +01:00, run 52939351504: pass: `just scenario (ubuntu-latest)`, `just eval-dry-run` (ubuntu, windows), `just check (windows-latest, 2/2)`; pending: `just check (ubuntu-latest)`, `just check (windows-latest, 1/2)`. `check-changed` on mediacenter is covered by C10's full run.

C9 UNVERIFIED, judged dbfd71f2: the long gate on the Windows machine is the steering session's; not run here.

C10 PASS, judged dbfd71f2. `just check` in the worktree, `LANG=fr_FR.UTF-8` unchanged, 10:38:30 to 10:54:35 +01:00, exit 0: `5468 passed, 75 skipped in 963.31s`; format, ruff, mypy (813 files) and biome clean; `release-notes ... ok`. Log: `work/gates/verifier-r5-just-check.txt`. Run by this role because C10 asks it of the Verifier at the head, on a French locale that CI does not cover.

## Section 5 and the baseline

Carried from c6a9628 (`board/key.py` and the five tests unchanged): the base fails the five French-git and clock-tick tests, the CR passes them. All five are in the full run at dbfd71f2.

## Clean-up

The scratch Board was stopped with its own `board.stop` (header `X-Chantier-Board-Key: <key>`), HTTP 200; its address no longer answers, PID 1451507 does not exist, the `board` entry is gone from `board.json` (still there on the stop script's immediate read, gone on the next). Both background tasks (Board, full check) ended with exit 0. My scratch folders (`r5v`, `r5t`) are removed. Outside the written folders: pytest's default temporary folder and uv's caches.
