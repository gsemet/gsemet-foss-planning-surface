# CR-702 verification, full pass

Result: VERIFIED
Head: 7cad3829d367d074e9879841561500a95354e2a3
Failed: none
UNVERIFIED: C14, in part (heading "C14"): no separate real thread posted the address as a message and opened it from there

## Method

Head: the CR's worktree. Base: `e7160890ed4b6ed36c81595befc79424f4b8c70f` (origin/main, detached).
The real CLI of each side ran on throwaway copies of `docs/demo` outside any repository, with an
isolated home and free ports. Keys and local paths are redacted. Logs are in `gates/`, probes in
`verifier/`. "The line" is the instruction and the `progress link:` line under it.

`python -I verifier/evidence.py <head> <base> <data> <section>...` gave
`gates/verifier-full-{pair,running,running2,empty,silent,network}.txt`. The `FAIL` lines in
`-empty`, `-empty3`, `-empty4` and in section `running` of `-running` are my probe's mistakes
(`foreman transcript` called without `--batch`/`--epoch`, or a second chief transcript in one
world); the same cases pass in the runs cited below.

## C1
C1: VERIFIED at 7cad3829. Section `odd_project` (`-empty.txt`), project `R&D app`: `[PASS] C1 project id with a space and & comes back whole: once, instruction above, read key, p=R&D app`. Section `pair`: the two lines in order, the read key and not the private one, `progress link: http://127.0.0.1:54722/?k=<read key>&p=mobile-app#t3progress`; the instruction equals section 1's text.

## C2
C2: VERIFIED at 7cad3829. Section `network`, `board --host 0.0.0.0` (`-network.txt`): `[PASS] C2 network board started: once, address and port of the read-only line, not loopback's`, the same for `board` already running, `open` and `seat take`; `FAILED CHECKS: 0`. Local Board: section `pair`, `read-only: http://127.0.0.1:54722/...` and the line on the same address and port.

## C3
C3: VERIFIED at 7cad3829. Each `[PASS] C3 ...: once, instruction above, read key, p=mobile-app, port of the running board, ends #t3progress`: `open` with CRs (`pair`, `running2`), with none (`running` log, section `empty`); `seat take` running (`running2`) and paused (`empty`); `foreman transcript` running (`running2`, and direct steering in section `direct`) and paused (`empty`); `board` started, already running, `--seat`, `--restart`, `--new-key` running, another port (`empty`), `--new-key` with no Board (`-silent.txt`, `startboard`); `web` starting the Board and already running (`startboard`, `empty`); `watch` that starts the Board (`startboard`: `[PASS] this watch started the board`).

## C4
C4: VERIFIED at 7cad3829. `[PASS] C4 ...: no line` for `status`, `next`, `seat get`, `seat leave`, `foreman set`, `seat take` with no batch, `watch` joining a running Board (`[PASS] watch joining did not start a board`) (section `empty`), `take CR-101` (`[PASS] take ran: 0`) and `web` with a profile (`-running2.txt`).

## C5
C5: VERIFIED at 7cad3829. Section `silent` (`-silent.txt`, `FAILED CHECKS: 0`): no Board, dead Board, no read key (and none is made), no project chosen, `CHANTIER_VIA_SERVER`: for each command `no line` and `head equals base` with the same exit code (for example `[PASS] C5 dead board: open head equals base (exit 2)`). Through a running server: `-running2.txt`, sections `running` and `server_child`, `no line`.

## C6
C6: VERIFIED at 7cad3829. `-running.txt`, section `empty`: `GET http://127.0.0.1:65260/?k=<read key>&p=mobile-app` gave `303`, `Location: ./?p=mobile-app`, `Set-Cookie: chantier_board_<hex>_read=<read key>; ...; HttpOnly; SameSite=Lax`; `POST /api/v1/call/board.stop` with that cookie gave `403 refused: the read-only key acts on nothing`. Encoded project: `Location: ./?p=R%26D+app`.

## C7
C7: VERIFIED at 7cad3829. `verifier/browser.py` (Playwright Chromium), `-browser.txt`, `FAILED CHECKS: 0`: opened whole the line `open` printed, `.../?k=<read key>&p=mobile-app#t3progress`; first answer `303`; final `http://127.0.0.1:50830/?p=mobile-app&v=home#t3progress` (no `k`); the socket's welcome `access ['read']`; the only cookie is the read-only one; `board.stop` and `seats.register` from the page `403`; no page error.

## C8
C8: VERIFIED at 7cad3829. `-running.txt`, section `empty`: `[PASS] C8 the line holds the new key`; `GET old address -> 401; GET new address -> 303`; `[PASS] C8 the old read key is refused on the API: 401`; `[PASS] C3/C8 board on another port holds the new port`.

## C9
C9: VERIFIED at 7cad3829. `-running2.txt`, `open` with 11 CRs: `[PASS] C9 the output passes the ten-line cut: 10 lines printed`, `[PASS] C9 both lines whole, watch: not running last`.

## C10
C10: VERIFIED at 7cad3829 (base e716089). `-pair.txt`, `open`, `board` started and running, `seat take`; `FAILED CHECKS: 0`. `T3CODE_THREAD_ID` and `CHANTIER_HOST=t3code`: printed, and `head less the two lines equals base`. `CHANTIER_HOST=claude`, Claude Code variables, Copilot, no host: `head equals base`, no line. With no host, `open` and `seat take` exit 1 `error: cannot tell the host ...` on base and head alike, so no new error; `board` starts.

## C11
C11: VERIFIED at 7cad3829. `git grep -lE "t3progress|write the address below alone|progress link" HEAD`: only the two docs pages, `board/command.py`, `board/start_lines.py`, `cli.py`, `commands/seat.py` and tests; no card, topic or host row. `git diff --name-only origin/main...HEAD` holds neither `test_brief_bytes.py` nor anything under `references/`, `agents/` or a hosts file.

## C12
C12: VERIFIED at 7cad3829. Read in `git diff origin/main...HEAD`: `CONSTITUTION.md` names the commands that read the Board's record "read-only, to build and print the read-only link with the project's id, for the session to write in its thread", the `read-only:` line's exposure, revoked by `board --new-key`; `docs/chantier-web.md` and `docs/server-api.md` say what section 3 asks. Added lines with `k=` hold `<read key>` or a key a test generates: no real key.

## C13
C13: VERIFIED at 7cad3829. `gh pr view 764`: head `7cad3829...`, `just check` (ubuntu; windows 1/2 and 2/2), `just scenario (ubuntu-latest)`, `just eval-dry-run` (ubuntu, windows) all `SUCCESS`. Long gate: `gates/20261228-193325.log`, first line `gate CR-702 branch chantier/batch-38/cr-702-on-t3-code-a-session-declares-its-batch- head 7cad3829d367d074e9879841561500a95354e2a3`, last `result: pass at 7cad3829...`; `$CHANTIER handoff CR-702`: `[x] long gate passed`. The diff touches nothing under `scenario/`. `just check-changed` not run by me: the PR's full `just check` jobs stand for it.

## C14
C14: UNVERIFIED in part; the CLI's side is shown at 7cad3829. `verifier/c14.py`, `-c14.txt`, with this shell's real T3 Code variables (`T3CODE_THREAD_ID` among them, `CHANTIER_HOST` unset), on demo copies, never the batch's Board. Board running: `open` says `on t3code`, the line follows, `GET -> 303, Location: ./?p=mobile-app`. No Board: `open` and `seat take` print none; the printed `watch --after 0`, run as a host background command, printed `started the board` then the line, `GET -> 303`. Not shown: a real thread writing the address alone and bare in its own message, equal to the printed one, and opening it from there.

## Images
`verifier/evidence/c7-progress-link.png`, opened: mobile-app's Home with batch-03 running; no username, no home folder, no key (the page's paths were rewritten to `C:/demo`, `title` attributes removed). Before and after: `verifier/evidence/before-after.md`.

## Notes, outside the claims
- The page shows no visible read-only mark and keeps `+ New` enabled; the web client does not read `access`, at base and head alike. `docs/chantier-web.md` already said at origin/main that the page shows such a mark. The server does refuse the writes (C7).
- The read-only page shows this machine's paths on the Home page's Project card, at base too.
- My C14 watcher: `TaskStop` on its background task left its child processes running; I ended it by moving the demo seat (`watch: ... ended`). Its processes and Board are gone; every other Board I started is stopped; no process was killed by me beyond that `TaskStop`.
- Removed: my base worktree and demo data.
