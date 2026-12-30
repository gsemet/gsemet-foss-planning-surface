# CR-705 verification: NOT VERIFIED
Head: 3cb41f2272b0a52101950e83d43b315548b4fe44
- Failed: R1 (regression of the C6 fix): a logged-in machine's `status` can quote a launch command reading `<main machine>`, which cannot run.
- UNVERIFIED: C3 (before and after captures): on the user's word the Chief of Staff makes them on the main machine at the PR's head.
- UNVERIFIED: C7 (the Driver ran on mediacenter), in part: hand-back not reached, real Board's card not seen.
- UNVERIFIED: C8 (check-changed, CI, long gate), in part: the six CI checks at the head are still pending.
- UNVERIFIED: C9 (long gate on Windows): the steering session's run.

Repeat pass on the interdiff `c6a96285..3cb41f22` (`batch_status.py`, `away.py`, `figures.py`, `test_remote_brief.py`).
Host `mediacenter` (Linux, `LANG=fr_FR.UTF-8`). Base `78bc076449d59460ab9d0433ffebe0bf5d2f02b3`. Worktree clean.
PR https://github.com/gsemet/chantier/pull/768 (draft, open, head read equal to the head above).

## R1: regression found (FAIL), judged at 3cb41f22

`status` rewrites the Board's plugin folder to `<main machine>` on every line, the Board's own launch command included. The server returns that command unrewritten as `launch`, so the client's swap (`clients/remote.py`, `_Sender.__call__`, `out.replace(theirs, own)`) no longer matches.

The line a logged-in machine gets it in: `and <k> more arrivals: <cli> watch --once --after <seq>` (`forge/arrival_mark.py`, through `status`'s `closing_lines`). It shows with more than 10 untold arrivals and no watcher of the project on the Board's machine, to a CR Driver or a Foreman there, in the plain `status`.

Real run (`work/verifier/c6_probe_r4.py`: scratch Board, logged-in clone with its own plugin copy, 12 CRs filed), output `work/verifier/c6-run-r4.txt`:

```text
$ [mac] chantier status -> 0
  got: and 2 more arrivals: uvx --from "<main machine>" chantier --skill "<main machine>/skills/chantier" watch --once --after 11
  the quoted command, run as printed in the logged-in clone: exit 2
    error: Failed to parse: `<main machine>`
```

Same run on the previous head `c6a96285` (`work/verifier/c6-run-r4-previous-head.txt`):

```text
  got: and 2 more arrivals: uvx --from "<the clone's own plugin copy>" chantier --skill "<that copy>/skills/chantier" watch --once --after 11
  the quoted command, run as printed in the logged-in clone: exit 1
    error: watch: --after 11 is past the journal's end (0)
```

Weight of it: rare condition, and the correct form did not do its job there either (`watch` never goes to the Board, so it reads the clone's empty journal; not this CR's). Still, the line was the machine's own command before this round and is now unparsable.

By reading, not run: the dev mode's `uv run --no-sync --project "<root>"` and a planning surface's `--project "<folder>"` are rewritten by the same pattern. No other `status` line a logged-in machine gets quotes the command: `watch: not running` is suppressed for the Board's children (`VIA_SERVER`), `pull path:` needs a watcher of that session on the Board's machine. A way out: leave the Board's `launch` text unrewritten in `without_board_paths`, for the client to swap.

## Claims

C1 PASS, judged c6a9628, carried from c6a9628: the interdiff touches no Board row. `test_a_board_row_names_the_other_machine_its_cr_runs_or_ran_on` passed then and failed with the base's code (`KeyError: 'environment'`); it is in the full run at 3cb41f22 (C10).

C2 PASS, judged c6a9628, carried from c6a9628: no web file changed. `test_the_card_names_its_other_machine_last_in_its_band` passed then and failed with the base's code; in the full run at 3cb41f22.

C3 UNVERIFIED, judged 3cb41f22: no capture made by this pass. On the user's word (2026-12-30) the Chief of Staff makes them on the main machine at the PR's head. Nothing installed, no image looked at.

C4 PASS, judged c6a9628, carried from c6a9628: no guide, topic or help file changed. `help add-machine` gave the same text on `claude`, `copilot` and `t3code`, each exit 0; `help --for` of both steering roles lists it.

C5 PASS, judged c6a9628, carried from c6a9628: the guide did not change. The four T3 Code pages were read on 2026-12-30, all HTTP 200, and hold what the guide names from them. Only from the mediacenter set-up or this repository, on none of the pages: the "Linked machines" label; `claude` in `~/.local/bin`, outside the background service's PATH; distribution packages too old; the git 2.39 floor; plain sign-ins per Linux account.

C6 PASS as worded, judged 3cb41f22 (see R1 for what the fix breaks).
- Real run at the head, `work/verifier/c6-run-r4.txt`: `status`, `status CR-101`, the seven briefs and `rules` from the logged-in clone, a Board running: `lines holding a main-machine path: none`. At `c6a96285` the same probe finds the `server:` line.
- The main machine's lines are unchanged: its `batch:` line names the floor path (same file), its `server:` line the source folder and its watch lines the full command (`work/verifier/c6-run-r4-main.txt`).
- The planning surface: `test_a_logged_in_machine_is_told_no_path_of_the_main_one` runs in one, with a recorded running Board and a blocked planning sync; in the full run at the head.
- Fails on the base for `status`: that one test, head's tests over the base's `src` in a scratch clone, `1 failed`, `status` showing the floor path, the surface's path and the plugin folder (`work/gates/verifier-r4-base-c6-test.txt`).

C7 UNVERIFIED in part, judged 3cb41f22. `status CR-705`: `CR-705 working on mediacenter, heard 0 min ago r4/4`; `handoff CR-705`: `elsewhere: its Driver runs on mediacenter`. Not proved: the record through to hand-back (not reached), and the real Board's card showing the name (the real Board does not run this head).

C8 UNVERIFIED in part, judged 3cb41f22. `check-changed` on mediacenter is covered by C10's full run. CI at the head, `gh pr checks 768` at 23:32 +01:00, run 52850836504: `just check` (ubuntu, windows 1/2, windows 2/2), `just eval-dry-run` (ubuntu, windows), `just scenario (ubuntu-latest)` all `pending`. No long gate pass at the head (`long gate -`); none run by me.

C9 UNVERIFIED, judged 3cb41f22: the long gate on the Windows machine is the steering session's; not run here.

C10 PASS, judged 3cb41f22. `just check` in the worktree, `LANG=fr_FR.UTF-8` unchanged, 23:15:24 to 23:31:59 +01:00, exit 0: `5466 passed, 75 skipped in 991.98s`; format, lint, mypy (813 files) and biome clean; `release-notes ... ok`. Log: `work/gates/verifier-r4-just-check.txt`. The card keeps the Verifier off the suite; it was run because C10 names the Verifier.

## Section 5 and the baseline

Carried from c6a9628 (`board/key.py` and the five tests unchanged): the base fails the five French-git and clock-tick tests, the CR passes them. All five are in the full run at 3cb41f22.

## Clean-up

Both scratch Boards stopped with their own `board.stop` (header `X-Chantier-Board-Key: <key>`), HTTP 200 each; neither address answers, neither process exists, both background tasks ended with exit 0. The full check's task ended with exit 0. My scratch folders (`c6`, `c6old`, `base-c6`) are removed. Outside the written folders: pytest's default temporary folder and uv's caches.
