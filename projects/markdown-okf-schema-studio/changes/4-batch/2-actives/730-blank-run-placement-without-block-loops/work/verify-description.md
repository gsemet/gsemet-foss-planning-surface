# CR-730 description check (PR 872, as posted)

Result: VERIFIED
Head: 5719cf5d01f2db5a11713cd32f2b4cdc2bb3e0e9
open: none
Full pass: verify.md (same head). Wording: 6 items, below.

## Checks

All judged at 5719cf5. `<work>` is the CR's work folder.

Posted text: holds. `gh pr view 872 --json body` differs from `<work>/pr-body.md` by one trailing blank line only; `diff` of `pr-body.md` and `scratch/pr-body.checked-1.md`: same. `gh pr view 872 --json headRefOid`: 5719cf5d, draft, as intended.

Renders: holds. `gh api .../pulls/872 -H "Accept: application/vnd.github.full+json" --jq .body_html`: the seven `h2` sections, one table of 5 rows, one `mermaid` block, 6 checked task boxes, no `img`.

Matches the diff: holds. `git diff origin/main...HEAD` (7 files, 1 commit): `prepareRunBlocks` called once in `refresh` after `readBlockTree`; holder, above, below and nearest found by `firstIndex` bisection; `holderOf` returns the lower `place`, so the first holder of the list; changelog line, EDIT-049 S9, log entry and both tests are in the Test plan. No delivered change is left out.

Facts have proof: holds.
- Table: each of the 16 figures is the rounded `toggleMs` / `editMs` of `<work>/results-before.jsonl` and `results-after.jsonl`, rows with runs; `toggles` and `edits` hold 3 loads each; `bytes` 1,043,439 to 1,044,389 (1 MB) and 2,088,389 (2 MB). Measured again in verify.md C3 for two rows.
- Profile: `locateRun` 97.9% to 0.4% (toggle), 98.7% to 0.5% (edit), same files.
- "No visual change", same containers, places and order: verify.md, placement comparison, 0 of 204 states differ.
- "froze the preview for seconds", "without that search": verify.md C3; the diff.
- Blast radius: `git rev-list --count c83b8613..5719cf5`: 1, so a revert of that commit gives the base tree; `src` diff is `blankLines.ts` and `blankRunHosts.ts`.

Checked boxes have proof: holds.
- Tests: verify.md C1 (16852 to 254632 red before; 1312 to 5272 green) and C2. The comparison test also cannot compile on the previous code: `git show c83b8613:src/page/features/blankRunHosts.ts | grep -nE "^export"` lists no `holderOf`, `prepareRunBlocks`, `aboveOf`, `belowOf` or `nearestMapped`, which it imports.
- Requirements: verify.md C6; `@implements_req ...EDIT-049` at `blankRunHosts.ts:116`; `<work>/req-update.log` ("0 files updated", "0 indexes updated").
- Changelog: one `perf:` line under `## Unreleased` in the diff.
- Local gates: `<work>/just-check.log` ends `check: passed`; note "before first push at f74bfca: just check: pass"; `git log -1 --format=%T` is 0d9d287c for 3902576, f74bfca and 5719cf5.
- Review: `chantier log CR-730`: "r2 inspector approved at 7cd89b5", "r2 approved at 7cd89b5, committed as 3902576", then the recorded moves (head=3902576, head=f74bfca) and the push of 5719cf5. `git range-diff` of 3902576 and of f74bfca against `c83b8613..5719cf5`: `=`.
- CI: `gh pr checks 872`: every run job passes; real VS Code jobs, `perf`, `gallery`, `pages` and release jobs skipping.

Gaps, decisions, tickets: holds. No `UNVERIFIED` claim and no failed one in verify.md; no screenshot pair owed (nothing visible, `verifier/evidence/before-after.md`); no decision taken without the user in `coder/r1.md`, `r2.md`; no `issue:` line in `01-intent.md`; no `STALE` mark.

Images: none in the body. Scan of title and body for the username, a home folder path, `STALE`, `UNVERIFIED` and image tags: no match.

## Wording

None of these changes the verdict. The two SHAs named in the first two were not in the head's history: the ship check flagged such SHAs before (`chantier log CR-730`), so keeping the posted text there is defensible.

Wording: Test plan: "`just check` passed on the same source tree as 5719cf5" -> "`just check` passed at f74bfca, which has the same files as 5719cf5"
Wording: Test plan: "Review: approved; at 5719cf5 (carried over a clean rebase)" -> "Review: approved at 3902576; carried to 5719cf5 (clean rebases, same patch and same files)"
Wording: Test plan: "and a seeded comparison of the new search with a copy of the old one" -> "and a seeded comparison of the new search with a copy of the old one (a same-result check; it cannot compile on the previous code)"
Wording: Blast radius: "Grade: 1. Only where the "Blank line" blocks are searched for in the preview page." -> "Grade: 1. Only the search for the place of each "Blank line" block in the preview page changes."
Wording: Changes: "the nearest mapped block" -> "the nearest block that has source lines"
Wording: Deliverables: "" -> "| 5,000 | 1 MB | 0 | 0.06 s, 0.05 s | 0.02 s, 0.03 s |" (first row of the table: the row with no run, which the specification's table has)
