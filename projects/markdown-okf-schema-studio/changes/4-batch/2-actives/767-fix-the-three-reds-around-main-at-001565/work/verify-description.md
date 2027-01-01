# CR-767 description pass: NOT VERIFIED

Head: 2b535795a588344595dff74c2e315463238c1be3
Judged: PR 940 body and title as posted (`gh pr view 940`), equal to `work/pr-body.md` (only a trailing newline differs). No tests run.
Failed: D1 (heavy-run gap left out), D2 (host-test statement without proof in an accepted place).

## D1: a gap is left out (2b535795a)

`verify.md` "Claim 5: acceptance and static-windows-unit green in a heavy run: UNVERIFIED, not judged".
The posted "Known gaps" has no such line. The only trace is the unchecked "CI green" box, and `gh pr view 940` at 2b53579
lists `acceptance`, `integration`, `stress` and `perf` as SKIPPED on the PR, so that box does not cover the acceptance groups.

Fix, add under "Known gaps" (or state the heavy run and its result, once proven in `verify.md`):
`- **UNVERIFIED:** the toolbar-navigation and theme-zoom acceptance groups and the Windows unit tests are not yet shown green in a full CI run at 2b53579.`

## D2: a stated fact has no proof (2b535795a)

Posted: "the candidate fix does not pass the existing host tests as they are set up."
Neither `verify.md`, `work/gates/` nor `evidence/` shows it. The only record is the Coder's note `work/coder/r1.md` line 42
("13 of 80 fail or are cancelled with the patch ... 80 of 80 pass without it"), which is not proof.
Fix: put the run's output in `evidence/`, or drop that clause ("..., but that the CI run took that path is not shown, and no fix is included.").

## Checked and matching

- Diff `origin/main...HEAD` (11 files): the press rule (`linkNavigation.ts`, `linkEditing.ts`, `pageInput.ts`), the helper
  (`MOST`, `SHORT_MS`, `AGAIN`, `FIRST` = 3 unchanged, quarter read four times), the anchor and selection effects, CHANGELOG line
  under `## Unreleased`, SwRS EDIT-033 and markers. No delivered change is unmentioned.
- Red 3 and the link-click path: both stated as UNVERIFIED, consistent with `work/debugger/diagnosis.md` and `evidence/red3-swap-race.txt`.
- Local gate: `work/gates/check-2b535795a.log`, `check: passed`. Review: `log CR-767`, "r3 inspector approved at 001565767", then push to 2b535795a.
- No image in the body. Title matches the change. "CI green" is unchecked, no `STALE` mark, head not moved.
- Rendering: read from the Markdown source (sections, list, mermaid syntax); the rendered page was not opened.

## Wording

Wording: Test plan: "Review: approved, then committed as 2b53579" -> "Review: approved at 001565767, then committed as 2b53579"
Wording: Test plan: "Requirements: SwRS-MDOKFSTUDIO-EDIT-033 updated, markers in code and tests, `just requirements-update`" -> "Requirements: SwRS-MDOKFSTUDIO-EDIT-033 updated, markers in code and tests, requirements lint passed (at 2b53579)"
Wording: Test plan: "Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`" -> "Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md` (at 2b53579)"
