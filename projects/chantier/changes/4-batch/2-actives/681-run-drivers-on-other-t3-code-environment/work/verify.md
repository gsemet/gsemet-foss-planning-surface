# Verify CR-681

Result: VERIFIED (every criterion proven but C14, which was not attempted)
Head: accfcaadd01bc73e9f8ea52e801c91d6d0cc1c85
C14: UNVERIFIED, the real run between two machines
open: no failed claim

## How it was proven

- PR 732 head is `accfcaadd01bc73e9f8ea52e801c91d6d0cc1c85` (`gh pr view 732 --json headRefOid`), base the CR-679 branch at `68cc7ebc`; worktree clean.
- Live flow at accfcaa: a throwaway surface and project (`<S>`, its own bare remote), a throwaway Board on localhost, a main machine and two clones named `my-copy` logged in as Mac and PC, each with its own `CHANTIER_CONFIG_HOME`, and a stand-in `gh`. The Board was stopped by `board.stop` (200; its `board` entry gone from `board.json`, address unanswering, process gone, background task exit 0) and the throwaway project removed. The user's Board, batch and profiles were not used.
- Tests and scenario units run here because the CR adds them:
  - `pytest -q -n auto --dist worksteal` on `test_remote_{driver,brief,steps,delivery}.py`: `55 passed in 48.45s`.
  - `run_scenario.py --unit remote-driver --unit surface-board --verbose`: exit 0, `surface-board` 413/413 (725.3 s, budget 780), `remote-driver` 7/7 (56.7 s, budget 90); transcript `<WT>/scenario/results/scenario-20261225-062025-24108.md`.
- Below, "live" is the throwaway flow. Every claim is judged at accfcaa.

## Claims

C1: PASS (accfcaa), live.
- `login <read-only link> --environment Mac --project demo`: exit 1, `error: login --environment: the read-only link: a machine a Driver works on needs the private link`; no profile or registry stored.
- The same outside a clone: exit 1, `no clone of the project here: run it in this machine's clone (...)`; nothing stored.
- Mac and PC logins: exit 0, `registered as Mac: take <cr> --environment Mac`. The registry holds name, clone, worktrees, launch, system and version, and no key.
- A profile with the new keys removed still loads; `status` from the differently named clone reaches `demo`; a clone whose AGENTS.md names an absent surface works and is left unchanged.

C2: PASS (accfcaa), live and tests.
- `take CR-101 --environment Linux`: exit 2, `... (logged in: Mac, PC) ...`, the specification's text.
- `take stack` and `order qa` with `--environment`: exit 2, `only a CR Driver goes elsewhere ...`; the record unchanged.
- `--environment mac` records `Mac` with its places.
- Not logged in, release, pruning, study, stack and QA order: `test_take_refuses_and_records_nothing` (exit 2, record unchanged).

C3: PASS (accfcaa), live.
- `brief` from the Mac for cr-driver, coder, inspector, verifier, investigator, debugger and conflict-resolver: every path is the Mac's, none the main machine's, and the named files and folders exist.
- `rules` there lists the Mac clone's AGENTS.md and `<files folder>/surface/AGENTS.md`.

C4: PASS (accfcaa), live and test.
- The files folder holds `01-intent.md`, `02-answers.md`, `03-change-spec.md`, `STATUS.md`, `intake/request.md`, `surface/AGENTS.md`, `work/`; `round` brought the evidence.
- After a spec edit: `specification changed since your last copy (be79253 -> af892ca): read it again`, said once. An evidence file edited on the Mac and `work/mine.md` are kept.
- Files linked by the surface's instructions: `test_the_surface_s_rules_go_with_the_files_they_link`.

C5: PASS (accfcaa), live; off chain by test.
- Dirty worktree: `gate` exit 2, `uncommitted changes or untracked files: a gate binds to a commit, commit first`; `push` exit 2; `verdict` exit 2, `the worktree has uncommitted work: a verdict binds to a head, commit first`.
- Wrong branch: `push` and `verdict` exit 2, `check out ...`.
- Head not pushed: `verdict`, `ship`, `handback ready` exit 2, `head c8aec68 is not on origin: push it (chantier push CR-101 --lease 1), then run this again`.
- No gate pass: `handback CR-104 ready <pr> --lease 1` after a verdict and `ship` at `83da7cb` with no gate: exit 2, `refused: no long gate passed at 83da7cbb5e4192905fe70d95f7dd6b88574a794c (gate CR-104 <name>..., or --no-gate "<the project's rule>")`; status stays `working`. No `test_remote_*` case covers this row.
- `verify.md` naming another head: exit 2, `its Head: line names 1111111`; lacking C2: exit 2, `none for C2: start a line with the id...`.
- Merge commit: `ship` exit 2, `98c7d6c holds a merge commit ... rebase onto ...`.
- Head off the chain: `test_the_chain_and_the_step_wait_for_the_push` and the `ship` cases of `test_remote_delivery.py`.
- The same flow with everything in order: `gate`, `push`, `verdict VERIFIED`, `ship`, `handback CR-101 ready` all exit 0 from the Mac; the main machine shows `CR-101 ready to merge on Mac ... long gate passed bf589af`.

C6: PASS (accfcaa), one case per row of "Reads that skip in silence today".
- `handback --no-pr` with uncommitted work refused, `phase rebase` head and base, `round` fingerprint: `test_the_reads_come_from_what_the_machine_says`.
- Cleanup: `cleanup: CR-101 ran on Mac: its worktree there is not checked and not removed` (live; `test_what_stays_on_the_machine`).
- No observation yet: `not seen yet on Mac` in `take`'s output (live).
- `cancel`: `CR-103 ran on Mac: nothing there was removed or stopped`; `close`: `on other machines, nothing there was removed or stopped: CR-101 on Mac, CR-102 on PC, CR-103 on Mac` (live).

C7: PASS (accfcaa), live and test.
- Broken origin URL: `verdict` exit 4 with git's text and `nothing recorded`; no event, refs unchanged, `verify.md` not saved on the main machine.
- Repaired: only `refs/remotes/origin/chantier/batch-01/cr-101-item-a` moved in the main clone.

C8: PASS (accfcaa), live; link by test.
- PC on a CR the Mac holds: `phase`, `gate`, `push`, `brief` exit 3, `CR-101 is with a Driver on Mac; this machine is PC: stop`; an old lease: exit 3, `claim lost: CR-101 was taken again (lease 1) ... nothing recorded`.
- Crafted `cli.run` requests naming `work/other.md`, `work/../../evil.txt`, `evidence/../../evil.txt`, `../evil.txt`, `C:/evil.txt`, `/evil.txt`, `evidence\..\evil.txt`, `STATUS.md`: each exit 2, `is not a file a command carries (...): nothing recorded`; no event, CR folder unchanged, no `evil.txt` anywhere.
- 4 MB evidence file: `warning: left out, more than the Board takes in one request (4 MB): evidence/z-big.bin`; verdict recorded, small files saved.
- A link: `test_a_link_is_not_sent`.

C9: PASS (accfcaa), live.
- `gate --stop`, idle or while a gate runs: exit 2, `end the `gate` command you started, by its id; it then records nothing`. `gate --first`: exit 1, `orders the main machine's queue: run it there`.
- Second gate while one runs: exit 2, `a long gate of CR-102 runs on this machine: run this again when it ends`; `status` shows `step: gate slow`.
- Board stopped during `gate`: exit 4, `pass ... at 2db830f`, the log's path, `NOT RECORDED on the Board: when it answers, run the gate again`; no gate event. Rerun with the Board back: one event.
- Board stopped during `push`: exit 4, `pushed ... at e03f886 (was 2db830f)`, `error: push CR-102: pushed ... but nothing was recorded: ...`; no push event. Rerun: exit 0, one event.

C10: PASS (accfcaa), live.
- While running, only `4-batch/batch.json` in the planning folder holds another machine's path; `STATUS.md` says `on Mac` or `on PC`.
- Read-only key: `project.tree`, 74 file reads (`project.file` and `GET`), `board.get`, `project.state`, `journal.get`, `prs.get`, `costs.get`, `config.get`, `dashboard.get` show none; `history.get` is 403. The same after `close`.
- `formerly.json` of the dropped CR-102 and CR-103 has no `places` or `environment` key and only main-machine paths; the closed record `batch-01.json` has no `worktree`, `environment` or `places`.

C11: PASS (accfcaa).
- `start-driver-elsewhere` in the three host files: t3code `delegate_task` as in `start-driver` plus `target.environmentId`, marked untested; claude-code and copilot `This host starts no Driver on another machine.`
- `agents/` and `com.github.copilot/agents/`: 17 of 17 bodies identical.
- Byte figures: the ceilings in `test_brief_bytes.py` still hold (unchanged; CI's `just check` green).

C12: PASS (accfcaa), scenario unit `remote-driver`.
- The events equal a main-machine run but for the machine and the carry below.
- A pass carries after a rebase from the pushed head; a never-pushed pass carries on the main machine, not from the other one, and `ship` says why.

C13: PASS (accfcaa), live, scenario and CI.
- `take` on another machine: `moved from Mac: its worktree there holds work not pushed (head eb1329b, 1 file changed, seen 05:41 UTC); it stays there`.
- The first machine's head, status, branches, worktrees and file sizes and times are identical after the move and after its refused commands (exit 3, `... this machine is Mac: stop`).
- After a hand-back in a stack the main machine restacks and pushes (scenario; `order handover` also in `test_remote_driver.py`).
- The existing `surface-board` unit passes (413/413).

C14: UNVERIFIED. Not attempted: it needs the user's yes to run on the second real machine, and there is none. The T3 Code row stays `untested`, as the PR says.

C15: PASS (accfcaa).
- `gh pr checks 732`, all `pass`: `just check` ubuntu 16m49s, windows 1/2 18m26s and 2/2 30m15s; `just eval-dry-run` ubuntu 3m5s and windows 8m25s; `just scenario (ubuntu-latest)` 9m40s.
- Windows long gate: `handoff CR-681` shows `[x] long gate passed`; log's first line `gate CR-681 branch chantier/batch-37/cr-681-a-cr-s-driver-works-from-another-machine head accfcaadd01bc73e9f8ea52e801c91d6d0cc1c85` (`work/gates/20261225-053025.log`).

## Documents

- The "no setup" rule of this base lives in `CONSTITUTION.md` ("No setup, the files written and the network"; AGENTS.md points there), and the CR updates it with the registry and its lock, the files folder, `chantier/elsewhere/`, the profile's name, clone and worktrees, and the Board's fetch.
- `CONSTITUTION.md`, `CONTRIBUTING.md`, `configuring-a-project.md`, `gates.md`, `hosts.md`, the three `proofs/`, `server-api.md`, `scenario/README.md` are changed; no `protective-rules.md` row names a changed text.

## PR body

- Proven: the Summary's flow (C1 to C10); `a login with no machine name keeps today's refusal` (live: `gate` and `push` exit 1 with `or log in with --environment <name> ...`); the 90-minute hold (`served_steps.py`, `hold=HOLD_MAX`, 90); `gate --first` refused (C9); `order handover` after the lease ends (`test_remote_driver.py`); linked surface files carried (C4).
- Decision 1, live on main: `verdict`, `handback ready`, `gate`: `held on Mac: run it there`; `ship` the same once no lease is needed. While the Driver's lease is live, `ship` asks for `--lease`, and with it says `CR-104 is with a Driver on Mac; this machine is the main machine: stop` (still refused; wording below).
- Known gaps checked true: the help topic's "starts with"; the `message-session` roles leave the CR Driver out on all three hosts; the read-only key's whole-file read (`board/files.py`); an older build cannot load a profile with a machine name (Blast radius).
- "Tests fail on the previous code": `68cc7ebc` has no `--environment` and no registry, which the new tests use; they were not run there.
- No image in the PR and none captured.

Wording: Autonomous decisions: "are refused with `held on <env>: run it there`." -> "are refused; the text is `held on <env>: run it there`, except that `ship` while the Driver's lease is live names the lease or the Driver's machine."

## Notes (no criterion failed)

- The move's line comes from the last observation the Board kept, and it keeps one only when a command claims the lease. After a clean `push`, a later commit and an uncommitted file on the Mac followed only by `next` and a refused `push` still gave `its worktree there is clean and pushed (head e03f886, seen 05:40 UTC)`. The `seen` time dates it and nothing is deleted.
- `lease <cr> renew` sends no observation (the client reads `args.cr`; `lease` has `args.unit`). The specification's command table does not list `lease`, though its text says "each command for a CR it holds".
