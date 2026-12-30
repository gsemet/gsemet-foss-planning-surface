# CR-705 verification: NOT VERIFIED
Head: c6a96285ae5ab89152bf73f3e0a026bcc12d20d4
- Failed: C6 (no path of the Board's machine for a Driver elsewhere): `status` still names the Board's plugin folder.
- UNVERIFIED: C3 (before and after captures): Chromium cannot start here; the `card.css` look is unproved too.
- UNVERIFIED: C7 (the Driver ran on mediacenter), in part: hand-back not reached, real Board's card not seen.
- UNVERIFIED: C8 (check-changed, CI, long gate), in part: the six CI checks at the head are still pending.
- UNVERIFIED: C9 (long gate on Windows): the steering session's run.

Full pass. Host `mediacenter` (Linux, French git). Base `78bc076449d59460ab9d0433ffebe0bf5d2f02b3`.
PR https://github.com/gsemet/chantier/pull/768 (draft, head read equal to the head above).
Every claim below is judged at `c6a96285ae5ab89152bf73f3e0a026bcc12d20d4`. Worktree clean.

## Claims

C1 PASS. `test_a_board_row_names_the_other_machine_its_cr_runs_or_ran_on` (`tests/test_environment_shown.py`): a merged CR keeps `Mac`; never elsewhere, taken back and only waiting (`--later`) give null; no `/m/demo` path in the rows. Passes at the head (the targeted run below); with the base's code it fails with `KeyError: 'environment'`.

C2 PASS. `test_the_card_names_its_other_machine_last_in_its_band` runs `crCard` under node (en and fr, working and merged, none, escaping, tiny). Passes at the head; with the base's code it fails (no `machine` span, the empty `place` span still there).

C3 UNVERIFIED. No capture: `BrowserType.launch: Host system is missing dependencies to run browsers` (needs `sudo playwright install-deps`). Detail and how to reproduce: `work/verifier/evidence/before-after.md`. No image exists, so none was looked at for the username or home folder.

C4 PASS. `CHANTIER_HOST=claude`, `copilot` and `t3code`, `help add-machine`: each exit 0, the same text. `help --for chief-of-staff` and `help --for foreman` list `add-machine`. `test_the_add_machine_guide_is_the_steering_roles_and_names_what_it_must` passes at the head; with the base's code it fails with `KeyError: 'add-machine'`.

C5 PASS. Read on 2026-12-30 22:01 +01:00 against https://t3.codes/docs/install, /cli, /remote-access, /providers-claude (all HTTP 200).
- On the pages: `t3 service install` and status, Settings → Environments → Linked environments, the Environments map, `t3 pair`, `t3 up --lan`, the "Command" setting (on the install page), `claude auth login`, `t3 project add <path>`.
- On none of the four pages, from the mediacenter set-up or this repository: the "Linked machines" label on the map; `claude` installed in `~/.local/bin`, which the background service's PATH does not hold; distribution packages too old; the git 2.39 floor; plain sign-ins per Linux account.
- The login fallback, `uvx --from "$P" chantier --skill "$P/skills/chantier" login --help` with the installed plugin's folder as `$P`: exit 0, usage shows `--project`, `--environment`, `--no-default`, `[link]`. `registered as <name>` matches `login.py`.
- The guide names no machine, address or account.

C6 FAIL. A real run: a scratch board, a logged-in clone with its own copy of the plugin, a CR taken for it (`work/verifier/c6_probe.py`, output `work/verifier/c6-run.txt`). All seven briefs, `status CR-101` and `rules` name no path of the Board's machine; the `batch:` line says `floor: in your brief`; the main machine's line still names the floor path. But `status` from the logged-in machine prints:

```text
server: running, PID 1033616, chantier 0.20.0, <the Board's clone>/skills/chantier/scripts/cli/src/chantier, read-only: http://127.0.0.1:40505/?k=<key> (...)
```

That is the Board's plugin folder, which section 4 and C6 exclude ("Another such path the check finds in a brief or in `status` is fixed here"). Source: `server_line` in `skills/chantier/scripts/cli/src/chantier/status/figures.py` (lines 81-88, unchanged by this CR) prints `server.get("build_note") or server.get("source")`. A logged-in machine's command is served by a running Board, so it gets this line. The CR's test passes because no board runs in it (`server: not running`).
The same line from the real Board, run from mediacenter with the prompt's `status`, names the main Windows machine's plugin folder, user name included: `C:/Users/<user>/Projets/chantier/skills/chantier/scripts/cli/src/chantier`.
The test `test_a_logged_in_machine_is_told_no_path_of_the_main_one` passes at the head; with the base's code it fails on `status` (the floor path).

C7 UNVERIFIED in part. Seen: `status CR-705` "working on mediacenter"; `handoff CR-705` "environment: mediacenter" and "its Driver runs on mediacenter"; `log CR-705` `environment=mediacenter`. Not proved: the record through to hand-back (not reached), and the real Board's card showing the name (the real Board does not run this head; no picture, as the spec says).

C8 UNVERIFIED in part. `check-changed` on mediacenter is covered by C10's full run, which passes. CI at the head, `gh pr checks 768`: `just check` (ubuntu, windows 1/2, windows 2/2), `just eval-dry-run` (ubuntu, windows) and `just scenario (ubuntu-latest)` all `pending`. The Driver reads them. No gate pass at the head; none run by me.

C9 UNVERIFIED. The long gate on the Windows machine is the steering session's; not run here.

C10 PASS. The full `just check` in this worktree, `LANG=fr_FR.UTF-8` unchanged, 2026-12-30 21:53:46 to 22:11:20 +01:00, exit 0: `5466 passed, 75 skipped in 1051.19s`; format, lint, mypy and biome clean; `release-notes ... ok`. Log: `work/gates/verifier-just-check.txt`. The card keeps the Verifier off the suite; it was run because C10 names the Verifier.

## Section 5 and the baseline

- Targeted run at the head (the CR's new tests and the files holding the five baseline failures): `150 passed in 119.67s`, nothing skipped.
- Base's own unchanged tests on the base: `5 failed, 11 passed`, the spec's five French-git and clock-tick failures (`work/gates/verifier-base-own-tests.txt`). All pass at the head.
- The revoked key: the head's `test_a_new_key_closes_nothing_but_old_links_stop_working` with the base's `board/key.py` fails, `assert 200 == 401`; with the change it passes (`work/gates/verifier-base-tests.txt`, `5 failed, 73 passed`).
- Decisions on git's output: a search of the CLI found none that reads a translated message (C locale, exit codes or ids; stderr is only shown).

## Clean-up

The scratch board was stopped with `board.stop` (header `X-Chantier-Board-Key: <key>`, HTTP 200) and no longer answers; both background tasks ended with exit 0. The detached base worktree and my scratch folders are removed. Outside the written folders: Playwright's browsers in the user's cache (allowed) and uv's caches.
