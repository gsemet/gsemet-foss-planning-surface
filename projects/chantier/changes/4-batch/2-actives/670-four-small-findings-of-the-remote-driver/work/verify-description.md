# CR-670 description check: VERIFIED

Head: ea66ce23feb8bda8177583ef0dc48b1ea2631b16

PR: https://github.com/gsemet/chantier/pull/713, the title and body as posted.
Failed: none. open: none. Wording: 3 (below), none blocking.

## D1. Renders (ea66ce2)

`gh api repos/gsemet/chantier/pulls/713 -H "Accept: application/vnd.github.html+json" --jq .body_html`:
headings, lists and six task boxes render; `<details>` folds Changes, Impacts and Test plan; Internal
references is last, outside the fold. No image, no empty or "None" section.
`gh pr view 713 --json body,headRefOid`: head equal to the worktree's; the body equals `work/pr-body.md`
(`diff --strip-trailing-cr -B`: no difference). A search of it for the username or a home path: 0.

## D2. Matches the diff (ea66ce2)

`git diff chantier/batch-37/cr-661-select-the-byte-tests-on-a-card-edit-and...HEAD` read whole, and
`gh pr diff 713 --name-only`: seat.py, leases.py, t3code.json, docs/proofs/t3code.md, dry_run.py and
seven test files. Each Deliverables and Changes line is there; no delivered change is left out.
`git ls-remote`: the base is still 19ec4d0, the head ea66ce2.

## D3. Stated facts and checked boxes have a proof (ea66ce2)

- Deliverables, tests, evidence: `verify.md` C1 to C6, with their SHAs and carry reasons.
- Local gates: `work/coder/r1.md` and `r2.md`, `check-changed` pass; `log CR-670` notes of the same.
- Review: `log CR-670`, "r2 inspector approved at 9972929 (uncommitted diff)", "r2 approved at
  9972929, committed", then the move's head ea66ce2. The `+`/`-` lines of
  `work/scratch/inspector-diff-2.patch` and of `git diff 19ec4d0 ea66ce2` are identical (`cmp`).
- Verified: `log CR-670`, verdict VERIFIED at ea66ce2.
- CI green: unchecked. `gh pr checks 713` at 03:27:24Z: `just scenario` and both `just eval-dry-run`
  pass, the five `just check` jobs pending. No green is claimed.
- Finding 4, read in the code at ea66ce2: `test_status_index_services.py` line 211 asserts the private
  key is not in `status`; `status_block`, the only caller of `server_line`, is called by
  `commands/batch_status.py` alone; `cli.run` is not in `READ_OPS` (`board/api/ops.py`), so a
  profile's reader holds the private key.
- `seat take` gap: `_take` records `own_transcript(...)`, and `child_env` keeps the server's
  `T3CODE_THREAD_ID` (not in `FORWARDED_ENV`).
- Compaction gap: `hooks/register.tsx` hooks `session.compact`; the `reload-after-compact` row of
  `t3code.json` says there is no hook.

## D4. Gaps and decisions (ea66ce2)

- `verify.md` C9 is in Known gaps as `**UNVERIFIED:**`, with the wording of the specification (line 82).
- `verify.md` C7 (the `status` link test's pass) waits for the `just check` jobs alone. The body claims
  no pass of it and leaves "CI green" unchecked, which discloses it. Judged not a gap left out.
- Autonomous decisions match `02-answers.md` (D1, Q2 by its effect), the specification and the
  Coder's notes (the profile case, the dry run). Q1's open point is in Known gaps; see Wording 3.
- No `issue:` line, so no ticket is owed. No project PR template under `.github/`.

## Wording

Wording: title: "fix: thread id, UTC lease times and write guard notes on T3 Code" -> "fix: T3 Code thread id and write guard notes, UTC on lease times"
Wording: Autonomous decisions: "How each finding is fixed is the specification writer's reading of the code." -> "How each finding is fixed comes from a reading of the code, made when the specification was written."
Wording: Known gaps: "nobody has seen that hook run on T3 Code." -> "nobody has seen that hook run on T3 Code. No trial of it is filed: that is the owner's call."
