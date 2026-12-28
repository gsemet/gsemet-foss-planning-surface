# CR-136 description pass (second): VERIFIED

Head: 0223a196196ab1d926ce67d63a5361fba54610e8
Judged: F1, F2, F3 and the lines changed since `scratch/pr-body.checked-1.md`, in the body posted on PR 122.
open: none
`origin/main` 727a8bf. The code and the claims C1 to C13 of `verify.md` are not reopened.

## Posted text

`gh pr view 122 --json body,headRefOid` at 0223a19: the body equals `pr-body.md` but for one trailing newline,
and `scratch/pr-body.checked-2.md` equals `pr-body.md`. `git diff --no-index` of the two copies shows only the
items below; title, table, headings, boxes and the Review line are as last checked. No image.
`git ls-remote`: PR head 0223a19, main 727a8bf, so no proof is passed by the head.

## Failed items

F1 fixed, at 0223a19. Decisions now says the definition "is listed only when its whole path would change too".
`move.py` `body_edits`: `unchecked` gets a definition only when `found is not None`, the whole destination's
new path. Carried from 0223a19, first pass, same head: `scratch/verifier/probe/c11b.py`, `d1.py` (inner link
rewritten, not listed) and `c11c.py` (listed).

F2 fixed, carried from 0223a19, first pass, same head: Known gaps now states what `d1.py` showed (path not
computed again, not listed, a plain old ID still replaced, inline links and base alike).

F3 fixed, at 0223a19. "once for each requirement that stays": the `purge.py` loop skips purged IDs before
`frontmatter_edits`; `scratch/profile-base.txt` has 664 `inspect_file_links` calls (1,336 - 672) over `rglob`.

## Changed lines

- "The folder's path is never printed or written": C1; `_not_scanned` keeps only the warnings ending in
  "outside the project is not scanned", which name no path, so no "missing directory PATH" line is printed.
- "`W008` warning (a `known_deviation` in a scope that follows no standard)": `core.py` `_deviation_findings`; C5.
- "no longer leaves a comma alone on a line where it removes an item": C8.
- "the check after `--yes` no longer loads the requirements a second time": `git diff 727a8bf 0223a19 --
  src/okf_schema/okfreq/move.py` removes `load_requirements(plan.root)` from `_check`, which `purge` uses too;
  `marker_scan` still loads them once.
- Speed, before a1b286d and after: `scratch/time-r3.log`, `scratch/time_alternate.sh` (first pass). "One run of
  each at 0223a19 against 727a8bf: preview 53.9 to 21.1 s, `--yes` 46.9 to 39.0 s": `verifier/c9-timing.log`.
- "no warning from the docs build or the requirements report": `gates/20261228-103104.log`, pass at 0223a19:
  `sphinx-build -W`, "build succeeded"; requirements lint 0 changes, report generated with no warning. CI
  `preflight` 3.12 and 3.13 pass at 0223a19 (`gh pr checks 122`).
- "`just preflight` was run locally on Windows only; Linux is covered by the CI `preflight` jobs": same log and
  checks (cross-platform windows pass; macos, non-blocking, fail).
- New Known gaps bullet (docs word the inner-link limit more broadly): `git diff 727a8bf 0223a19 --
  docs/source/reference skills` says "when a Markdown link is written inside its path ... the command lists
  it"; the code lists it only when the whole path would change (F1).

Wording: none.
