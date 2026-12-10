# CR-609 verification

Head: 0a0f7d7317d9b3f4546eb16120b606b317393639

Second judgment, after a restack: old head 57d482a (base 232d91e5), new head 0a0f7d7 (base
origin/main ad127fdd). `git rev-parse HEAD` in the worktree is the Head above, `git status --short`
is empty, and PR #625 `headRefOid` is the same SHA.

## The move

Judged at 0a0f7d7:

- `git range-diff 232d91e5..57d482a ad127fdd..0a0f7d7` -> `1: 57d482ac = 1: 0a0f7d73` (same
  patch).
- `git diff <base> <head> | git patch-id --verbatim` -> `f3252e7026ec33d7ac824b3039ea010644d6dafa`
  for both.
- `git diff --stat 232d91e5 ad127fdd` -> three files: `scenario/README.md`,
  `scenario/run_scenario.py`, `skills/chantier/scripts/cli/tests/test_board_griller.py`. No CLI
  source, no card, and none of the files a proof below runs.

Reason of every carry below ("carried from 57d482a: same patch"): the patch is identical and the
base brought nothing that the claim's proof exercises.

How the flows were run (at 57d482a): `verifier/world.py` builds a throwaway repository, a local
bare remote and a stack batch under `work/scratch/` (removed at the end; the folder is empty), and
drives it with `uv run --no-sync --project <worktree> chantier`. Probes:
`verifier/probe_refusals.py`, `probe_takeover.py`, `probe_base.py`. Full outputs:
`verifier/evidence/after-refusals.log` (items 1 to 7), `after-takeover.log` (items 8 to 10),
`before-base.log` (base 232d91e5). `<home>` stands for the home folder in the logs. "UNCHANGED"
means the events count, the stack lease's `renewed` and `expires`, and a hash of the whole
planning folder are the same before and after.

## Specification, Evidence 1 to 12

1. Handed-back CR, own ended lease 1, stack lease 2. VERIFIED (57d482a; carried from 57d482a: same
   patch).
   `ship CR-101 <link> --lease 2` -> exit 2, `error: ship CR-101: lease 2 is the stack's, not
   CR-101's: run `ship CR-101 <pr link>` with no --lease (nothing recorded; `help lease`)`;
   `gate CR-101 unit --lease 2` and `note CR-101 "gaps: x" --lease 2` -> exit 2, same text with
   their own form. No `claim lost`, no `stop now`. UNCHANGED (events=15).
2. Own ended lease 1 = stack lease 1. VERIFIED (57d482a; carried from 57d482a: same patch).
   `ship CR-101 <link> --lease 1` -> exit 2, `error: ship CR-101: CR-101's lease 1 ended: if it was
   yours, stop at once, nothing recorded; if you are the stack driver, run `ship CR-101 <pr link>`
   with no --lease (`help lease`)`; `gate`, `note` the same. UNCHANGED (events=13).
3. CR's own lease live (1), stack lease 2. VERIFIED (57d482a; carried from 57d482a: same patch).
   `ship|gate|note ... --lease 2` -> exit 2, `... lease 2 is the stack's, not CR-101's: CR-101's
   lease 1 is live: its Driver runs it (nothing recorded; `help lease`)`. UNCHANGED. A not
   confirmed CR lease reads `... is not confirmed since 00:10 (...): its Driver runs it`.
4. `round CR-101 --lease 2` on a working CR. VERIFIED (57d482a; carried from 57d482a: same patch).
   exit 2, `error: lease 2 is the stack's: `round CR-101` is CR-101's Driver's; the stack's number
   goes on the stack's commands (`stack`, `forge-stack`, `push <cr> --unit stack`, `lease stack`,
   among others) (nothing recorded; `help lease`)`. Same form for `handback blocked`, `phase`,
   `push`, `lease CR-101 renew|hold`, `msg steering`, `next CR-101`, `release start|go|published`
   (on a release CR) and `handback ready <link>`. With both numbers equal, the stop clause comes
   first. UNCHANGED. The stack's number stays accepted on `lease stack renew`, `log`, `handoff`,
   `next stack`, `msg steering --cr stack` (appended; exit 2 only for "no watcher subscribed").
5. Another number, and the own one. VERIFIED (57d482a; carried from 57d482a: same patch).
   `ship|gate|note --lease 9` -> exit 3, `claim lost: CR-101 was taken again (lease 1) ...; stop
   now: nothing recorded`. Own live lease 1: `note`, `gate`, `ship`, `round` exit 0, also when
   the stack lease is 1 too. An ENDED stack lease's number -> `claim lost`, exit 3.
6. Handed-back CR, no `--lease`. VERIFIED (57d482a; carried from 57d482a: same patch).
   `ship CR-101 <link>`, `note CR-101 "gaps: ..."`, `gate CR-101 unit` -> exit 0.
7. `access`. VERIFIED (57d482a; carried from 57d482a: same patch).
   working CR: `access push CR-101 --lease 2` -> `push: refused: lease 2 is the stack's, not
   CR-101's` (also in `access CR-101 --lease 2`); handed back: `push: refused: CR-101 is ready`.
8. `take stack`, no stack agent. VERIFIED (57d482a; carried from 57d482a: same patch).
   live lease: `take stack --epoch 1` -> exit 3, `stack is held: lease 1 live until ...; ...
   `take stack --reclaim --epoch <n>` only on the user's word`; UNCHANGED. Not confirmed lease:
   exit 0, `lease: stack 2 (...; ship <cr>, gate <cr> and note <cr> run with no --lease; ...)`;
   events `{"kind": "reclaim", "cr": "stack", "lease": 1, "state": "not confirmed"}` then `take`
   lease 2; the old number then reads `claim lost: stack was taken again (lease 2)`, exit 3.
9. `agents set stack - --epoch 1` on a not confirmed lease. VERIFIED (57d482a; carried from
   57d482a: same patch).
   `lease stack` goes from `not confirmed since ...` to `ended at ...`; `take stack` exit 0, lease
   2. A live one is ended by `-` too. A CR's not confirmed lease keeps today's rule (`agents set
   CR-101 -` leaves it; `take CR-101` still asks `--reclaim`).
10. Stack agent recorded, lease not confirmed. VERIFIED (57d482a; carried from 57d482a: same
    patch).
    `next --epoch 1` -> `due: stack: lease not confirmed since ...; check with the host that its
    Driver ended, then `agents set stack - --epoch 1` then `take stack --epoch 1``;
    `stack CR-101 CR-102`, `forge-stack create`, `forge-stack rebuild` with no --lease -> exit 2,
    `... once the host shows the stack driver ended, `agents set stack - --epoch <n>` then `take
    stack --epoch <n>` starts a new one`. No `take stack --reclaim` named. `take stack
    [--reclaim]` itself: `a stack driver is recorded (agent-s) ...`. Following the advised route:
    exit 0, lease 2. Live lease with an agent: the existing live texts.
11. Tests. VERIFIED (0a0f7d7, run again).
    `env -u CHANTIER_BATCH uv run --no-sync --project <worktree> pytest -q -p no:cacheprovider
    <tests>/test_refusal_gate.py test_help_topics.py test_lease_commands.py test_leases.py
    test_push.py test_brief_bytes.py` -> `M9: 38 refusals scanned in 5 files, 6 allow-listed`,
    `101 passed in 123.37s`; `git status --short` empty after. The removed `check_free` row
    `("stack", False)` is replaced by an assert that `check_free` returns the lease, plus
    `test_a_not_confirmed_stack_lease_is_taken_over_with_no_reclaim` (carried from 57d482a: same
    patch).
12. Size figures move by the added words. VERIFIED (0a0f7d7: `test_help_topics.py` and
    `test_brief_bytes.py` pass in item 11; the figures carried from 57d482a: same patch).
    `lease` 3052 to 3269, `stack-make` 3321 to 3365, `stack-gate` 1477 to 1521. Printed `help <t>
    --host claude`, base -> head: lease 3011 -> 3269, stack-gate 1477 -> 1521, stack-make 3321 ->
    3365. Card bytes: lease.md +217, lease-steering.md +41, stack-gate.md +44,
    stack-gate-t3code.md +44; the word diff holds only the added clauses and the stack's route in
    lease-steering. "What changes": the `lease:` line (item 8), both `stack-gate` cards' Lease
    line, `topics/lease.md`, `lease-steering.md` are in the diff; `direct-mode-switch.md` step 8
    already restarts by `take stack` with no `--reclaim`; no text left advising `take stack
    --reclaim` for a not confirmed stack lease.

## PR description (posted body = work/pr-body.md but for a final newline)

- Posted body = `work/pr-body.md`. VERIFIED (0a0f7d7): `gh pr view 625 --json body -q .body`,
  `diff` with the file (CR stripped) -> `66d65`, one final empty line only. Same body as judged and
  rendered at 57d482a (carried from 57d482a: rendering of an unchanged body).
- Summary, the two faults. VERIFIED (57d482a; carried from 57d482a: same patch).
  `before-base.log` (base CLI 232d91e5; the new base changes no CLI source): stack number on `ship`
  -> exit 3 `claim lost ... stop now`; not confirmed stack lease with an agent recorded -> `take
  stack --reclaim` advised, then refused `a stack driver is recorded (agent-s)`.
- Deliverables, Blast radius, Autonomous decisions, Known gaps, Human decisions, Impacts, Changes.
  VERIFIED (57d482a; carried from 57d482a: same patch). `git diff --stat ad127fdd 0a0f7d7` at
  0a0f7d7 -> the same 16 files. The three Wording lines of the first pass are applied in the body.
- Test plan, "they fail on the previous code". VERIFIED (57d482a; carried from 57d482a: same
  patch): base export with the head's `test_lease_commands.py` and `test_push.py` -> `9 failed, 17
  passed`.
- Test plan, "Review: approved". VERIFIED (carried from 57d482a: same patch-id). `log CR-609` ->
  `r2 approved at bd9f403..., committed as 59ddceb`.
- Test plan boxes naming `57d482a`. The restack moved the head past the SHA they name; the pass and
  verdict carry over a clean rebase (`help retake`), so the boxes are to be marked as carried: the
  Wording lines below.
- Internal references, CR-607 edits the same two `stack-gate` topics and figures. VERIFIED
  (57d482a; carried from 57d482a: nothing of CR-607 entered the new base).

## Gates, and CI at the new head

- `gh pr checks 625 --repo gsemet/chantier` at 0a0f7d7, read at 15:37:05Z (run 48579762848):
  `just eval-dry-run (ubuntu-latest)` pass 2m53s; PENDING: `just check` ubuntu, windows 1/2 and
  2/2, macos 1/2 and 2/2, `just eval-dry-run (windows-latest)`, `just scenario (ubuntu-latest)`.
  The runners were queued. CI is NOT green at 0a0f7d7 at the time of this judgment; it is to be
  read again before the CR is called ready to merge.
- Long gate: the pipeline's `just scenario (ubuntu-latest)` job. Passed at 57d482a (9m13s,
  https://github.com/gsemet/chantier/actions/runs/48569565332/job/149233551848); carried from
  57d482a: same patch (`help retake`: a clean rebase owes no new long gate). The run at 0a0f7d7 is
  pending. No local run is owed: `status` says `long gate owed: none` (CR-609 is not the top of the
  stack), `handoff CR-609` -> `long gate CR-609 at 0a0f7d7: exempt`.
- `just check-changed origin/main` -> exit 0, `487 passed, 1 skipped` (carried from 57d482a: same
  patch).

## Wording (the verdict does not turn on these)

Wording: Test plan: "Local gates at `57d482a`: None: the PR's CI is the pre-push gate" -> "Local gates at `0a0f7d7` (carried from `57d482a`): None: the PR's CI is the pre-push gate"
Wording: Test plan: "Review: approved at `57d482a` (carried from `59ddceb`)" -> "Review: approved at `0a0f7d7` (carried from `57d482a`)"
Wording: Test plan: "Verified at `57d482a`" -> "Verified at `0a0f7d7`"
Wording: Test plan: "CI green at `57d482a`" -> "CI green at `0a0f7d7` (carried from `57d482a`; the run at `0a0f7d7` was still pending)"

VERIFIED
