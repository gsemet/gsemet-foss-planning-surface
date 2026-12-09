# Verification of CR-584 (PR 593), third pass at c607c3f

Head: c607c3f82411699c72d8abdecd9476032af34158

Verdict in one line: the one failed claim of the second pass (the Review box's restack approval at
c607c3f, with no Driver note) now has its note in the record; the description is unchanged; the
code claims, the move and the gates stand. VERIFIED.

`<worktree>` is the CR's worktree, `<CR>` the CR folder, `<ev3>` is `<CR>/work/verifier/evidence/`.
Earlier passes kept: `<CR>/work/verifier/verify-c607c3f-pass1.md` (M2, F1, C11),
`<CR>/work/verifier/verify-c607c3f-pass2.md` (H, C12 failed, CI), `<CR>/work/verifier/verify-d09f50a.md`
(C1 to C11).

## Judged at c607c3f (this pass)

### H. Head, remote and base

Commands: `git -C <worktree> rev-parse HEAD`; `git -C <worktree> status --short`;
`git ls-remote origin chantier/batch-34/cr-584-model-lists-per-role-claude-first-gemini`;
`gh pr view 593 --repo gsemet/chantier --json headRefOid,baseRefName,isDraft,state,mergeable,mergeStateStatus`.

```text
c607c3f82411699c72d8abdecd9476032af34158
(status empty)
c607c3f82411699c72d8abdecd9476032af34158	refs/heads/chantier/batch-34/cr-584-model-lists-per-role-claude-first-gemini
{"baseRefName":"chantier/batch-34/cr-588-let-ci-be-the-pre-push-gate-with-a-windo","headRefOid":"c607c3f82411699c72d8abdecd9476032af34158","isDraft":true,"mergeStateStatus":"UNSTABLE","mergeable":"MERGEABLE","state":"OPEN"}
```

(`ship`'s `conflict=True` at 06:58:57Z was read against `base=main`; the PR's base is CR-588's
branch and the forge says MERGEABLE there. UNSTABLE = CI jobs still pending, below.)

### C12 judged again. The PR's description, as posted: PASS (c607c3f)

Command: `gh pr view 593 --repo gsemet/chantier --json body -q .body` saved as
`<ev3>/pr-body-c607c3f-v3.md`; `git diff --no-index --ignore-cr-at-eol` against
`<ev3>/pr-body-c607c3f-v2.md` (judged in pass 2): one change, line 1's BOM only
(`-M-oM-;M-?## Summary` / `+## Summary`); against `<CR>/work/pr-body.md`: one trailing empty line only.
The text is the one judged in pass 2.

- Carry marks (Test plan lines 107 to 110): PASS, carried from pass 2 (same text, same head).
- Review box `approved at 6f99a2b`: PASS, carried from pass 2 (`chantier log CR-584`:
  `00:22:15Z driver note note=r3 approved at 6f99a2b37fc6..., committed as d09f50aa; just check passes at d09f50a`).
- Review box `restack move d09f50a..c607c3f approved by the inspector at c607c3f`: PASS now.
  Command: `chantier log CR-584 --batch batch-34` (tail):

```text
2026-12-09T06:51:56Z driver push unit=stack branch=chantier/batch-34/cr-584-model-lists-per-role-claude-first-gemini head=c607c3f82411699c72d8abdecd9476032af34158 expected=d09f50aa1fad61d1a91b486f165e88499dd803fa
2026-12-09T07:01:46Z driver verdict result=NOT VERIFIED head=c607c3f8...
2026-12-09T07:02:02Z driver note note=move d09f50a..c607c3f (restack) inspector approved at c607c3f
2026-12-09T07:02:04Z driver note note=restack: on CR-588 ab5e3ca, head c607c3f
```

  `chantier handoff CR-584` lists the same two notes. The move it approves is the one M2 judged
  (one hunk of `test_help_topics.py`, no code).
- The unchecked boxes (`Verified at the pushed head`, `CI green at the pushed head`) claim nothing.

### CI at c607c3f (forge, read only, not mine to run)

`gh pr checks 593 --repo gsemet/chantier` (run 48247147002): `just check (ubuntu-latest) pass 7m11s`,
`just scenario (ubuntu-latest) pass 8m2s`, `just eval-dry-run (ubuntu-latest) pass 3m23s`,
`just eval-dry-run (windows-latest) pass 10m12s`; `just check` macOS 1/2, 2/2 and Windows 1/2, 2/2
pending. The PR's box "CI green at the pushed head" is unchecked, so no claim is wrong.

### Gates (handoff)

`chantier handoff CR-584`: `[ ] long gate passed`. Not run by me: AGENTS.md puts the local Windows
`scenario` run on the stack's top only (CR-589 stacks above), and the CI long gate
`just scenario (ubuntu-latest)` passed at c607c3f (above). The Driver's handback carries
`no_gate=AGENTS.md: in a stack batch only the CR on top owes the local Windows long gate`.

## Carried

- M2 (the move), F1 (worker's gate at c607c3f, `<ev3>/check-changed-c607c3f.log`: `1364 passed,
  1 skipped`, `[exit 0]`), C11 (rules at the head): carried from c607c3f's first pass: same head,
  worktree clean.
- C1 to C10: carried from d09f50a: the move touched no CLI source, configuration, agent file, web
  client file or card the CR changes (M2); claims, commands and outputs in
  `<CR>/work/verifier/verify-d09f50a.md`.

## Not proven by me

- The two real starts: the Driver's record `<CR>/evidence/real-starts.md`, made at b76c21b
  (carried in the description with its reason).
- The full `just check` on macOS and Windows: CI's, still pending.

## Background tasks

None started.

VERIFIED
