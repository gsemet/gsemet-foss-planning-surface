# CR-530 verification

Head: a85f4631ae29b82b76180b6373bb976127086d67

PR: https://github.com/gsemet/chantier/pull/503 (draft). Worktree clean at that head (`git status --short`: empty).

Method: my own probe (`work/verifier/probe-test_probe.py`) drives the CLI in process on prepared batches, with the repository's own fixtures (`conftest`, `release_world`, `test_release_carries.world`). It runs from the scratch folder with `PYTHONPATH=<tests dir> pytest -p conftest -c /dev/null`, so the live planning folder is never touched. It prints what the CLI printed: `work/verifier/evidence/probe-transcript.txt` (usernames redacted). Run: `15 passed in 12.08s` (`work/verifier/evidence/probe-pytest-output.txt`). The probe's own first draft printed to stdout, which the fixture captures; that was a defect of the probe, not of the CR, fixed before the final run.

Focused test files, at a85f463, run in the worktree:
`uv run --no-sync pytest -q -n 4 test_release_carries.py test_release_rail.py test_order_drop_to.py test_hold_live.py test_park_back.py test_card_homes.py test_card_names.py` -> `130 passed in 324.82s`.

## Claims

1. Any CR dropped with a started CR above it marks it (stack and series, ordinary CR and release) — judged at a85f463.
   Command: probe `test_1_drop_with_started_cr_above[stack|series x change|release]` (`order drop <cr> --note ready`, then `status`, `stack --out-of-draft`, `next`, `take`).
   Output (stack/change; the release rows are identical):
   - `CR-103 carry CR-102's changes: do not merge them until it is out`, the first line of the route, after the order's own two header lines.
   - `turn the PR of CR-103 back to draft first: https://github.com/o/r/pull/3461`
   - `stack: \`take stack --note "drop: CR-102 to 3-ready"\`, or \`[foreman→stack] note drop: CR-102 to 3-ready\` to the running stack driver; then the drop steps (help stack-changes)`
   - series: `series, bottom up: \`take CR-103 --note "rebase: CR-102 dropped"\``
   - `status`: `handed back: 🟤 PR in draft CR-103 cee … | do not merge: carries CR-102's changes | \`help merge\``
   - `stack --out-of-draft CR-103` (stack): exit 2, `error: CR-103: it stays a draft: it carries CR-102's changes`. In a series: exit 2, `batch batch-01 is not a stack`.
   - `take CR-104` (CR-104 after CR-103): exit 2, `error: CR-104 waits for CR-103 carries CR-102's changes: it starts once each is handed back ready or merged`.
   - `next`: `due: restack owed: CR-103 carries CR-102's changes: the stack driver rebases it without them and ships` (series: `… : \`take CR-103 --note "rebase: CR-102 dropped" --epoch 1\``).
   CR-104, not started, is not marked (probe assertion `not carried(repo, d)`).
   Also in the committed tests (run): `test_the_crs_above_a_cr_that_is_gone_carry_its_changes` (kind x destination x mode, the working CR dropped at its order included): pass in the 130.

2. Middle of three: only the started CR above the dropped one is marked — a85f463.
   Command: probe `test_2_middle_of_three` (A, B, C in a stack; B dropped).
   Output: `CR-103 carry CR-102's changes: do not merge them until it is out`; assertion `carried(C) == [B] and not carried(A)` passes. The committed `test_a_cr_dropped_in_the_middle_marks_only_the_started_crs_above_it` also marks no unstarted release above (pass).

3. Parallel batch — a85f463.
   Command: probe `test_3_parallel`. C started and `after` names B, D not started and `after` names B, E started and names none, A. B is an ordinary CR that is dropped.
   Output: `CR-103 carry CR-102's changes: do not merge them until it is out`, then `turn the PR of CR-103 back to draft first: …`, then `\`take CR-103 --note "rebase: CR-102 dropped"\`` with no `series, bottom up` prefix. Only C is marked; A, D and E carry nothing (assertions pass).
   `ship` rail: `test_release_rail.py::test_in_a_parallel_batch_the_cr_waiting_for_a_dropped_cr_ships_without_its_changes` (pass, in the 130) drives `ship`: the head that holds the dropped CR's commit is refused with `still holds changes of <cr>, which left the batch`. The leaving CR waited for a kept CR A, and a head on A holding C's commit ships and the mark clears: A's commits are not refused. `test_ship_refuses_the_releases_changes_until_a_head_without_them` (stack and series, drop and abandon) also passes: refused with the commit's SHA, a copy of the patch refused, a clean head clears.

4. Held and parked CR dropped — a85f463.
   Command: probe `test_4_held_drop[stack|series|parallel x shipped|unshipped]`; the committed `test_the_drop_of_a_held_cr_names_who_waited_with_it` and `test_dropping_a_parked_cr_frees_its_dependent_and_names_who_takes_the_commits_out` (shipped and unshipped, 3 modes) pass in the 130.
   Output, shipped head, stack: `CR-101 was held; waiting with it: CR-102` (no tail), then `CR-102 carry CR-101's changes: do not merge them until it is out`, then one `stack: \`take stack --note "drop: CR-101 to 6-trash"\` …`, then `[foreman→driver CR-102] note rebase: stacked on the default branch, without CR-101`. The instruction is printed once (the probe counts it).
   Series and parallel: the same head line, `CR-102 carry …`, `[foreman→driver CR-102] note rebase: CR-101 dropped`. The held CR's dependent is marked (`carried == [CR-101]`).
   No started dependent (unshipped): today's line with its tail, e.g. `CR-101 was held; waiting with it: CR-102: the stack driver takes it out of their branches (\`take stack --note "drop: CR-101 to 6-trash"\`)`; no mark.

5. No mark for a CR that never shipped, nor for a dropped CR whose PR was merged — a85f463.
   Command: probe `test_5_never_shipped_and_merged`, `test_5b_merged_pr`.
   Output: the never-shipped ordinary CR dropped prints only `dropped CR-102 to 3-ready: …`, no `carry` line, nothing marked. A release abandoned with `merged_pr` recorded prints `abandoned CR-102: …`, `what it did stays done: merged: …`, no `carry` line, nothing marked.

6. Two marks, and `cancel` after a drop — a85f463.
   Command: committed `test_a_cr_reads_and_keeps_two_marks_each_of_its_own` (status line `do not merge: carries <rel>, <a>'s changes`) and `test_release_rail.py::test_ship_clears_two_marks_each_on_its_own` (refused for the first mark, then for the second, then cleared): both pass in the 130.
   `cancel` after a drop: probe `test_6_cancel_after_drop` (stack, ordinary CR working at the drop order). The drop prints the route once (`CR-103 carry CR-102's changes: …`, `stack: \`take stack --note "drop: CR-102 to 3-ready"\` …`). `chantier cancel CR-102 --epoch 1` then prints only `cancelled CR-102 to 3-ready; stopped 0: none`. No `carry` or route line is printed, and `carried(C) == [CR-102]` still holds. The committed `test_cancel_after_the_drop_of_a_marked_cr_keeps_its_mark_and_prints_no_second_route` (stack and series) also passes.

7. Cards and row R2 — a85f463.
   Command: `git diff HEAD~1 HEAD -- docs skills/chantier/references`, and `test_card_homes.py` + `test_card_names.py` (pass, in the 130).
   Output: `drop.md` says `<crs> carry <cr>'s changes` after a CR's drop or a release's abandonment. `order-drop.md` says any CR that leaves, in any mode (above it, waiting for it, or waiting with it while held or parked). `retake-notes.md` has one `rebase: <cr> dropped` line for a CR that reads `do not merge: carries <cr>'s changes`, `abandoned` kept for a release, and limits the held-or-parked line to a CR that reads no mark. `stack-drop.md` generalizes the release bullet to any CR dropped with started CRs on it. R2 reads `A CR carrying the changes of a CR that left the batch (a release that was abandoned included) is not to be merged until they are out.` The card tests read the quoted lines at the head and pass.

8. CI and the PR's claims — a85f463.
   Command: `gh pr checks 503` and `gh pr view 503 --json headRefOid,isDraft,baseRefName`.
   Output: `just check` pass on macos, ubuntu and windows; `just eval-dry-run (ubuntu-latest)` pass; `just scenario (ubuntu-latest)` pass. `headRefOid` is a85f4631ae29b82b76180b6373bb976127086d67 and the PR is a draft. The long gate is waived for the CR (gate line: waived O-11, stack; validated by CR-545), so I ran none (not claimed). The description is consistent with the diff: every file it names is in `git diff --stat HEAD~1 HEAD`. Its `[ ] Evidence`, `[ ] Verified` and `[ ] CI green` boxes are the Driver's to tick after this verdict. The forge reports `baseRefName: main`, while the facts name the CR-528 branch as the CR's base; I judged this a stack-wiring matter of the Driver and not of this CR's behaviour.

Not run by me: `just check` and `just eval-dry-run` locally (the Driver's before-push logs, in the facts, and CI at this head, cited above, pass); the long gate (waived).

VERIFIED
