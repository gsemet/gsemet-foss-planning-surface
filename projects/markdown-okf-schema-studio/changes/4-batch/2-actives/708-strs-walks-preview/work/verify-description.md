# CR-708 description pass (PR 850, posted text)

Result: NOT VERIFIED
Head: 5d1c302a773151fa5e1eb1217511cc417ce9c7ec
Failed D1: a word of the scenario table does not render
Failed D2: a checked box says every claim is verified; verify.md says otherwise
Failed D3: two rows of the scenario table name a wrong file or an old title
Failed D4: "four new Chromium page tests" are eight tests in four new files
Failed D5: decisions of the owner and of the Griller are missing from the decision sections
open: D1 to D5

`W` is the worktree, `CR` the CR folder. The text judged is the body on GitHub (last edit 2026-12-28T04:35:13Z), saved as `CR/work/scratch/posted-body.md`; it equals `CR/work/pr-body.md` but for one trailing newline. The copy `CR/work/scratch/pr-body.checked-1.md` is NOT the posted text: it has an earlier layout (Changes, Human decisions and Evidence in one "Details" fold). Compare a later pass with `posted-body.md`.

## Failed

D1 FAILED (5d1c302). `gh api repos/gsemet/markdown-okf-schema-studio/pulls/850 -H "Accept: application/vnd.github.full+json" --jq .body_html`, row 002 S7:
- rendered: `"a lone raw <a href=""><img style="max-width: 100%;"></a> block is a mapped block with a source line"`
- the word `<img>` of the test name is outside a code span, so it shows as an empty image.
- Fix: put each quoted test name that holds `<...>` in a code span, or write `&lt;img&gt;`. Source: `CR/evidence/c11-scenario-tests.md`.

D2 FAILED (5d1c302). Test plan, checked: "CI green at `5d1c302`, and every claim above verified at `5d1c302`".
- The same body, Known gaps: "**UNVERIFIED:** the external-link change ... not observed in a window."
- `verify.md` C4: "The other 20 walks' breaks are the coder's table (`CR/evidence/c4-walk-breaks.md`), not re-proved." The body shows all 27 under "Each walk fails when its path is broken".
- `verify.md` head: "PR-text items ... are not judged"; the walk times and the 142 s and 98 s figures are not from 5d1c302 (`CR/evidence/c3-walks.md`; run 52210988539 is at 9ddaf84).
- CI green itself holds (`gh pr view 850`, every check that ran SUCCESS). Fix: "CI green at `5d1c302`".

D3 FAILED (5d1c302). `python -I CR/work/verifier/table.py W CR/work/scratch/posted-body.md` (93 rows), then `grep` in W:
- 002 S3 names `test/core/render/mystFeatures.test.ts`; the test is in `test/core/render/renderReq.renderingCore.requirements.test.ts` line 218. mystFeatures has no `002#S3` marker.
- 012 S3 names "... the allow-list are kept and a removed container goes with its content"; at the head the test is "inside an HTML block the tags of the allow-list are kept, the nine others are text and a removed container goes with its content" (`mystRawHtml.test.ts` line 78).
- Fix in `CR/evidence/c11-scenario-tests.md` and the body.

D4 FAILED (5d1c302). Changes and Autonomous decisions say "four new Chromium page tests".
- `git show HEAD:test/page/<f>.test.ts | grep -cE '^\s*(test|it)\('`: stickyBandInChromium 2, themeHostsInChromium 2, tocColumnInChromium 2, toolbarPlaceInChromium 2.
- Fix: "eight Chromium page tests in four new files" (both places).

D5 FAILED (5d1c302). `CR/02-answers.md`, "Questions of the specification", against the two decision sections:
- walks-preview-Q1 (the owner): correct the text of the use case instead of making the product list diagnostics. Not under Human decisions (Deliverables states the result only).
- walks-preview-Q3 and Q4 (Griller, an agent): the acceptance emulates the reduced-motion preference; the title and text of the failed-render requirement are corrected too. Neither is under Autonomous decisions, which the project guideline requires ("A decision an agent took without the user is listed"). `CR/work/body.py` replaced "(decision walks-preview-Q3)" with "(a state set before the walk)".
- Fix, Human decisions: "A failed render: the requirement text is corrected (page kept, marked stale, with the reason); the product does not gain a list of diagnostics." Autonomous decisions: "The real-window walk of the reduced-motion path sets the preference by emulation." and "The related requirement on failed renders gets the same correction, title included."

## Holds

H1 (5d1c302) sections, fold, tables and the Mermaid block render (body_html: one `<details>`, one mermaid section, no math block from the `${...}` names); the `\|` cells show `||`. No image is linked.
H2 (5d1c302) search: the body's `grep` pattern with `git grep` over the same seven files: three hits, `previewWalk.ts:59`, `toolbar-navigation.acceptance.ts:150` and `:242`, as stated.
H3 (5d1c302) diff: `git diff 1b846272 HEAD` of `linkNavigation.ts` stops the click at the document; CHANGELOG gains two lines; the three requirement rows of Deliverables are in the diff.
H4 (5d1c302) facts: job times, `visual-3` times, two product fix tests, sampled breaks as `verify.md` C4, C6, C13; heavy run attempt 1 "Timed out waiting for the text editor to hold the keyboard" (`CR/work/ci-52219585823.log` line 146); run 52210988539 is at 9ddaf84 (`gh api .../actions/runs/52210988539`).
H5 (5d1c302) Review box: `log CR-708`: "r3 approved at 9ddaf84, committed as 5d1c302". Local gates box: `CR/work/coder/r3.md` (second run, all 18 steps).
H6 (5d1c302) gaps and ticket: the one UNVERIFIED claim is under Known gaps; `01-intent.md` has no `issue:` line; no `STALE` mark; PR head is 5d1c302, the head of `verify.md`.
H7 (5d1c302) owner's standing rules named in the body exist: `703-strs-walks-workspace/02-answers.md` ("Toujours corriger"), `710-strs-walks-myst/02-answers.md` ("Toujours l'exigence").

## Wording

Wording: title: "test: walk every preview use case from start to end" -> "test: walk every preview use case, and fix two preview bugs"
Wording: Summary: "This change adds, for each of the 28 paths of the 18 preview use cases, a test that walks it from start to end in a simulated host and one in real VS Code" -> "This change gives each of the 28 paths of the 18 preview use cases a test that walks it from start to end in a simulated host and one in real VS Code (27 new of each)"
Wording: Changes: "from a heavy run where the slowest group took 142 s and 98 s" -> "from a heavy run at `9ddaf84` where the slowest job took 142 s and its test step 98 s"
Wording: Changes: "" -> "Requirements: a new acceptance criterion on link clicks in the preview, and corrected verification notes of three theme requirements."
Wording: Changes: "" -> "Documentation: `CONTRIBUTING.md`, `docs/how-we-test.md` and the CI and requirements guidelines follow the new groups and limits."
Wording: Impacts: "no longer also handed to the webview's own opener." -> "no longer also handed to the webview's own opener, so in edit mode a plain click on it only edits its block."
Wording: Human decisions: "contradicted the product and the product behaviour was reasonable" -> "contradicted the product" (the recorded rule has no such condition)
Wording: Evidence, walk breaks: "" -> "Run on Windows on an earlier state of the branch; seven of these breaks were run again at `5d1c302`."
Wording: Evidence, walk times: "Time of each walk (Windows, local)" -> "Time of each walk (Windows, local, on an earlier state of the branch)"
Wording: Evidence, scenario table: "007 S4 (not in the 92)" -> "007 S4 (its earlier test did not check it)"
Wording: Evidence, scenario table, 027 S9: "assert.equal(harness.messages.at(-1)?.type, \"previewThemeModeChanged\");" -> "cycles preview theme modes and restores the saved selection"
Wording: Evidence, corrected markers: "(round 3)" -> ""
