Head: 16d701d43b7f318dbc7d5872ceaab3937953d747

# CR-590 verification: finish a CR that opens no PR, and archive it with its justification

Judged SHA for every claim: `16d701d` (the worktree's HEAD, equal to PR #607's `headRefOid`,
`gh pr view 607`). The worktree is clean.

## How it was driven

- The real CLI of the worktree, run as a subprocess (`python -m chantier`) by the scenario's `World`
  harness, against a fake `gh` forge, in throwaway repositories under `work/scratch/v/` (`b/`, `p/`,
  `d/`). No user batch was touched, and the user's board was not restarted.
- Driver script: `work/verifier/drive.py`. Its phases:
  - `phase1`: hand-backs and acceptance of five CRs in one direct batch.
  - `phase2`: close, the archive, the record, `validate`, and a dependency.
  - `parts`: `triage --done`, the stack, and the release with its fix.
  - `dropbk`: `triage --done` of a CR dropped to the backlog, with a PR and a branch.
- Raw output: `work/verifier/phase1.log`, `phase2.log`, `parts.log` and `dropbk.log`. The board key
  is redacted as `<key>`.
- The suite was not rerun, as the brief asked. `gh pr checks 607` at `16d701d` passes every job:
  - `just check` on ubuntu, on windows 1/2 and 2/2, and on macos 1/2 and 2/2;
  - `just eval-dry-run` on ubuntu and windows;
  - `just scenario (ubuntu-latest)`.

  The scenario job is run 48281349846. It covers the in-surface case `no_pr_surface`, which I did
  not drive locally.

## Claims

| # | Claim (spec section) | Proof (command, log) | Result |
| - | --- | --- | --- |
| 1 | A: `handback ready <note> --no-pr` needs no ship, no gate and no `--no-gate`. With `VERIFIED` it says "findings ready" with no warning. | phase1.log, CR-101: `[driver CR-101→foreman] hand-back findings ready: work/findings.md`, exit 0 | PASS |
| 2 | A: an empty note is refused, and an untracked file in the worktree is refused with the record unchanged. | phase1.log. Empty note: exit 1, `error: handback <cr> ready <where the findings are> --no-pr`. Untracked file: exit 2, `refused: CR-101's worktree has uncommitted changes or untracked files: commit them (a hand-back with no PR only lists them), or move the findings to the CR's folder`, record unchanged `True`. | PASS |
| 3 | A: `NOT VERIFIED`, no verdict, commits of its own and a recorded PR each produce a warning, never a refusal. Each is recorded. | phase1.log, CR-102 (NOT VERIFIED plus 1 own commit), CR-103 (no verdict), CR-104 (PR #40 `chantier does not read its state and never closes it` plus 1 own commit). All exit 0. | PASS |
| 4 | A: in a stack, the warning names the CR above that holds the commits and still lists the commit. | parts.log l.373-378: `warning: 1 commit of its own … 26152c2 CR-103: a probe …` and `warning: CR-104 holds these commits: its PR would deliver them …` | PASS |
| 5 | A: in a stack, the CR with no PR is out of the chain, and no PR above it waits for it. | parts.log l.397 `take stack now: CR-102, CR-104`. l.409-412: `take stack` lists `CR-102 → CR-104` only. | PASS |
| 6 | A: everywhere a no-PR CR is worded, it reads "findings ready" (plus `NOT VERIFIED` or `no verdict`), never "ready to merge". | phase1.log, and parts.log l.392 and l.395. Places checked: `status` rows, `handed back:` lines, `judge` ask, `next --epoch`, `next <cr>`, log, STATUS.md. The long gate reads `exempt: no PR: nothing is delivered`. | PASS |
| 7 | A, release: a release CR with `--no-pr` gets the extra line "a release that published ends with … without --no-pr". | parts.log l.534-538 | PASS |
| 8 | A, release fix: the warning names the release it fixes. `release go` on the fix answers no, names `order accept` and changes nothing. | parts.log l.479-480 and l.483-485: exit 2, `error: no: CR-103 was handed back with no PR: there is nothing to merge; the user's word that accepts it is order accept CR-103 …`, `FIX RECORD UNCHANGED … True` | PASS |
| 9 | B: `order accept` without `--note` is refused. On a working CR, on a CR with a PR, or a second time, it is refused or answered "already done". `order merged` on a no-PR CR points to `order accept`. | phase1.log: exit 1 (usage), exit 2 `CR-101 is working: only a CR handed back ready with no PR …`, exit 2 pointing to `order merged CR-105`, `already done`, and `order merged` exit 2 pointing to `order accept` | PASS |
| 10 | B: `order accept` ends the CR done, moves it to `4-batch/3-done/`, and repeats the verdict and each warning. | phase1.log, and parts.log l.490-496: `done CR-103: accepted with no PR (…), moved to 3-done`, then the verdict and the warnings, `fix status: done` | PASS |
| 11 | B: the last accept cleans and pauses the batch. The worktree and branch of a done CR with no own commit are removed. Those with commits of their own, or whose head moved after the hand-back, are kept and named on `cleanup:` and `kept:` lines. | phase1.log: CR-101 removed. CR-102 and CR-104 kept (own commit). CR-103 kept (branch moved after the hand-back). The `git worktree list` and `git branch` checks match. | PASS |
| 12 | C: `delivery.md` after `order accept` has these lines: Result `done without a PR`, Ended, `PR: none` or the link "(recorded, not delivered by this CR)", `Archive in the PR: no (no PR)`, the verdict, the kept branch and commits, and the user's words. | phase1.log, the delivery.md dumps of CR-101 to CR-104 | PASS |
| 13 | B: `close` moves the done CRs to `5-archives/<stamp>-<n>-<slug>/`. It names the kept ones on their own `kept, done with commits of their own:` line, never among the leftovers to remove. | phase2.log l.3-35: the leftovers list holds only CR-105 (dropped). CR-102, CR-103 and CR-104 are on the kept line. | PASS |
| 14 | B: the batch record has `result: "done"` with the user's words. The Completion table shows `done` and PR `-`, with the words under the table. `last closed:` counts done CRs apart. | phase2.log l.36-58 (`"result": "done"`, `"words": …`, `| done | - |`, `- CR-101 done with no PR, "keep the findings of CR-101" …`), l.95 `last closed: batch-01, … 0 merged, 1 dropped, 4 done` | PASS |
| 15 | E: `validate` raises no finding on the archives these flows write. | phase2.log l.72-73, parts.log l.149-150, dropbk.log: each prints `no error, no gap` | PASS |
| 16 | E: a dependency on a done CR is met when read with no `STATUS.json`. A name that exists nowhere is still refused. | phase2.log l.76-91: `STATUS.json in the archive: False`, `open` exits 0 with `depends.json {"after":["findings-plain"]}`. The bad slug exits 2: `depends.json names 'no-such-thing', which is in neither the batch nor the archives as merged` | PASS |
| 17 | E: a done CR's PR is no longer an interest. `status` counts done apart from merged and cancelled. | phase1.log: `interests` gives 0 with PR #40 recorded on done CR-104. `status` gives `5 CRs: 4 done, 1 cancelled`. | PASS |
| 18 | C: `triage --done` with an empty note is refused. Combining it with `--priority` is refused. On a CR of a running batch it is refused and points to `order accept` or `order drop`. In each case nothing moves. | parts.log l.5-13 (exit 1, exit 2 argparse, `inbox still there: True`), l.79-80 (exit 2, `… is a CR of a batch: order accept there …, or order drop first`) | PASS |
| 19 | C: `triage --done --note @file` moves an inbox item whole to `5-archives/<stamp>-<slug>/` with a `delivery.md` that holds the justification, and prints no warning. | parts.log l.14-27 | PASS |
| 20 | C: `triage --done` on a former batch CR dropped to the backlog, with a recorded PR and an unmerged branch, archives it, names both, writes both in `delivery.md`, and leaves the branch and worktree in place. | dropbk.log: both `warning:` lines, `PR: … (recorded, not delivered by this CR)`, both `- Warning:` lines, `branch left: True worktree left: True` | PASS |
| 21 | C: a folder restored from `6-trash` is checked against the local `chantier/batch-NN/cr-n-*` branches. | parts.log l.125-135: `triage --done` on the trash folder exits 1 (`takes an item of 1-inbox, 2-backlog/P1..P4 or 3-ready`). After `triage --restore`, `--done` warns about the branch. | PASS (see note 2) |
| 22 | E: the web board shows done as its own state, in English and French. | Sandbox board, views: graph, cards, kanban. Graph: `done`/`terminé` chips under Finished/Terminés. Cards: `3-done`, `no PR`. Evidence: `work/verifier/evidence/board-{graph,cards,kanban}-{en,fr}.png` (no path or username visible). | FAIL (claim 23) |
| 23 | E: no place shows a done CR as merged ("never shown as merged"). | Kanban, both languages: the `3-done` column subtitle reads "merged, last merged first" / "fusionnés, le dernier en premier" over 4 done CRs and 0 merged. Source: `batch.kanban_done_sub` in `skills/chantier/scripts/cli/src/chantier/clients/web/js/i18n/en-batch.js:17` and `fr-batch.js:17`, not changed by the CR. Evidence: `board-kanban-en.png`, `board-kanban-fr.png`. | FAIL |
| 24 | G: the five SVGs parse as XML, each `<desc>` mentions done, and they draw the no-PR path. | Python `xml.etree` parse of `docs/cr-folder-lifecycle.svg`, `cr-lifecycle.svg`, `cr-lifecycle-simple.svg`, `cr-lifecycle-line.svg` and `batch-lifecycle.svg`: all parse. Each was rendered with headless Chrome into `work/verifier/evidence/svg-<name>.png`. | PASS |
| 25 | G: text stays inside its box and nothing overlaps. | Visual read of the five renders at full scale: no clipped or overlapping text seen. PIL is missing, so there was no zoom or crop. Small text was judged at native scale only. | PASS (limited) |
| 26 | Web board home view, done state. | Headless Chrome shows "Loading..." on the home view at every budget. | NOT CAPTURED |
| 27 | Pane screenshot from a real Claude Code session at the head (AGENTS.md rule). | Not possible from a subagent. | UNVERIFIED |
| 28 | `just mod` passes (the pane changes). | Not rerun. The Driver's note says `just mod: pass (132 of 132)` before the first push at 16d701d. | UNVERIFIED (not re-proved) |

## Notes for the Driver

1. Failed claim 23 is the only failure. The kanban subtitle of the `3-done` column says
   "merged, last merged first" (FR: "fusionnés, le dernier en premier"). Since this CR, that column
   holds done CRs too, so the subtitle is now false. A word such as "ended" / "terminés" would fix it,
   with `DESIGN.md` kept true.
2. This is an observation, not a failure, because the spec sentence frames a folder restored from
   trash as checked by branch only. Take a CR dropped to `6-trash`, then restored with
   `triage --restore`, while its batch is still open (paused). `triage --done` names its branch but
   not its PR: the PR stays in the open batch's record and `delivery.md` says `PR: none`. The cause is
   `_claimed` in `commands/triage_done.py`, which matches the record by path, and the recorded path is
   the trash path. The restore line itself had printed that PR.
3. This sandbox board did not stop. The board was started under `work/scratch/v/b/proj` with
   `--port 0 --stop-idle --host 127.0.0.1`, at address `127.0.0.1:56687`, PID 24864.
   - I sent `POST /api/v1/call/server.stop` with the key header. It answered
     `{"ok":true,"status":200,"data":{"stopping":true,"pid":24864}…}`.
   - The address has been silent since then.
   - PID 24864 is still alive more than 15 minutes later, and the `server` entry in that scratch's
     `.git/chantier/server.json` remains.
   - The serve log shows a `ConnectionResetError` (WinError 10054) in asyncio `_call_connection_lost`.
   - Nothing was killed by me, and `work/scratch/v` is left in place.
   - Later, the host stopped the background shell that ran the board when that shell reached its
     time limit. PID 24864 is gone now. The stale `server` entry (PID 24864, port 56687) is still in
     the scratch's `server.json`.
4. Corrections to the evidence plan. The case "triage --done with a recorded PR" needs the drop to
   go to the backlog (`order drop --note P2`), as the scenario does. A drop to `6-trash` gives
   case 2 above.

NOT VERIFIED
