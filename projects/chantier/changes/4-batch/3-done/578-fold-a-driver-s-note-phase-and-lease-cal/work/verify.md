# CR-578 verification, description pass after the body update

Head: c76ed4c6e9f1d318b973d7b6367a7ddaa3c0e3b2

Third pass at the same head, a description pass after the "Long run" box was deleted. Claim 15 is judged again; every other claim is carried from c76ed4c: the head and base (71600ca) have not moved (`git rev-parse HEAD`: c76ed4c; `git ls-remote origin`: c76ed4c and 71600ca; `git status --short`: empty). `<wt>` is the worktree; `<tests>` is `skills/chantier/scripts/cli/tests`.

## The move

M1. (c76ed4c) Only the two recorded conflict hunks changed the CR's patch. PASS. `git range-diff 1e2d475..b6c5fce 71600ca..c76ed4c`: commit 1 `97fcbb6b ! 6d36170a` differs only in `references/foreman.md` and `references/stack-driver.md` "Start ... worker/Drivers" lines; commit 2 `b6c5fce0 = c76ed4c6`.
M2. (c76ed4c) Both sides are kept in those lines. PASS. `git diff --word-diff 71600ca c76ed4c -- references/{foreman,stack-driver}.md`: "agent, model and effort" and "(no effort: `host effort-at-start`)" stand unchanged; only this CR's cuts differ. `git grep -nE '^(<<<<<<<|>>>>>>>)' c76ed4c`: no match.
M3. (c76ed4c) Head pushed and PR in step. PASS. `git ls-remote origin` gives c76ed4c; `gh pr view 575`: head c76ed4c, base CR-576's branch, draft, commits 6d36170 and c76ed4c only, 35 files. `git status --short`: empty.

## Claims

carried from c76ed4c: M1-M3 and 1-14 were judged by earlier passes at this same head and base, which have not moved. 1-9 and 12 keep their commands and output below.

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
12. (c76ed4c) The card byte table the spec asks for. PASS. For each of the 14 cards, `git show <rev>:skills/chantier/references/<f> | tr -d '\r' | wc -c` at 71600ca then c76ed4c equals the posted row (e.g. `concepts.md 30903 30898`, `foreman.md 5050 5040`, `stack-driver.md 5451 5400`, `cr-driver.md 5163 5143`); the body says "before at `71600ca`". `git diff --name-only 71600ca c76ed4c` lists those 14 cards and no other `.md` card. `cr-driver.md` is 5163 at 1e2d475 too (help-cut's head, which the spec names).
15. (c76ed4c) PR description, as posted. PASS. `gh pr view 575 --json body,headRefOid,baseRefName,isDraft`: head c76ed4c, base CR-576's branch, draft.
   - `diff` of the posted body and `work/pr-body.md` (CR removed): exit 0.
   - `grep -nE 'CR-[0-9]+|0b555d9|Long run|Verified|top of the stack|STALE|UNVERIFIED|<img|!\[|\b(Driver|Coder|Inspector|Verifier|Foreman)\b|[0-9a-f]{7}|^- \[|<details>|</details>'` on the posted body: no "Long run", no "top of the stack", no CR-579; the only `CR-` line is 101, under "Internal references" ("CR-578 ... Stacked above CR-576"); no STALE, no image, no role name; `<details>` line 62 closed at 105. The earlier failure is gone. No local scenario run is claimed, and none is owed: this change is not the top of its stack.
   - Boxes: line 93 "Local gates at `c76ed4c`: `just check` (3822 passed, 39 skipped), `just eval-dry-run` (35 of 35)": `conflict-resolver/conflicts.md` line 14 and claim 14. Line 94 "Evidence ... at `c76ed4c`": the same. Line 95 "Review: approved at `c76ed4c`": `log CR-578`: `move b6c5fce..c76ed4c (conflict) inspector approved at c76ed4c`. Line 97 "CI green at `c76ed4c`": `gh pr checks 575`: 5 pass (run 47253167085), exit 0. Line 96 "Verified at `c76ed4c`" is unticked, left for this verdict.
   - The rest of the body (rendering, consistency with the 35-file diff `git diff --name-only 71600ca c76ed4c | wc -l`, byte table of claim 12, Known gaps): carried from c76ed4c: judged by the previous pass; the head has not moved.

## Remarks

- The "Verified at `c76ed4c`" box may be ticked now that this pass says VERIFIED.
- carried from b6c5fce: `topics/cr-ship.md` still has a `ship <cr> <pr link>` line without `--lease` (disclosed in Known gaps).
- Not proved: the done-when measure (under 25 commands, about 40 model calls), which belongs to the closing cost eval (disclosed in Known gaps).
- The local long gate `scenario` has not run at c76ed4c (claim 14).
- No background task was started in this pass.

VERIFIED
