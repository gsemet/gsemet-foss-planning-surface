# CR-578 verification, after the restack onto CR-576

Head: c76ed4c6e9f1d318b973d7b6367a7ddaa3c0e3b2

Move judged: b6c5fce..c76ed4c, restack with a resolved conflict; old base 1e2d475 (CR-577), new base 71600ca (CR-576). The previous judgment (VERIFIED at b6c5fce) is the starting point. Claims the move touches are judged again at c76ed4c. `<wt>` is the worktree; `<tests>` is `skills/chantier/scripts/cli/tests`.

## The move

M1. (c76ed4c) Only the two recorded conflict hunks changed the CR's patch. PASS. `git range-diff 1e2d475..b6c5fce 71600ca..c76ed4c`: commit 1 `97fcbb6b ! 6d36170a` differs only in `references/foreman.md` and `references/stack-driver.md` "Start ... worker/Drivers" lines; commit 2 `b6c5fce0 = c76ed4c6`.
M2. (c76ed4c) Both sides are kept in those lines. PASS. `git diff --word-diff 71600ca c76ed4c -- references/{foreman,stack-driver}.md`: "agent, model and effort" and "(no effort: `host effort-at-start`)" stand unchanged; only this CR's cuts differ. `git grep -nE '^(<<<<<<<|>>>>>>>)' c76ed4c`: no match.
M3. (c76ed4c) Head pushed and PR in step. PASS. `git ls-remote origin` gives c76ed4c; `gh pr view 575`: head c76ed4c, base CR-576's branch, draft, commits 6d36170 and c76ed4c only, 35 files. `git status --short`: empty.

## Claims

1-9. (c76ed4c) Folded phases, same facts as the standalone calls, `--note`, `--hold`, refusals that record nothing, `lease-late`, queued gate, refused push, no phase for others. PASS. Judged again (the base changed `core/records.py` and commands these run). `uv run --no-sync --project . python work/verifier/probe.py <CR folder>/work/scratch/vp2`, then `probe2.py` on the same state; exit 0 both. Output: `verifier/evidence/probe-c76ed4c.log`, `probe2-c76ed4c.log`.
   - `gate`, `push`, `ship` record `gate ok`, `pr`, `ci`; `phase --note` logs `note` then `phase` and prints `context:`; `--hold` gives 45, `--hold 30` 30, `ship --hold 60` 60.
   - Six "same facts" comparisons: each `equal=True`.
   - `--lease 99` on `phase`, `ship`, `gate`, `push`: exit 3 `claim lost`, files byte-identical. `--hold` without `--lease`: exit 2. `--hold 0|91`: `lease hold`'s text, exit 1, byte-identical.
   - Late lease: `lease-late`, `note`, `phase`. Queued gate: CR two reads `gate ok`, `gate queued`. Push git refuses: exit 4, `phase: pr`.
   - `push --unit stack`, `gate --stop`, `gate --first --epoch`, `ship` of a handed-back CR (probe2): `phases unchanged: True`. The `gate --first` and `handback` lines of probe.log (e) are the probe's own old mistakes; probe2 redoes them.
10. (c76ed4c) Spec tests and neighbours. PASS. `pytest -q` on `<tests>/test_{step_folds,brief_bytes,help_topics,leases,lease_commands,lease_hold,driver_prompt,context_limits,playbook_layers,host_rows}.py`: `196 passed in 122.99s`. `git diff --stat 71600ca c76ed4c -- <tests>/test_brief_bytes.py`: empty.
11. (c76ed4c) Cards and lines. PASS. `git diff --word-diff 71600ca c76ed4c` of concepts, foreman, stack-driver and the diff of `commands/driver.py`, `commands/facts.py` (files both CRs change): CR-576's effort text kept, this CR's lease line and `--lease <n>` gate form present. `brief verifier CR-102` on a scratch project: `[ ] long gate passed (gate CR-102 ok slow --lease <n>; ...)` (`verifier/evidence/brief-gate-line-c76ed4c.txt`). `git diff --stat 71600ca c76ed4c` on `commands/orders.py`, `references/hosts`, `topics/qa-results.md`: empty. Other card text: carried from b6c5fce: its patch is unchanged (M1).
13. (c76ed4c) No agent's start text grows against the new base. PASS. `pytest -s <tests>/test_brief_bytes.py` at head and on a `git archive 71600ca` extract (20 passed each): all 18 roles equal or smaller (cr-driver 8260 to 8257, stack-driver 7861 to 7832, foreman 6994 to 6984). `verifier/evidence/brief-base-71600ca.txt`, `brief-head-c76ed4c.txt`. `cr-driver.md` 5,163 to 5,143; the 14 cards net -9 bytes.
14. (c76ed4c) Gates. PASS for those that have run. CI run 47253167085 (`gh pr checks 575`): 5 pass; `just check` windows `3822 passed, 39 skipped`, ubuntu and macos `3790 passed, 71 skipped`. `just eval-dry-run` run here at c76ed4c: `dry run: 35 of 35 cases as expected`. The local long gate `scenario` has NOT run at c76ed4c (the stack driver runs it after this pass).
15. (c76ed4c) PR description, as posted. **FAIL.** `gh pr view 575 --json body` (`grep -nE 'b6c5fce|1e2d475|CR-57|^\| (concepts|foreman|stack-driver)'`):
   - Lines 93-98: all six Test plan boxes name `b6c5fce`, not in the head's history. A restack with a resolved conflict allows no `carried from`. `ship --conflict` prints the same six as `off:`. "`just check` (3814 passed ...)" is 3822 at the head; "`just scenario` passed locally" is not true of the head.
   - Lines 24-34: the byte table is "before at `1e2d475`", no longer the base. `git show <rev>:<file> | tr -d '\r' | wc -c` at 71600ca then c76ed4c: concepts.md 30,903 / 30,898 (body 30,762 / 30,757); foreman.md 5,050 / 5,040 (body 5,042 / 5,032); stack-driver.md 5,451 / 5,400 (body 5,407 / 5,356). The other 11 rows hold.
   - Line 102: "Stacked above CR-577."; it is now stacked above CR-576.
12. (c76ed4c) The card byte table the spec asks for: **FAIL**, the three rows and the "before" revision above.

## To clear

Update the posted body (table against 71600ca, SHAs and counts, "Stacked above CR-576"), after the long gate and the move's inspector pass for the boxes that cite them, then a description pass. No code claim failed.

## Remarks

- `log CR-578` holds no `move b6c5fce..c76ed4c (conflict) inspector approved` note at the time of this pass.
- carried from b6c5fce: `topics/cr-ship.md` still has a `ship <cr> <pr link>` line without `--lease` (disclosed in Known gaps).
- Not proved: the done-when measure (under 25 commands, about 40 model calls), which belongs to the closing cost eval.
- The scratch projects were removed; no background task was started.

NOT VERIFIED
