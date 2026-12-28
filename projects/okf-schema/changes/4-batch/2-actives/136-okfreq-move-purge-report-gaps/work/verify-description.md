# CR-136 description pass: NOT VERIFIED

Head: 0223a196196ab1d926ce67d63a5361fba54610e8
Posted body of PR 122 (equal to `pr-body.md` and `scratch/pr-body.checked-1.md`); `origin/main` 727a8bf.
Failed: F1 (Decisions, inner link listed), F2 (Known gaps, "neither rewritten"), F3 (speed, "moved requirement").
The code, and the claims C1 to C13 of `verify.md`, are not reopened.

## Failed

F1. Decisions: "A path that holds a Markdown link of its own has the inner link rewritten, and the definition is listed."
False in the plain case. `scratch/verifier/probe/c11b.py` and `d1.py` at 0223a19: `[e]: [x](SwRS-DEMO-CORE-004.md)`,
at the margin or quoted, `move --yes` exit 0, becomes `[e]: [x](../export/SwRS-DEMO-EXPORT-001.md)`, and no
`Link definitions` line is printed. `c11c.py`: it is listed for `[x](M.md)/../M.md`, where the whole path would
change too.
Replace with: "A path that holds a Markdown link of its own has the inner link rewritten; the definition is listed
only when its whole path would change too."
(`okfreq-cli.md` and `operations.md` word this limit the same broad way; noted under C11, not judged here.)

F2. Known gaps: "A reference definition whose path is written with a backslash escape or an HTML entity is neither
rewritten nor listed; inline links behave the same, as before this change."
"Neither rewritten" is false when the old ID is written plainly. `d1.py` at 0223a19:
`[e]: SwRS-DEMO-CORE-004\.md` becomes `[e]: SwRS-DEMO-EXPORT-001\.md`, and `...004&#46;md` becomes
`...EXPORT-001&#46;md`: the line changes, the path is not computed again (no `../export/`), nothing is listed.
Inline links, and base 727a8bf, give the same bytes.
Replace with: "A reference definition whose path is written with a backslash escape or an HTML entity does not have
its path computed again and is not listed (an old ID written plainly in it is still replaced); inline links behave
the same, as before this change."

F3. Speed: "the main cost before was listing the Markdown files of `tiers/` again for each moved requirement".
A purge moves none. `purge.py:637-653` calls `frontmatter_edits` for each requirement that is not purged, and
`scratch/profile-base.txt` counts 664 calls, 1,336 - 672: the listing was once per requirement that stays.
Replace "for each moved requirement" with "once for each requirement that stays".
(`verify.md` C9 accepted the old phrase; that was my error.)

## Checked and proven

- Rendering: headings, lists, table and boxes are well formed; no image, so no look to do.
- Six bullets of the description: `verify.md` C1, C2, C4, C5, C6, C8; one index per plan: `_Requirements.links`
  in the diff. No exit code change: C1 to C4. No runtime dependency: `git diff --stat origin/main...HEAD` has no
  `pyproject.toml`. Blast radius: the only source files are `okfreq/core.py`, `move.py`, `purge.py`.
- Speed table: the medians and "all six pairs" match the raw log `scratch/time-r3.log` (before: a1b286d; after:
  the round 3 code on it). "What remains is mostly YAML parsing": `scratch/profile-after.txt`. Identity: C9.
- Type of Change, the three checked boxes: gate `gates/20261228-103104.log` pass at 0223a19, the diff.
- Requirements and pages, Existing tests (one import line widened): the diff; C12, C13.
- Surfaces left unchanged: no step of the shared guideline names a report line; no scaffold file in the diff;
  no `(?i)`, outside folder or unusual definition in `examples/okfreq-examples/`, gate `0 files would change`.
- Verification and Known gaps (other items): `gh pr checks 122` (three jobs pass, macos fail) and its annotation
  "The job was not acquired by Runner of type hosted"; fuzz limits: `probe/fuzz_js.py`.
- Review box: log "move 654f7bf..0223a19 (conflict) inspector approved at 0223a19", after r3 approved at a1b286d.
- `verify.md` has no `UNVERIFIED` claim; `before-after.md` names no uncaptured pair; no `issue:` line.

## Wording (does not decide the verdict)

Wording: Description: "No path is printed or written." -> "The folder's path is never printed or written."
Wording: Description: "announces each `W008` that the move would add." -> "announces each `W008` warning (a `known_deviation` in a scope that follows no standard) that the move would add."
Wording: Description: "A purge leaves no line with only a comma." -> "A purge no longer leaves a comma alone on a line where it removes an item."
Wording: Description: "One file-link index is built per plan instead of one per requirement." -> "One file-link index is built per plan instead of one per requirement, and the check after `--yes` no longer loads the requirements a second time."
Wording: Speed: "three alternated runs, median)." -> "three alternated runs, median; before is a1b286d, after is this change on it, measured before the rebase. One run of each at 0223a19 against 727a8bf: preview 53.9 to 21.1 s, `--yes` 46.9 to 39.0 s)."
Wording: Checklist: "- [ ] My changes generate no new warnings" -> "- [x] My changes generate no new warnings (`just preflight` at 0223a19: no warning from the docs build or the requirements report)"
Wording: Known gaps: "The long gate ran on Windows only; Linux is covered by the CI `preflight` jobs at 0223a19." -> "`just preflight` was run locally on Windows only; Linux is covered by the CI `preflight` jobs at 0223a19."
