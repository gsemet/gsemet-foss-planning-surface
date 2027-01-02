# CR-690 description check (PR 829 as posted)

Result: VERIFIED. 6 wording faults, none changes the verdict.
Head: 6af9f9f83de8e0a4d728295fec752eac5a1cb90f
open: none
Product claims: not judged again here; they stand in `verify.md` (C4, C5 on the real artifact, C6, C8 UNVERIFIED, all named in the body's Known gaps).

Judged at 6af9f9f. Body read from the forge (`gh pr view 829 --json body,headRefOid,baseRefName`; copy `scratch/pr-body.posted-2.md`, same text as `scratch/pr-body.checked-1.md` but for a final newline). Base branch tip: `git ls-remote` gives 23e0aba0. Draft, open.

## Renders

- `gh api .../pulls/829 -H "Accept: application/vnd.github.html+json"`: the eight sections, one table, one mermaid block, seven ticked boxes. No image in the body.
- The mermaid block, rendered with the worktree's mermaid in headless Chromium (`scratch/render-body.js`, `scratch/deliverables-mermaid.png`): opened once, renders, two groups and their arrows; no username or home path.

## Against the diff 23e0aba0..6af9f9f

- `git diff` of the 20 files: the two jobs, `dry_run`, the release tools and their lock, Dependabot, `just update`, `ovsx` out of the root lock, CONTRIBUTING, release and CI guidelines, the moved test assertions, the requirements. Each claimed change is there; no delivered change of weight is left out (one short list, Wording 5).
- "files, destinations and order unchanged": read from the workflow diff (same VSIX, embed package, notes, images; Marketplace, GitHub release, Open VSX) and asserted by `test_workflows.py` and `test_release_split.py`, which pass (`verify.md` C2). The run on a runner is named UNVERIFIED.
- "The release works before and after these steps": `ci.yml` dispatches `release.yml` with `--ref "$DEFAULT_BRANCH"`; grep of `.github/workflows` finds no `VSCE_PAT` or `COPILOT_GITHUB_TOKEN`.
- "Two other workflows run project code with write access": `ci.yml` job `tag-release` (`contents: write`, `uv run ... scripts/version.py`), `copilot-plugin-candidate.yml` job `prepare` (`contents: write`, `just dev-ci`).

## Facts and boxes

| Statement | Proof |
| --- | --- |
| maintainer steps not done on 2026-12-26 | `evidence/c4-environment-release.log`, `evidence/c10-environment-secrets.log` |
| 34 failures on the base, 1016 passed | `verify.md` C2 |
| Requirements box | diff (SwRS-049 new, 006 and 047 updated, markers, log entry, index); `coder/r2.md`: `just requirements-update` pass; `gates/check.log` at 6af9f9f: `requirements-lint passed` |
| Changelog box | no `CHANGELOG.md` in the diff; commit type `ci` |
| Local gates box | `gates/check.log` (first line 6af9f9f8): 1 failed (`test_review_skill.py`), 1015 passed, every other step passed; `gates/release-tests-rerun.log`: 1016 passed |
| publish tools and actionlint box | `verify.md` C7 and C3, both run at 6af9f9f |
| Review box | `log CR-690`: "move a37865b..6af9f9f (rebase) inspector approved at 6af9f9f" |
| CI box | `gh pr checks 829` now: every check that ran passes, the others are skipped, none failed |
| 164 packages, 195 entries, ovsx 1.5.0 | `verify.md` C7 |

## Gaps and decisions

- The four UNVERIFIED claims of `verify.md` are under Known gaps. `before-after.md` has no uncaptured pair.
- Autonomous decisions: `overwrite: true` and `ovsx` 1.5.0, both in the diff; the log and `coder/r1.md`, `r2.md` hold no other choice to report (the SwRS without scenario ids follows the project's requirements rule).
- No `issue:` line (`intake/request.md`), so no ticket. No internal reference in the body.

## Wording

`a37865b` is the earlier base commit: it does not hold the change (`git cat-file -e a37865b:test/build/test_release_split.py` fails; not an ancestor of the head).

1. Wording: Test plan: "(at 6af9f9f, carried from a37865b)" -> "(at 6af9f9f)"
2. Wording: Test plan: "Review: approved at 6af9f9f (carried from a37865b)" -> "Review: approved at 6af9f9f"
3. Wording: Test plan: "Requirements: one SwRS added, two updated, markers in tests, `just requirements-update`" -> "Requirements: one software requirement (SwRS) added, two updated, markers in tests, `just requirements-update`; `just requirements-lint` passes at 6af9f9f"
4. Wording: Test plan: "on a copy of the base tree the release tests report 34 failures (at 6af9f9f)" -> "the release tests of this pull request, run on a copy of the base tree, report 34 failures (at 6af9f9f)"
5. Wording: Changes: "a named exception for the checksums and the file check of `release.yml`." -> "a named exception for the checksums and the file check of `release.yml`, which also covers the three inline steps the workflow already had."
6. Wording: Changes: "the embed package" -> "the embeddable Studio package"
