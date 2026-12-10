# CR-609 verification

Head: 57d482acf80b515499fb260a37dc4d936392bfa4

Every claim below is judged at 57d482acf80b515499fb260a37dc4d936392bfa4 (`git rev-parse HEAD` in
the worktree, `git status --short` empty before and after). PR #625 `headRefOid` is the same SHA.

How the flows were run: `verifier/world.py` builds a throwaway repository, a local bare remote and
a stack batch under `work/scratch/` (removed at the end), and drives it with
`uv run --no-sync --project <worktree> chantier` (cwd the scratch repo, no live surface).
Probes: `verifier/probe_refusals.py`, `probe_takeover.py`, `probe_base.py`. Full outputs:
`verifier/evidence/after-refusals.log` (items 1 to 7), `after-takeover.log` (items 8 to 10),
`before-base.log` (the base, 232d91e5). `<home>` stands for the home folder in the logs.
"UNCHANGED" in a log means the events count, the stack lease's `renewed` and `expires`, and a
hash of the whole planning folder are the same before and after.

## Specification, Evidence 1 to 12

1. Handed-back CR, own ended lease 1, stack lease 2. VERIFIED (57d482a).
   `ship CR-101 <link> --lease 2` -> exit 2, `error: ship CR-101: lease 2 is the stack's, not
   CR-101's: run `ship CR-101 <pr link>` with no --lease (nothing recorded; `help lease`)`;
   `gate CR-101 unit --lease 2` and `note CR-101 "gaps: x" --lease 2` -> exit 2, same text with
   their own form. No `claim lost`, no `stop now`. UNCHANGED (events=15).
2. Own ended lease 1 = stack lease 1. VERIFIED (57d482a).
   `ship CR-101 <link> --lease 1` -> exit 2, `error: ship CR-101: CR-101's lease 1 ended: if it was
   yours, stop at once, nothing recorded; if you are the stack driver, run `ship CR-101 <pr link>`
   with no --lease (`help lease`)`; `gate`, `note` the same. UNCHANGED (events=13).
3. CR's own lease live (1), stack lease 2. VERIFIED (57d482a).
   `ship|gate|note ... --lease 2` -> exit 2, `... lease 2 is the stack's, not CR-101's: CR-101's
   lease 1 is live: its Driver runs it (nothing recorded; `help lease`)`. UNCHANGED. A not
   confirmed CR lease reads `... is not confirmed since 00:10 (...): its Driver runs it`.
4. `round CR-101 --lease 2` on a working CR. VERIFIED (57d482a).
   exit 2, `error: lease 2 is the stack's: `round CR-101` is CR-101's Driver's; the stack's number
   goes on the stack's commands (`stack`, `forge-stack`, `push <cr> --unit stack`, `lease stack`,
   among others) (nothing recorded; `help lease`)`. Same form for `handback blocked`, `phase`,
   `push`, `lease CR-101 renew|hold`, `msg steering`, `next CR-101`, `release start|go|published`
   (on a release CR) and `handback ready <link>`. With both numbers equal, the stop clause comes
   first. UNCHANGED. The stack's number stays accepted on `lease stack renew`, `log`, `handoff`,
   `next stack`, `msg steering --cr stack` (appended; exit 2 only for "no watcher subscribed").
5. Another number, and the own one. VERIFIED (57d482a).
   `ship|gate|note --lease 9` -> exit 3, `claim lost: CR-101 was taken again (lease 1) ...; stop
   now: nothing recorded`. Own live lease 1: `note`, `gate`, `ship`, `round` exit 0, also when
   the stack lease is 1 too. An ENDED stack lease's number -> `claim lost`, exit 3.
6. Handed-back CR, no `--lease`. VERIFIED (57d482a).
   `ship CR-101 <link>`, `note CR-101 "gaps: ..."`, `gate CR-101 unit` -> exit 0.
7. `access`. VERIFIED (57d482a).
   working CR: `access push CR-101 --lease 2` -> `push: refused: lease 2 is the stack's, not
   CR-101's` (also in `access CR-101 --lease 2`); handed back: `push: refused: CR-101 is ready`.
8. `take stack`, no stack agent. VERIFIED (57d482a).
   live lease: `take stack --epoch 1` -> exit 3, `stack is held: lease 1 live until ...; ...
   `take stack --reclaim --epoch <n>` only on the user's word`; UNCHANGED. Not confirmed lease:
   exit 0, `lease: stack 2 (...; ship <cr>, gate <cr> and note <cr> run with no --lease; ...)`;
   events `{"kind": "reclaim", "cr": "stack", "lease": 1, "state": "not confirmed"}` then `take`
   lease 2; the old number then reads `claim lost: stack was taken again (lease 2)`, exit 3.
9. `agents set stack - --epoch 1` on a not confirmed lease. VERIFIED (57d482a).
   `lease stack` goes from `not confirmed since ...` to `ended at ...`; `take stack` exit 0, lease
   2. A live one is ended by `-` too. A CR's not confirmed lease keeps today's rule (`agents set
   CR-101 -` leaves it; `take CR-101` still asks `--reclaim`).
10. Stack agent recorded, lease not confirmed. VERIFIED (57d482a).
    `next --epoch 1` -> `due: stack: lease not confirmed since ...; check with the host that its
    Driver ended, then `agents set stack - --epoch 1` then `take stack --epoch 1``;
    `stack CR-101 CR-102`, `forge-stack create`, `forge-stack rebuild` with no --lease -> exit 2,
    `... once the host shows the stack driver ended, `agents set stack - --epoch <n>` then `take
    stack --epoch <n>` starts a new one`. No `take stack --reclaim` named. `take stack
    [--reclaim]` itself: `a stack driver is recorded (agent-s) ...`. Following the advised route:
    exit 0, lease 2. Live lease with an agent: the existing live texts.
11. Tests. VERIFIED (57d482a).
    `env -u CHANTIER_BATCH uv run --no-sync pytest -q -p no:cacheprovider
    <tests>/test_refusal_gate.py test_help_topics.py test_lease_commands.py test_leases.py
    test_push.py test_brief_bytes.py` -> `M9: 38 refusals scanned in 5 files, 6 allow-listed`,
    `101 passed in 204.91s`. The removed `check_free` row `("stack", False)` is replaced by an
    assert that `check_free` returns the lease, plus
    `test_a_not_confirmed_stack_lease_is_taken_over_with_no_reclaim`.
12. Size figures move by the added words. VERIFIED (57d482a).
    `git diff HEAD~1 HEAD -- <tests>/test_help_topics.py` -> `lease` 3052 to 3269, `stack-make`
    3321 to 3365, `stack-gate` 1477 to 1521; test passes (item 11). Printed `help <t> --host
    claude`, base -> head: lease 3011 -> 3269, stack-gate 1477 -> 1521, stack-make 3321 -> 3365.
    Card bytes: lease.md +217, lease-steering.md +41, stack-gate.md +44, stack-gate-t3code.md
    +44; the word diff holds only the added clauses and the stack's route in lease-steering.
    `test_brief_bytes.py` unchanged and passing.
    "What changes": the `lease:` line (item 8), both `stack-gate` cards' Lease line,
    `topics/lease.md`, `lease-steering.md` are in the diff; `direct-mode-switch.md` step 8 already
    restarts by `take stack` with no `--reclaim` (unchanged); Grep finds no text left advising
    `take stack --reclaim` for a not confirmed stack lease.

## PR description (posted body = work/pr-body.md but for a final newline)

- Summary, the two faults. VERIFIED (57d482a). `before-base.log` (base CLI 232d91e5):
  `ship CR-101 <link> --lease 2` with the stack's number -> exit 3, `claim lost: CR-101 was taken
  again (lease 1) ...; stop now`. Not confirmed stack lease with an agent recorded: `next` and
  `stack` advise `take stack --reclaim`, which answers exit 2 `a stack driver is recorded
  (agent-s)`. With no agent: `take stack` exit 3 asking for `--reclaim`.
- Deliverables. VERIFIED (57d482a): items 1 to 10; see the wording note on handed-back changes.
- Blast radius, "the record's format does not change". VERIFIED (57d482a). `git diff --stat
  HEAD~1 HEAD` -> 16 files, no record model among them; `reclaim` is an existing event kind. One
  commit, so a plain revert.
- Autonomous decisions. VERIFIED (57d482a). `git show <rev>:.../core/leases.py | wc -l` -> 377 at
  base, 396 at head, `lease_stack.py` 50 lines; the limit is CONTRIBUTING.md:388 ("at most 400
  lines"). `next` and `access`: items 4 and 7. Not confirmed CR lease: item 3. `push` keeping
  `pushed ... but nothing was recorded`: the diff of `commands/push.py` and
  `test_a_lease_that_ends_during_the_push_still_says_it_pushed` (item 11).
- Known gaps. VERIFIED (57d482a). The take-over with no agent recorded and the old number's
  `claim lost`: item 8. `agents set --help` -> "`-` clears it (and ends the unit's live lease, so a
  restart does not wait)".
- Human decisions. VERIFIED (57d482a): read against `02-answers.md` (Q1, findings 1 to 3, writer's
  questions 1 and 2); none invented or dropped.
- Test plan, "they fail on the previous code". VERIFIED (57d482a). Base export of 232d91e5 with the
  head's `test_lease_commands.py` and `test_push.py`, `PYTHONPATH` on the base's `src` ->
  `9 failed, 17 passed` (the new stack-number, take-over, route and push cases, and the
  `check_free` row's new assert).
- Test plan, "Review: approved at 57d482a (carried from 59ddceb)". VERIFIED (57d482a).
  `log CR-609` -> `r2 approved at bd9f403..., committed as
  59ddcebc20b230a53755276b8db4431449a998e6`; `git range-diff 59ddcebc~1..59ddcebc HEAD~1..HEAD`
  -> `1: 59ddcebc = 1: 57d482ac` (same patch, rebased).

## Gates

- Long gate: this project's is the pipeline's `just scenario (ubuntu-latest)` job at the head. No
  local Windows run is owed: CR-609 is not the top of the stack (`status`: `long gate owed:
  none`). So no `chantier gate` log exists, and `handoff CR-609` shows its local box unchecked.
- `gh pr checks 625 --repo gsemet/chantier` at 57d482a: all pass: `just check` ubuntu, windows
  1/2 and 2/2, macos 1/2 and 2/2; `just eval-dry-run` ubuntu and windows; `just scenario
  (ubuntu-latest)` 9m13s
  (https://github.com/gsemet/chantier/actions/runs/48569565332/job/149233551848).
- `just check-changed origin/main` in the worktree at 57d482a -> exit 0: ruff, mypy (648 files),
  biome clean; `487 passed, 1 skipped`; release notes ok; tree unchanged.

## Wording (the verdict does not turn on these)

Wording: Deliverables: "`lease <cr> renew|hold`, `msg steering` and the release steps refuse the stack's number with a text of their own (exit 2, nothing recorded) that says it is the stack's and what to run." -> "`lease <cr> renew|hold`, `msg steering` and the release steps refuse the stack's number with a text of their own (exit 2, nothing recorded) that says it is the stack's and what to run. On a handed-back change, `round`, `handback` and `phase` still refuse on the change's status, as before."
Wording: Autonomous decisions: "because `core/leases.py` passed the 400-line limit" -> "because `core/leases.py` would have passed the 400-line limit"
Wording: Autonomous decisions: "gets the same \"its holder runs it\" ending as a live one" -> "gets the same \"its Driver runs it\" ending as a live one"

## Description pass (posted body of PR #625, judged alone)

Judged at 57d482acf80b515499fb260a37dc4d936392bfa4 (`git rev-parse HEAD`; `gh pr view 625 --repo
gsemet/chantier --json body,headRefOid` -> `headRefOid` the same SHA).

- Posted body = `work/pr-body.md`. VERIFIED (57d482a): `diff` of the two (CR stripped) differs by
  one final empty line only.
- Renders. VERIFIED (57d482a): `gh api repos/gsemet/chantier/pulls/625` as HTML -> every heading,
  list, the `<details>` fold and the five task boxes; no image in the body.
- The three Wording lines below are applied in the posted body. VERIFIED (57d482a).
- Box "Verified at 57d482a". VERIFIED (57d482a): `log CR-609` -> `verdict result=VERIFIED
  head=57d482ac...`.
- Box "CI green at 57d482a". VERIFIED (57d482a): `gh pr checks 625` -> 8 of 8 pass, macos 2/2
  included (37m53s).
- Box "Review: approved". Carried from 57d482a's full pass above (same head).
- "Changes" matches the diff. VERIFIED (57d482a): `git diff --stat origin/main...HEAD` -> 16
  files: the sources and four cards named, and four test files.
- Internal references, CR-607 edits the same two `stack-gate` topics and figures. VERIFIED
  (57d482a): `607-owed-local-long-gate/03-change-spec.md:170` names both cards;
  its `work/conflict-resolver/conflicts.md:12` records the `stack-gate` figure.
- Other sections are unchanged in meaning from the full pass; their claims are carried (same head).
  No new Wording line.

VERIFIED
