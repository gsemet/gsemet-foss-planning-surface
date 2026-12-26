# CR-691 verification: VERIFIED (C4 UNVERIFIED on the real flow)

Head: 23f9cc21da76c5cc7cd030ad853ad09a92fc9771
Base: a7b5f424920844b3b0ce421821138ec731967557 (origin/main)

Failed: none.
UNVERIFIED: C4, the `handback` step on the real flow (scratch path too long for Windows).
For the Driver: the local long gate at this head ended FAIL (`surface-board`, see C11).

## How

Judged at 23f9cc21 unless said. `<wt>` is the CR's worktree, `<v>` the scratch folder `work/scratch/v` (removed).
Scripts and raw logs are in `verifier/` (`h.py` is the harness: the built CLI as a process, cwd the scratch
repository, no `--project`, head from `<wt>`, "base" from the main checkout at a7b5f42).

## Claims

C1: PASS (`c1.log`, `c1b.log`, `s1.log`). Claude Code, a fake transcript, maximum 400000.
At 1000 and 400000 tokens head and base print the same line. At 400001, base ends `; maximum reached`; head goes on:
- change `CR-101`, pruning `CR-102`, release `CR-102` (`note`, and `phase` for the release): `: hand back now: `note CR-101 "<state>" --lease 1` if your state is not noted yet, then `handback CR-101 blocked "context: <where you stopped, what is next>" --lease 1``
- stack (`next stack --lease 1`, `stack`): `: the stack driver sends `[stack→foreman] hand-back blocked context: <where it stopped, what is next>` (`host driver-messages-steering-direct`) and ends`
- QA order (`lease O-3 renew --lease 1`): `: remove your worktree, stop your background tasks, then reply `[qa→foreman] qa blocked context .agents/changes/1-inbox/qa-261226-1244: <where you stopped, what is next>``

C2: PASS (`c2.log`). `t3code` and `copilot`, a 900000-token transcript present: `round`, `note`, `phase inspector --note judged` print `context: not measured` alone (base `phase`: the same).

C3: PASS (`c1.log`, `c1b.log`). For the change, pruning and release CRs, the two commands cut from the printed line, `<…>` filled:
`note CR-101 "stopped after the gate" --lease 1` -> exit 0; `handback CR-101 blocked "context: stopped after the gate" --lease 1` -> exit 0,
`[driver CR-101→foreman] hand-back blocked context: stopped after the gate`; record: `status blocked | reason context: stopped after the gate`.
`CR-102` the same (release: `context: stopped after the notes`).

C4: UNVERIFIED on the real flow. In the scratch repository (`c4.py`), `ship CR-101 <link> --lease 1` and `gate CR-101 tests --lease 1` exit 4:
`git rev-list --count 28274131bb93f76f574210b227a542e1b92fb997..54812cfb7d9b0fb16c66c69e28a60a09ebbe0f12: fatal: failed to stat '28274131bb93f76f574210b227a542e1b92fb997..54812cfb7d9b0fb16c66c69e28a60a09ebbe0f12': Filename too long`
The `handback` step needs a shipped PR, so it was not reached. No shorter folder, no git setting, no hand-made record (`help verifier-scratch`).
Supporting only, no scratch project (`c4fn.py`, `c4fn.log`): the shipped `driver_step`, whose words `next` prints, on records in memory:
- head, gate named: `stop your background tasks (`host stop-own-background-task`), then `handback CR-1 ready <pr> --lease 2`, then send its line to the Foreman`
- head, none named: the same with `--no-gate "<the project's rule>"` before `--lease 2`
- base: both start at `` `handback CR-1 ready `` (no background tasks).
The local `parallel` unit of the long gate at this head (325/325) also holds "a Driver that runs only what the last `next:` line names ... verdict, handback".

C5: PASS (`s1.log`, `rl.log`). Each row ends with one `next:` line, the last line, exit codes equal to base, and head minus `next:` equals base (spend line aside):
- `stack CR-101 CR-102 CR-103 --lease 1`: `next: first pass on any `send to the steering session:` line above (...); then bring each moved CR with no live Driver onto the one below it (rebase, `push <cr> --unit stack --lease 1`, `ship <cr> <pr link>`, bottom up; ...), then make or rebuild the forge's stack; `help stack-restack``
- `stack --out-of-draft`: `next: `forge-stack show`, then the hand-back; `help stack-gate``
- `stack --draft`: `next: restack, `push <cr> --unit stack --lease 1` and `ship <cr> <pr link>` (...), then `stack --out-of-draft <cr>… --lease 1` again, naming only CRs ...`
- `release start`: `next: the procedure's first step; `phase CR-102 release "<step>" --lease 1` before a step no command records, `release go CR-102 --note "<the action>" --lease 1` before each irreversible one`
- `release go`, working: after `spend not refreshed: ...`, `next: do that action and only it; ...; once published, `release published CR-102 --note "<version and link>" --lease 1``
- `release go`, ready release PR and fix under the grant: after the spend line, `next: merge that PR at its judged head; `help merge-under-grant``
- `release published`: `next: the rest of `help release-end``
- `release go` answering `no` (not approved exit 2, budget spent exit 5, fix not granted exit 2): no `next:`; base the same exit. Refused forms (exit 1, 2, 3): no `next:`.
- The four `help` topics named exit 0. `forge-stack show` exists (exit 4 here: `glab: not found on PATH`).

Round 4 (`s2.log`, `s3.log`): every `stack --out-of-draft` refusal reproduced, each a case the `stack --draft` line names: not handed back ready; another draft under; head not based (the line's restack); held; parked; waiting on a parked CR; carries a dropped CR's changes; a running release does not wait for it; a release PR held for its grant.
The `parked` and `no PR` cases are read from `s3.log` (`s2.log` had a wrong `park --wait` and an invalid record of mine).

C6: PASS (`s1.log`). Past the maximum, `stack` and `next stack --lease 1`: same lines: True; `next:` lines: []; head and base differ only after `maximum reached`: True.

C7: PASS (shipped files at this head).
`git grep -i "does not compact\|NO_COMPACT" HEAD` -> exit 1 (none, whole tree).
`git grep` on `references/` for `maximum reached|context: |past the maximum`: the Driver cards say `do what it says`; no note-then-hand-back step at the maximum. Left: `cr-path.md` (the closing form, which the specification keeps) and `handback-other.md` (a hand-back the host asks for, not the maximum).
`push` sentences of `cr-driver`, `pruning-driver`, `qa-driver`, `release-driver`, `stack-driver`: identical at base and head (`chantier push` where it was).
End of each: `your background tasks stopped first` (cr, pruning) or `stop-own-background-task` (release, stack, qa).

C8: PASS (`c8.py`, `c8.log`). Real parser: `[]` (68 lines, 68 parser commands); the head's table against origin/main's parser: `[]`. Altered copies:
- option the parser lacks: `['`gate`: option --dry-run is gone']`
- renamed argument: `['`note`: argument ident is renamed or reordered: now cr']`
- newly required: `['`msg`: option --cr is newly required']`
- unaltered control: `[]`; parser altered in memory (option removed, argument renamed, option required): each named.

C9: PASS (`c9b.py`, `c9c.py`, `c9.log`; brief bytes, run paths counted as one, base -> head):
cr-driver 7639 -> 7397 (-242); pruning-driver 11243 -> 11281 (+38); release-driver 8167 -> 8047 (-120); stack-driver 8358 -> 8225 (-133); qa-driver 3459 -> 3369 (-90).
The five deltas equal the PR body's table (its absolute figures come from another scratch state).
`git diff --stat origin/main...HEAD` touches neither `test_brief_bytes.py` nor `test_help_topics.py`: the three limits are not raised.

C10: PASS. `test_cr_path.py` not in the diff (`PATH_CEILING = 11_000`); `help cr-path --host claude` 10988 bytes with LF; the page is 69 lines at base and head.
CI at 23f9cc21 (run 51946317153): `just check (ubuntu-latest)` pass, `(windows-latest, 1/2)` pass, `(2/2)` pass.

C11: PASS for the checks the CR updated. CI at 23f9cc21: `just scenario (ubuntu-latest)` pass.
Local long gate (the Driver's run, not mine), log `gates/20261226-131629.log`, first line
`gate CR-691 branch chantier/batch-37/cr-691-lighter-cards-the-cli-prints-the-step-an head 23f9cc21da76c5cc7cd030ad853ad09a92fc9771`,
last line `result: FAIL just scenario (exit 1) at 23f9cc2`. The units holding the CR's checks passed (`parallel` 325/325, `qa-driver` 98/98, `stack` 338/338).
The one failed unit is `surface-board` 406/413; its first failed check: `watch: the board did not start within 20 s`. The CR changes none of that unit's checks; the cause is not established, and it was not run on main.
`handoff CR-691` still shows `[ ] long gate passed`.

## Also at this head (forge)

CI: `just eval-dry-run` ubuntu and windows pass. PR 749 head is 23f9cc21.

## Notes (no claim failed)

- The shape test reads `action.required` only. Two existing optional options moved into a new required exclusive group (`note`: `--draft`, `--lease`) refuse the old `note CR-1 text`, yet the test reports `[]` (`c8g.py`, `c8.log`). The parser already uses such groups.
- The `stack --draft` line does not name in words the refusal `was handed back with no PR` (a `findings` CR with a PR recorded); it is covered only if "handed back ready" is read as "with a PR".
- `stack`'s lines give `ship <cr> <pr link>` with no lease number (disclosed in the PR body).
- Not part of a full pass: the PR body's "Known gaps" still quotes `read no `do not merge:``, words the line at this head no longer prints.
