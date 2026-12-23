# CR-674 verification

Result: VERIFIED
Head: cad6f7386006b73073d94ec3ca9c35215c708cc5
open: none
Pending in CI when written (not waited for): static-windows, visual-2, visual-3, visual-4.

All claims below were judged at cad6f7386006b73073d94ec3ca9c35215c708cc5, unless a claim names another SHA. `verifier/` paths are under this folder. The worktree was clean in git at the end (`git status --short` printed nothing).

## 1. The example is the radio list (Evidence 1) - pass

Built by `fnm exec -- just requirements-chunks` (exit 0), `npm run compile` (exit 0), then `writeRequirementsPages` on the real chunks, by `verifier/probe.cjs` (my own checks, read from the DOM in Chromium). Output in `verifier/probe.log`, `failed checks: 0`.

- `report_example SwRS-MDOKFSTUDIO-MDEXT-005`; one example card, naming it, href `markdown-extensions/SwRS-MDOKFSTUDIO-MDEXT-005/`, which answers 200 with the title `Behaviour SwRS-MDOKFSTUDIO-MDEXT-005`.

## 2. The two excerpts (Evidence 1) - pass

Same run, at 1128 and 390 px.

- Code first: `In the code ... src/core/render/attributeShift.ts:44`, lines 43-50. Test second: `In the test ... test/core/render/radioGroups.test.ts:35`, lines 34-41.
- Line numbers consecutive; each of the 8 line texts equals that line of the repository file (0 differ, both files).
- Exactly one highlighted line per excerpt, the captioned one: `// @implements_req SwRS-MDOKFSTUDIO-MDEXT-005` and `// @tests_req SwRS-MDOKFSTUDIO-MDEXT-005#S1`.
- Coloured runs: 19 and 8.
- The code excerpt shows the function `shiftIdentifierList` (decision 1); the diff of `src/` is that one marker moved below the doc comment.

## 3. The look in Chromium (Evidence 2) - pass

Same run.

- Marker line `rgb(237, 230, 218)`, both neighbours `rgb(251, 248, 241)`; it equals the computed `var(--code-bg)`.
- Line numbers drawn (`::before` "43" / "34", 30.9 px wide in 44.7 px of padding).
- Test excerpt: plain `rgb(43,42,39)`, comment `rgb(87,96,106)`, keyword `rgb(160,36,90)`, string `rgb(20,102,31)`: four colours.
- Lowest contrast of any text on its background, line numbers included: 5.15:1 (comment on the marker line).
- Page sideways scroll 0 px at 1128 and at 390. At 390 the excerpt scrolls inside its own box (`overflow-x: auto`).
- No page error.

The spec's Colours table gives the marker line on `#ececec`; decision 2 replaces that with `--code-bg`, and the ratios above are the ones measured.

## 4. No warning (Evidence 3) - pass

`verifier/chunks-head.log` (stdout and stderr of `just requirements-chunks`): `grep -c '^okfreq: report_example'` gives 0; the only output lines are the two commands and `Generated: out\requirements-chunks\manifest.json`. The installed package is okf-schema 0.21.0, and its `html_model.py:787` is where that warning line is written.

## 5. The new tests fail on the previous generator and pass at the head (Evidence 1, last line) - pass

The CR changes these two checks, so only these two cases were run, by name (`--test-name-pattern="report_example names|excerpts of the real example"`), not a suite.

- Chunks written with `uvx --from "okf-schema[diagrams]==0.20.0" okfreq generate-report ...` over the head's bundle: exit 1, `pass 0, fail 2` ("the example card links to that requirement"; "the code excerpt and the test excerpt"). `verifier/tests-on-0.20.log`.
- Chunks rebuilt with the head's 0.21.0: exit 0, `pass 2, fail 0`. `verifier/tests-head.log`.

Both carry `// @tests_req SwRS-MDOKFSTUDIO-DELIV-001#S1`.

## 6. The lock file (Evidence 4) - pass

`git show origin/main:uv.lock` against `uv.lock`, both parsed with `tomllib`: 132 packages each; only `okf-schema` 0.20.0 -> 0.21.0, its dependency list gaining `pygments`. Pygments is 2.21.0 before and after. The one other difference is this project's own `requires-dev` entry for okf-schema (`>=0.20.0` -> `>=0.21.0`), which mirrors `pyproject.toml`; the rest of that metadata and the top-level keys are equal.

## 7. What changes, and Out of scope - pass

`git diff origin/main --stat`: 11 files, 145 insertions, 31 deletions.

- `pyproject.toml` asks `>=0.21.0`; `CONTRIBUTING.md` says "the floor of okf-schema 0.21" and that `report_example` chooses the example; `requirements/config.yml` has the key with its comment.
- DELIV-001: S1 reworded, the line-number Known issue removed (the other stays), Verification notes name the two test titles as they are in the test files, `theme.ts` added to `implemented_in_files`; the normative statement is not in the diff. No MDEXT-005 file is in the diff. `requirements/tiers/log.md` has a dated entry.
- `theme.ts` sets only `--okfreq-code-mark`, from `--code-bg`. No second highlighter, no dark theme, no change to the copied skill. No CHANGELOG line, the commit being `build:`.

## 8. Gates (Evidence 5) - pass, four CI checks still pending

No suite was rerun.

- `gh pr checks 791` at head cad6f73: pass `static`, `security`, `viewer-graph`, `embed`, `visual`, `visual-scope`; pending `static-windows`, `visual-2`, `visual-3`, `visual-4`; the real VS Code jobs skipped, as on any pull request.
- Driver's notes: `before first push at b53da47b: just ci-static: pass`, `... just ci-viewer-graph: pass`, `... just ci-security (after just clean): pass`. Logs `gates/ci-static-b53da47b.log` (holds `requirements-lint passed`, ends `ci-static: passed`), `gates/viewer-graph-b53da47b.log` (58 pass, 0 fail, the two tests of claim 5 among them), `gates/ci-security-b53da47b.log` (`security-scan: passed for commit b53da47b...`). On Windows these two static and security stages are what `just preflight` runs.
- Head moved b53da47b -> cad6f738: `git diff b53da47b cad6f738` shows only `requirements/tiers/log.md` and `SwRS-MDOKFSTUDIO-DIAG-008.md`, the docs commit 7ac71c07 that is now `origin/main`; `git merge-base --is-ancestor origin/main HEAD` exits 0.

## 9. Screenshots (Evidence 6) - pass

Each opened once. None shows a username or a home folder (paths are repository-relative).

- `../evidence/example-card-before.png`: the DELIV-001 card with two plain blocks, no line numbers, no highlight.
- `../evidence/example-card-after.png`: the MDEXT-005 card, coloured code, line numbers 43-50 and 34-41, lines 44 and 35 highlighted with a left bar. It matches my capture of the head, so no new after image is needed.
- Mine, `verifier/evidence/verifier-card-1128.png` and `verifier-card-390.png`: same content. The site header over the top or middle of them is the sticky header caught by the element capture.
