# CR-578 verification

Head: b6c5fce0c830697809e27b1a9e7794b32e13506d

All claims judged at b6c5fce. Base for comparisons: 1e2d475 (CR-577's head).

Method: the head's CLI, as subprocesses of the worktree's environment, on a throwaway scratch repository with a bare remote, every call run with that repository as its working folder (never the live planning folder). Scripts: `verifier/probe.py`, then `verifier/probe2.py` on the same scratch state. Full output: `verifier/evidence/probe.log`, `verifier/evidence/probe2.log`. The scratch repository was removed afterwards. No background task was left (the two queued-gate processes ended inside the probe).

In probe.log, two calls of section (e) were my own mistakes (`gate --first` given a name, `handback` given no lease), so its handed-back-ship lines are on a working CR. probe2.log redoes them; only probe2.log is cited for those.

## Claims

1. (b6c5fce) `gate`, `push`, `ship` record their phase on the CR's own lease. PASS. probe.log (a):
   - `gate CR-101 ok --lease 1` exit 0: `phase: gate`, `phase_detail: ok`, event `{"kind":"phase","phase":"gate","note":"ok"}`.
   - `push CR-101 --lease 1` exit 0: `phase: pr`, event `phase pr`.
   - `ship CR-101 <link> --lease 1` exit 0: `phase: ci`, event `phase ci`.
2. (b6c5fce) Same record fields and events as the standalone `phase`, `note`, `lease hold`. PASS. probe.log "same facts", from one saved state: `phase --note`, `phase --hold`, `ship --hold`, `gate`, `push`, `ship` each print `equal=True` (timestamps aside; for gate, push, ship the phase fields and `phase` events).
3. (b6c5fce) `phase --note` appends the note and the `note` event first, then the phase, and prints `ok` and the `context:` line. PASS. probe.log (b): `| ok`, `| context: not measured (no agent recorded); ...`, `notes: ["round 1 done"]`, events `note` then `phase`.
4. (b6c5fce) `phase --hold` and `ship --hold` hold as `lease hold` does. PASS. probe.log (c): `phase --hold`: expiry now + 45 min, event `lease minutes 45`; `--hold 30`: + 30 min; `ship --hold 60`: + 60 min, event `lease minutes 60`; standalone `lease hold --minutes 30` gives the same event shape.
5. (b6c5fce) Stale number: exit 3, nothing recorded. PASS. probe.log (d): `phase --note --hold`, `ship --hold`, `ship`, `gate`, `push` with `--lease 99` each exit 3 `claim lost ... nothing recorded`, `batch.json and events.jsonl byte-identical: True`. Ended lease: probe2.log `ship --hold --lease 1` exit 3, byte-identical.
6. (b6c5fce) `--hold` without `--lease` exits 2; 0 and 91 refused. PASS. probe.log (d): `phase --hold` and `ship --hold` exit 2 naming `--lease`; `--hold 0` and `--hold 91` on both give `lease CR-101 hold --minutes is a whole number from 1 to 90, not N`, exit 1, the same text and code as `lease hold --minutes 91`; all byte-identical. A unit with no lease: `CR-102: no lease to hold`, byte-identical.
7. (b6c5fce) A late lease logs `lease-late`. PASS. probe.log: events `lease-late`, `note`, `phase`.
8. (b6c5fce) Q5, a queued gate has its phase; Q8, a push git refuses keeps `pr`. PASS. probe.log: while CR-101's slow gate held the only slot, CR-102 read `gate ok` and `lease ... gate queued`. With the remote gone, `push` exit 4 and `phase: pr` recorded.
9. (b6c5fce) No phase for others, and none on a refusal. PASS.
   - `push CR-102 --unit stack --lease 1` exit 0: `phases unchanged: True` (probe.log e).
   - `gate --first --epoch 1`, `gate --stop`, and a `ship` of a handed-back CR: `phases unchanged: True`, the ship logs only `ship` (probe2.log).
   - Dirty worktree: `gate` and `push` exit 2, phase `ci` before and after; unknown gate name: byte-identical (probe.log).
   - `push --unit O-k`: not run by hand; covered by `test_no_phase_for_another_units_push_a_handed_back_ship_or_a_gate_that_starts_nothing` (item 10).
10. (b6c5fce) Spec test evidence 1 to 6. PASS. `uv run --no-sync --project . pytest -q -p no:cacheprovider tests/test_step_folds.py test_brief_bytes.py test_help_topics.py test_leases.py` (full paths under `skills/chantier/scripts/cli/tests/`): `97 passed in 116.48s`. `git diff --stat 1e2d475 HEAD -- .../test_brief_bytes.py` is empty: no `BRIEF_BYTES` figure moved.
11. (b6c5fce) Cards and lines. PASS. `git diff --word-diff 1e2d475 HEAD -- skills/chantier/references` read whole: cr-prompt, cr-ship, cr-review-step, lease, cr-driver, release-driver, concepts say what spec section 4 asks. The stack driver's long-wait line is unchanged (disclosed). The stack lease line printed by `take stack` reads `each renews it; at a wake that runs none: lease stack renew` (probe.log). `git diff --stat` on `commands/orders.py`, `references/hosts`, `topics/qa-results.md` is empty (Q7). `brief verifier CR-102` on the scratch project prints `gate CR-102 ok slow --lease <n>` in its facts.
12. (b6c5fce) Card byte table in the PR. PASS. For each file, `git show <rev>:<f> | tr -d '\r' | wc -c` at 1e2d475 and HEAD gives all 14 rows exactly. The 14 cards net -9 bytes (`topics.json`, not a card, +23). `cr-driver.md` 5,163 to 5,143.
13. (b6c5fce) "No agent's start text grows". PASS. `pytest -s test_brief_bytes.py` at head, and on a `git archive 1e2d475` extract with its own `src` on PYTHONPATH (20 passed): every one of the 18 roles is equal or smaller (cr-driver 8243 to 8240, release-driver 7625 to 7622, stack-driver 7800 to 7771). `verifier/evidence/brief-base.txt`, `brief-head.txt`.
14. (b6c5fce) Test counts and gates quoted by the PR. PASS.
    - CI run 47249540047 (`headSha` b6c5fce): `just check` windows `3814 passed, 39 skipped`; `just eval-dry-run` `dry run: 35 of 35 cases as expected`. `gh pr checks 575`: 5 pass.
    - Local long gate: `work/gates/20261204-025405.log`, first line `... head b6c5fce0c830697809e27b1a9e7794b32e13506d`, last `result: pass at b6c5fce...`.
    - Local `just check` and `eval-dry-run` at b6c5fce: the record's `before first push at b6c5fce: ...: pass` notes; not rerun by me.
15. (b6c5fce) PR description against the diff. PASS. `gh pr view 575 --json body,headRefOid`: headRefOid b6c5fce; sections, tables and the fold are well formed in the source; every delivered change is named (folds, lease lines, restored `session-shell` trigger, qa-driver wording, help size caps, facts gate line, scenario check, tests); Known gaps holds the unproven measure.

## Remarks, none failing

- The spec lists `references/qa-driver.md` as not changed; it is changed in wording only (the screenshot line, and `removed at your end,` cut, still said by its `Your end:` line). Its lease routine is untouched, and the PR discloses the change under Autonomous decisions.
- The PR says the seven help size caps rose "for the `--lease` and `--hold` words"; the `session-shell` cap (+23) rose for the restored trigger words, which the bullet above it discloses.
- `topics/cr-ship.md` still has a `ship <cr> <pr link>` line without `--lease` (the inspector's recorded minor); a claimed CR's `ship` without it is refused (probe2.log).
- The PR's "Verified at" and "CI green at" boxes are still blank at the time of this judgment.
- Not proved: the done-when measure (under 25 commands and about 40 model calls per Driver), which belongs to the closing cost eval.

## Description pass on the posted body (b6c5fce)

Claims 1 to 14 above are carried from b6c5fce: the head has not moved. This pass judges the description only.

16. (b6c5fce) The description as posted passes. PASS.
    - `gh pr view 575 --json body,headRefOid,baseRefName,isDraft`: headRefOid b6c5fce0c830697809e27b1a9e7794b32e13506d, base CR-577's branch, draft; `git ls-remote origin <branch>` gives the same SHA. Sections, tables, code block and `<details>` fold are well formed; no image, no `STALE`. The posted body equals `work/pr-body.md` but for one trailing blank line (`diff`).
    - Boxes: `just scenario` locally: `work/gates/20261204-025405.log`, first line `... head b6c5fce...`, last `result: pass at b6c5fce...`. CI: `gh pr checks 575`, 5 pass. `Review: approved at b6c5fce`: the record's note `r3 approved at 97fcbb6..., committed as b6c5fce0`. `Verified at b6c5fce`: claims 1 to 15. `just check (3814 passed, 39 skipped)`, `eval-dry-run (35 of 35)`: the record's `before first push at b6c5fce` pass notes; the same counts in CI at b6c5fce (claim 14), the first also in `work/scratch/r3-check.log`.
    - Diff: `git diff --stat 1e2d475 HEAD` (35 files) against Deliverables and Changes: the 14 cards of the byte table are the 14 changed card files; the seven raised help caps are seven in `git diff ... test_help_topics.py`; every delivered change is named.
    - Known gaps holds the unproven measure and the `ship` line without `--lease`. No role is the doer of this work outside Internal references (QA and stack driver are product terms).

Remarks of this pass, none failing:
- "The lease lines an agent reads no longer ask for a renewal at each wake" is broad: the `order qa` line (`commands/orders.py:163`) still asks; the same body states that exception ("The QA driver keeps renewing its claim at each wake").
- The Changes list's tests omit `test_driver_prompt.py` (one placeholder, `<n>`, added to a set); the Test plan's "and the adjusted files" covers it.
- The two earlier remarks on blank boxes and the wording of the help caps no longer apply.

VERIFIED
