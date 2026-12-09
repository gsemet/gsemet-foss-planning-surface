# Verification of CR-584 (PR 593), second pass at c607c3f

Head: c607c3f82411699c72d8abdecd9476032af34158

Verdict in one line: the code claims, the move and the local gate stand at c607c3f; the description
now marks its proofs `carried from d09f50a` with a reason, but its Review box claims an inspector's
approval of the move at c607c3f that no Driver note records, so NOT VERIFIED until it is logged
(or the clause is removed).

`<worktree>` is the CR's worktree, `<CR>` the CR folder, `<ev3>` is `<CR>/work/verifier/evidence/`.
The first pass at this head is kept in `<CR>/work/verifier/verify-c607c3f-pass1.md` (M2, F1, C11),
the judgment at d09f50a in `<CR>/work/verifier/verify-d09f50a.md` (C1 to C11).

## Judged at c607c3f (this pass)

### H. Head, remote and base

Commands: `git -C <worktree> rev-parse HEAD`; `git -C <worktree> ls-remote origin <branch>`;
`gh pr view 593 --repo gsemet/chantier --json headRefOid,baseRefName,isDraft,state`;
`gh pr view 593 --json mergeable,mergeStateStatus`; `git merge-base --is-ancestor ab5e3ca HEAD`.

```text
c607c3f82411699c72d8abdecd9476032af34158
c607c3f82411699c72d8abdecd9476032af34158  refs/heads/chantier/batch-34/cr-584-model-lists-per-role-claude-first-gemini
{"baseRefName":"chantier/batch-34/cr-588-let-ci-be-the-pre-push-gate-with-a-windo","headRefOid":"c607c3f8...","isDraft":true,"state":"OPEN"}
{"mergeStateStatus":"UNSTABLE","mergeable":"MERGEABLE"}
origin cr-588 = ab5e3ca58d978a5e8b2d0ad796857ffdfd0cf957; anc=0
```

Worktree clean (`git status --short` empty).

### C12 judged again. The PR's description, as posted: FAILED (c607c3f)

Commands: `gh pr view 593 --repo gsemet/chantier --json body -q .body` saved as
`<ev3>/pr-body-c607c3f-v2.md`; `git diff --no-index --ignore-cr-at-eol` against
`<CR>/work/pr-body.md`: identical but for a BOM on line 1 and one trailing empty line.

Proof lines (Test plan), now:

```text
107: Local gates at `d09f50a`: `just check` (3860 passed, 39 skipped); `just eval-dry-run` (35 cases) at `c607c3f` (carried from `d09f50a`, itself from `b76c21b`: the restack on CR-588 moved one test hunk, the byte figures of `test_help_topics.py`, and no code)
108-110: matrix, real Gemini start, real Fable start: `at c607c3f (carried from d09f50a, itself from b76c21b: <same reason>)`
111: Review: approved at `6f99a2b` (the reviewed working tree, committed unchanged); restack move `d09f50a..c607c3f` approved by the inspector at `c607c3f`
```

- Carry marks (107 to 110): PASS. Each names its SHA and the reason; the reason matches the
  first pass's range-diff (M2: one hunk of `test_help_topics.py`, no code), and the worker's gate
  passed at c607c3f (F1, `<ev3>/check-changed-c607c3f.log`: `1364 passed, 1 skipped`, `[exit 0]`).
  Line 107 reads awkwardly (`Local gates at d09f50a ... at c607c3f (carried from d09f50a ...)`) but
  states the truth.
- Review box `approved at 6f99a2b`: PASS. `chantier log CR-584`:
  `2026-12-09T00:22:15Z driver note note=r3 approved at 6f99a2b37fc6..., committed as d09f50aa; just check passes at d09f50a`.
- Review box's second clause, `restack move d09f50a..c607c3f approved by the inspector at c607c3f`:
  FAILED. No proof in the record. `chantier log CR-584` after the push
  (`06:51:56Z driver push unit=stack ... head=c607c3f8...`) holds only the first verdict
  (`06:57:13Z NOT VERIFIED`) and the ship (`06:58:57Z`); no note of an approved pass at c607c3f.
  `grep -rln c607c3f` over `4-batch/` finds it only in `events.jsonl` (push, verdict, ship) and in
  this CR's `pr-body.md`, `verify.md` and `conflict-resolver/conflicts.md` (the conflict resolver's
  own fast gate, not an inspection). Per `help verifier-description`: "the Review box ... has no
  Driver's note of an approved pass at its SHA (`$CHANTIER log <cr>` ...: ... the move's head ...)"
  and "a claim stated as fact has no proof". The fix: the Driver logs the inspector's approval at
  c607c3f (`note "move d09f50a..c607c3f approved at c607c3f..."`), or drops the clause.
- The rest of the description (Summary, Deliverables, Changes, Known gaps, Human decisions) is
  unchanged from the text judged against the diff at d09f50a (C1 to C10 carried below); the move
  changed no code it describes (M2).

### CI at c607c3f (forge, read only)

`gh pr checks 593 --repo gsemet/chantier` (run 48247147002): `just check (ubuntu-latest) pass`,
`just scenario (ubuntu-latest) pass`, `just eval-dry-run (ubuntu-latest) pass`; macOS 1/2, 2/2,
Windows 1/2, 2/2 and `just eval-dry-run (windows-latest)` pending. Not mine to run; cited.

## Carried

- M2 (the move), F1 (worker's gate at c607c3f), C11 (rules at the head): carried from c607c3f's
  first pass (`<CR>/work/verifier/verify-c607c3f-pass1.md`): same head, worktree unchanged.
- C1 to C10: carried from d09f50a: the move touched no CLI source, configuration, agent file, web
  client file or card the CR changes (M2); claims, commands and outputs in
  `<CR>/work/verifier/verify-d09f50a.md`.

## Not proven by me

- The two real starts: the Driver's record `<CR>/evidence/real-starts.md`, made at b76c21b.
- The full `just check` on three systems: CI's, still pending on macOS and Windows.
- `just scenario` long gate: CI's ubuntu job passed at c607c3f; the local Windows run is owed by the
  stack's top (CR-589); `handoff CR-584` shows `[ ] long gate passed`.

## Background tasks

None started.

NOT VERIFIED
