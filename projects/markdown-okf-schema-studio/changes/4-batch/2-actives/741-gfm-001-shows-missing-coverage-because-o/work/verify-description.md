# CR-741 Verifier: PR 880 description, later pass

Result: VERIFIED (the posted body). PR 880 itself is CONFLICTING since its base branch was pushed again; see "Base branch".
Head: 903d814cfe3ecb34927572f4546f02fe99b5489d
open: none
Wording: 1 item, last section.

Scope: the posted body only; changed since the earlier pass: the "Known gaps" section and the ticked CI box. The rest is carried from 903d814: head and body text of those parts unchanged.

## Posted body

PASS (903d814). `gh pr view 880 --json body --jq .body` diffed with `work/pr-body.md`: identical but for one trailing empty line; `work/pr-body.md` and `work/scratch/pr-body.checked-1.md` are identical. It renders (headings, tables, lists; no image, no fold, so no image to look at). It names no user or home folder.

## CI box: "CI green at 903d814 (the jobs a pull request runs)"

PASS (903d814).

- `gh run view 52440489432 --json headSha,conclusion,status`: headSha 903d814cfe3ecb34927572f4546f02fe99b5489d, completed, success.
- `gh pr checks 880`: every job that ran passes (static, static-unit, static-windows, static-windows-unit, security, viewer-graph, embed, visual 1-4, equality 1-4, checks, report); heavy and release jobs "skipping".

## Known gaps

PASS (903d814).

- "did not pass whole": `work/before-push-check.log`, `check: FAILED (unit)` (C8 of `verify.md`).
- "one Chromium unit test from the base pull request fails intermittently": the test was added by b00798bb (C8); failures and reruns as in the CR's log, notes of 03:20 and 03:22 UTC.
- "CI skips it for lack of Chromium": both unit reports of run 52440489432 (`reports-static-unit-attempt-1`, `reports-static-windows-unit-attempt-1`), `check/unit.log` line 7844: "Auto adds the probes of all tables before it reads one ... # no Chromium can start here". No other recipe names the file (`widthVerdicts` is absent from `package.json`, `justfile`, `scripts/`, `.github/`).
- No other gap: `verify.md` has no `UNVERIFIED` claim and no other accepted failure.

## Base branch

Not a fault of the body; to handle before merge.

- `gh api repos/gsemet/markdown-okf-schema-studio/pulls/880`: base b7b4044019e1f5b3b8cb493e17e9d3fce2a9135f, head 903d814, 2 commits, 52 files, `mergeable_state: dirty`.
- `git reflog show --date=iso` of the base's remote ref: pushed to b7b40440 at 04:52:17 +0100, after the body was posted (03:51:53 UTC).
- The second commit shown is the base pull request's former commit b00798bb. This CR's own change is still `git diff b00798bb HEAD`: `CONTRIBUTING.md`, `pyproject.toml`, `uv.lock`, which the body describes.
- A restack moves the head: the boxes that name 903d814 (Local gates, Review, CI) then need proofs at the new head. `git diff --stat b00798bb b7b40440 -- requirements` is not empty, so the report figures may change too (not measured).

## Wording

Wording: Deliverables: "The figures are from the report made on the base of this pull request." -> "The figures are from the report made on commit b00798bb with this change."
