Head: 6cf0030c1138c4c7c182566f41a76c4d327c6918

Verifier notes for CR-550, all judged at 6cf0030c1138c4c7c182566f41a76c4d327c6918 (`git rev-parse HEAD` in the worktree, clean). Run through the real CLI entry point (`uv run --no-sync --project <worktree> chantier ...`) on a scratch git repo with a bare remote, built outside the project and the repository (scratchpad, never the live planning folder, never the main checkout). A second clone pushed 2 commits to the bare remote; `git fetch origin` in the scratch clone then left it 2 behind (`git rev-list --left-right --count main...origin/main` = `0 2`).

## Claim 1: real `status` and `status --since 0` print the line when behind, and not after the fast-forward (SHA 6cf0030)

Command (scratch clone with a 1-CR running batch, `chantier status | head`, then `chantier status --since 0`), checkout 2 behind after a fetch:

```
main checkout: 2 behind origin/main (as of the last fetch)      <- `status`, after the `forge hub:` line
main checkout: 2 behind origin/main (as of the last fetch)      <- `status --since 0`, after the `forge hub:` line
```

Both forms print exactly `main checkout: 2 behind origin/main (as of the last fetch)`.

Placement: the line is printed right after `watch_lines(...)` in both code paths (`batch_status.py`, `batch_status_since.py`). In the real output the `watch: not running: ...` line is a tail line that `cli.py` (`TAIL`) keeps last, so with no watcher running the `main checkout:` line sits above that tail line; with a watcher running there is no such tail line and it follows the watcher lines. This is existing output ordering, not a defect of the CR; the PR's "right after the watcher line" is exact only when a watcher runs.

After `git merge --ff-only -q origin/main` in the scratch clone (`git rev-list --left-right --count main...origin/main` = `0 0`):

```
=== LEVEL status           : count of lines starting "main checkout:" = 0
=== LEVEL status --since 0 : count of lines starting "main checkout:" = 0
```

VERIFIED for the real flow.

## Claim 2: `order merged` `next:` line (SHA 6cf0030)

Scratch batch with 3 working CRs, checkout 2 behind, `chantier order merged CR-1 --epoch 0`:

```
merged CR-1: moved to 3-done
next: the main checkout is 2 behind origin/main: `help main-checkout`
```

(nothing was due, so the sentence stands alone, as the spec says). After the fast-forward (level), `order merged CR-2 --epoch 0`:

```
merged CR-2: moved to 3-done
next: nothing due: wait
```

exactly today's line. With the checkout behind again (1 behind), `order done O-1 --epoch 0`:

```
O-1 already done
next: nothing due: wait
```

no mention. The form "`<first due item>; the main checkout is <n> behind ...`" and the Chief of Staff's order case (no `next:` line) are covered by `test_order_merged_names_the_main_checkout_step_when_it_is_behind` (6 parametrized cases), which passed (see claim 6). The real run did not reach the "first due item; sentence" form (no due item in the scratch batch): that form is proved by the in-process test only.

VERIFIED.

## Claim 3: no fetch or git write by the new code (SHA 6cf0030)

Read `skills/chantier/scripts/cli/src/chantier/commands/checkout_line.py` at the head: its two git calls are `git("rev-parse", "--verify", "--quiet", "refs/remotes/<ref>")` and `git("rev-list", "--count", "HEAD..<ref>")`, both `check=False`. The only other git read is `core/git.py`'s `default_branch` (`git symbolic-ref --short refs/remotes/<remote>/HEAD`), reached only when neither the batch record nor the configuration names the default branch: a read, and the fallback the specification names. No fetch, no write. The in-process test `test_a_checkout_behind_prints_the_line_in_both_forms_and_in_any_mode` spies the git calls and asserts `{rev-parse, rev-list}` only (passed).

VERIFIED (the exact set is rev-parse and rev-list, plus symbolic-ref in the specified fallback, all reads).

## Claim 4: cards and topics (SHA 6cf0030)

`chantier help main-checkout` at the head prints (grep of its output):

- line 1: `topic main-checkout: the main checkout after a merge, a sync of the checkout, a main checkout: <n> behind line (foreman, chief-of-staff)` (the trigger gains `a main checkout: <n> behind line`; same text in `topics.json` line 565).
- "a skip with no `<why>` is itself a defect: a session that does not run the step notes `main checkout: not fast-forwarded: <why>` with the true reason, never nothing."
- step 1: "An eval stops it only on the word of the session that launched it ... only that word stops it, and the note reads `main checkout: not fast-forwarded: eval running`. Without that word the step runs".

Grep at the head:

```
foreman.md:17: - After each merge you record: the main checkout, `help main-checkout`; a `main checkout: <n> behind …` line in `status` means it was not run.
topics/merge.md:9: ... Then, in every mode, the stack path included: `help main-checkout`.
topics/stack-merge.md:9: Then, as after every recorded merge: `help main-checkout`.
chief-of-staff.md:35: An eval you launch while a batch runs: your launch message to its steering session says "the main checkout must not move for the run's length" (that run only; `help main-checkout`).
```

`foreman.md:17` is inside "You own". VERIFIED.

## Claim 5: PR body matches the diff (SHA 6cf0030)

`git diff origin/main...6cf0030 --stat`: 18 files, 277 insertions, 16 deletions: `checkout_line.py` (new), `batch_status.py`, `batch_status_since.py`, `next_lines.py`, `status/advice.py` (`NOTHING_DUE`), cards `main-checkout.md`, `chief-of-staff.md`, `foreman.md`, `merge.md`, `stack-merge.md`, `direct-mode.md`, `steering-reports.md`, `status-notes-more.md`, `topics.json`, tests `test_main_checkout_line.py` (new), `test_card_homes.py`, `test_brief_bytes.py`, and `scenario/run_scenario.py` (docstring only: named under "Autonomous decisions"). Every item of the PR's Changes and Autonomous decisions is in the diff and nothing of the diff is unnamed. `gh pr view 531`: head `6cf0030c1138c4c7c182566f41a76c4d327c6918`, draft, base `main`.

The PR's Known gap ("the check after the fast-forward has not been run by hand") is now run (claims 1 and 2); the "Evidence: before ... after" and "Verified at <sha7>" boxes are the Driver's to tick after this verdict. No claim of the PR body is false.

VERIFIED.

## Claim 6: tests (SHA 6cf0030)

`uv run --no-sync --project <worktree> pytest skills/chantier/scripts/cli/tests/test_main_checkout_line.py skills/chantier/scripts/cli/tests/test_card_homes.py skills/chantier/scripts/cli/tests/test_brief_bytes.py -q`:

```
64 passed in 75.54s (0:01:15)
```

The long gate `scenario`, `just check` and `just eval-dry-run` were not run by me (the Driver ran `just check` and `just eval-dry-run` at this head: pass, per the brief's notes; the long gate runs separately).

VERIFIED
