# CR-758 description check
Result: VERIFIED (posted body of PR #931; 4 wording points, none changes the verdict)
Head: a7448c0278af44eaaa1cf2c5470ac86ce03fb342
open: none

Posted body (`gh pr view 931 --json body`) equals `scratch/pr-body.checked-1.md` (diff, blank lines ignored: none). `headRefOid` is a7448c0. No build or test run.

## Render
Headings, both tables of cells and the lists are well formed; no image, no fold, no empty section.

## Against the diff (7daea3ade..a7448c0, 9 files)
The table, "Changes" and "Impacts" match `package.json`, the publish tools' manifest, `pyproject.toml`, `CONTRIBUTING.md`, the release test and the `CHANGELOG.md` line. Lock moves: `verify.md` C3. No picture file is in the diff.

## Facts and their proof
- Before and after versions, one copy each: `verify.md` C1, C2, C3.
- Held-back ranges, read in the base lock: `mermaid` 11.17.2 `^0.16.47`; `chevrotain` 11.0.3 under `langium` `lodash-es` 4.17.21; `minimatch` `~10.2.4` and `^10.2.6`. In installed metadata: `sphinx` 9.1.1 `docutils<0.23`; `semgrep` 1.190.0 `mcp==1.29.0`, `wcmatch~=8.3`; `hol-guard` 3.63.0 `mcp<2`.
- `semgrep` imports `mcp.server.fastmcp` at start (`semgrep/cli.py:25`, `commands/mcp.py:19`). `verify.md` had left the `mcp` 2.4.1 half unchecked; checked now: its wheel keeps only a `fastmcp.py` that raises `ModuleNotFoundError` (`verifier/evidence/mcp-2.4.1-fastmcp.txt`). True.
- `pillow`, shipped packages, VSIX names: `verify.md` C2, C10, C7.
- No visual change: `gh pr checks 931` at a7448c0, `visual` to `visual-4` pass; maths scenarios are in `test/visual/mathScenarios.ts`.
- Local gates: `verify.md` C5 (304, the two files that are the whole `sphinx-check` recipe), release tests 18, both `uv pip check`; `just check`: Driver's note `before first push at 2da4168: just check: pass`.
- Review: log notes: approved at e1b5871 (working tree), `committed as 2da4168`, approved at fa32268, move to a7448c0 carried. `fa32268^{tree}` = `a7448c0^{tree}` (dcc9cab).
- CI green: `gh pr checks 931`, all non-skipped pass; heavy run 53140173184 at a7448c0, success at attempt 2. Attempt 1 failed `acceptance (trust-security)` only (plus `report` and `checks`, which sum up the others).
- Known gaps: `gates/mutation-head.txt` (self-test), `gates/stryker-probe.txt` (1 file, 97 mutants, failed initial run), `verify.md` C8 (publication).

## Gaps, decisions, ticket, review box
The `UNVERIFIED` claims of `verify.md` are either stated (C9, C4) or since proved by the CI at this head (C6, C10, C11, C12: `security`, `visual*`, `static`, heavy run). The one decision of the log (no `mcp` nor `wcmatch` override) is listed. The specification has no `issue:` line. The Review box has its Driver's notes.

## Public wording
Package bumps, parents and held-back versions only; internal references are in their section.

## Wording
Wording: Test plan: "the full `just check` ran before the branch was rebased" -> "the full `just check` passed before the branch was rebased"
Wording: Test plan: "(carried from fa32268)" -> "(carried from fa32268, whose files are identical)"
Wording: Test plan: "heavy jobs included" -> "including the jobs that run in a real VS Code"
Wording: Known gaps: "An acceptance test can time out waiting for the preview to render; it passed on a re-run." -> "One acceptance test timed out waiting for the preview to render, then passed on a re-run."
