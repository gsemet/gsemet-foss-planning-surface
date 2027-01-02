# CR-658 verify: NOT VERIFIED (guideline text proven; PR description fails one check)

Head: fb10a8a48fc847b1f579840eb3e63ebe1488fdc0
Result: the guideline change meets the specification at this head (claims 1 to 6 below pass). The PR description at the forge fails one check.
Failed: PR description, "Test plan" line "Local gates": says `just check` ran every step "at `fb10a8a`", but the only Driver note is `before first push at 4d6b109`; the base moved after it (rebase onto 9f832223, which changed what `just check` runs). Patch-id of 4d6b109 and fb10a8a is identical (8ffc115d), so the proof can be carried, but the body must say so.
Wording: 2, below (claim 7).
open: the description fix only; no change to the diff is needed.

## 1. The diff touches one file only, no CHANGELOG line (head fb10a8a)

Command: `git diff --name-only HEAD~1 HEAD` and `gh pr view 766 --json files`
Output: `.agents/guidelines/release-process.guidelines.md` only (92 additions, 24 deletions); `git diff HEAD~1 HEAD --stat -- CHANGELOG.md` prints nothing. The body's changelog box says "No user-facing change".

## 2. The guideline holds each item of the specification (head fb10a8a)

Read whole at the head, compared with `03-change-spec.md`:
- Line 8: "The model of a release is 1.2.0; the model of a release-notes item is the 1.18.0 example in "Release notes"." Matches section 7.
- Feature shape (lines 277 to 290): plain title, three to four sentences in the specified order, at most two sentences of limits not counted, picture after the text, nothing under it except a Markdown example of a new syntax. Matches section 1.
- Fix, restore, breaking highlight (lines 291 to 296): two sentences, old then new, no word budget, heading keeps its kind's words, then the picture. Matches section 2.
- Length (lines 371 to 378): sentences for highlights, the 40-word budget gone (`grep -n "40"` finds none), 120/250 visible budget counted without highlights and the performance block, subtitle 16 and line 20 unchanged. Matches section 3.
- Performance (lines 307 to 315, Structure item 5 lines 360 to 364): one block, feature shape, table of at most five before/after rows with columns what you do, before, after; other figures merged; estimate said as estimate; method and extra figures in "Details", code named by version or date, never a commit hash; the `Known issue:` line keeps one sentence, figures in "Details" (line 303). Matches section 4.
- Identifier rule (lines 267 to 272): commit hash, requirement id and scenario number, error code, internal name, change request number; user sections named; "For contributors" exception with `studio_not_built`; user-visible names excepted. The setting rule (line 316) is unchanged. Matches section 5.
- Self-check (lines 412 to 432): eleven questions; 7 adds "all performance figures in one block of at most five rows" and reads "Length"; 8 adds "no internal identifier outside For contributors"; 11 is the new question, for highlights only. No other count of questions in the file (`grep -n "eleven\|ten questions\|nine"` finds none).
- `### Example: 1.18.0` (lines 434 to 464), last of "Release notes", before "Announcement thread": five rows, text below.

Text comparison (python, whitespace normalised):
- Owner comments: the seven comments of `intake/owner-review-752.md` (4989627817, 4989639750, 4989643070, 4989644532, 4989646589, 4989647383, 4989651197) each found in the intake file and in the guideline: `True True` seven times. The guideline names no comment id and no commit (`g.count('4989')` is 0; no "commit" in the example subsection). The CFM row joins title and text with the labels "Title:" and "Text:", as the specification says.
- Edge-grip text: the item of `docs/releases-notes/2026-12-18-v1.18.0/release-notes.md` at this head against the guideline's quoted block: identical (`True`); the only differences are the hard line wraps and the `<img>` tag shown in backticks inside the quote, as in the specification.
- The introduction of the example names no one who wrote the item ("as merged in 1.18.0"). Its parts line follows the specification's labelling.

## 3. No rule left contradicts the new shape (head fb10a8a)

Checked against section 7: line 8; "Writing" (every bullet, the Never-use list and the banned table); "Structure" items 3, 4 and 5; "Length"; "Images" (the before | after bullet says old behaviour first; the "highlight has no sentence" bullet is gone, `grep -n "no sentence"` finds only the missing-picture rule and the rejected code-block draft); "Self-check". `grep -n -i "two to four\|at most two\|two sentences"` finds only the new text. "Never use: 'Before:' or 'Now:' labels" stays and the example tells the old behaviour with "Previously,". No contradiction found.
Observation, not a fault: line 226, "brings to the user in a few highlights", is the old introduction of "Release notes"; with every feature getting its own highlight it reads loosely, but "above four highlights, the least important fixes move down" keeps it true. Not in section 7, so not required.

## 4. Dry run of self-check questions 3, 4, 5, 7, 8, 9, 11 (head fb10a8a)

Applied by me to the text of the "what not to write" items and to the example; `n/a` means the question does not apply to the item.

| Item | 3 tone | 4 Fixed: | 5 restore | 7 limits / one block | 8 consequence, banned, identifiers | 9 picture | 11 explainable |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CFM spec, one sentence | pass | n/a | n/a | fail: a feature highlight needs three to four sentences, it has one | fail: says what it shows, not what the user gains or does; no banned form, no identifier | n/a (not stated) | fail |
| Edge grips, first draft, one sentence | pass | n/a | n/a | fail: one sentence, no old behaviour | fail: no consequence, no old behaviour | n/a | fail |
| Fixed: code block, picture and no sentence | pass | pass: starts "Fixed:", but says nothing more | n/a | fail: a fix highlight is two sentences, it has none | fail: no consequence stated | n/a | fail |
| Two performance sections (CI job and test figures; campaign figures) | pass | n/a | n/a | fail: figures in two sections, not one block | fail: the CI job and test count is a mechanism, not a user consequence | n/a | fail: "do less work" does not tell what the user gains |
| Canvas, one line of the smaller changes | pass | n/a | n/a | fail: the line is about 24 words, over the 20-word limit | pass | n/a | n/a (question 11 is not asked of smaller changes); breaks "Writing"/"Structure": a feature must have its own highlight, it has a line |
| Edge grips as merged in 1.18.0 (the example) | pass: "You can now adjust it finely" fits a feature | n/a | n/a | pass: four sentences of text then one of limit, one picture | pass: consequence stated, no banned construction, no identifier (the file name of the picture is not one) | pass: alt text says what it shows, no sentence about a missing picture | pass |

The specification's expected outcomes hold: the CFM, edge-grip and code-block items fail question 11; the two performance sections fail question 7; the canvas line breaks the one-feature-one-highlight rule; the merged example passes all.

## 5. Guideline isolation test (head fb10a8a)

Command: `uv run --no-sync --group docs --group release --group requirements pytest test/build/test_guideline_isolation.py`
Output: `collected 9 items ... 9 passed in 0.08s`. `grep -n "Driver\|Inspector\|Coder\|Foreman\|Chief of Staff"` on the guideline finds nothing, so `test_no_project_rule_names_a_process_role` has nothing to fail on.

## 6. Preflight through CI (head fb10a8a)

Command: `gh pr checks 766`
Output: `checks pass`, `static pass (8m5s)`, `static-windows pass (11m7s)`, `security pass (3m29s)`, `embed pass`, `viewer-graph pass`, `visual-scope pass`; the heavy jobs are skipped on a pull request, as the project's rules say. The Driver's note `before first push at 4d6b109: just check: pass except 10 test_copilot_plugin_publish.py tests (Windows shim, unrelated)` is a proof at 4d6b109 only.

## 7. The PR description as posted at the forge (head fb10a8a)

Command: `gh pr view 766 --json title,body,isDraft,files,headRefOid,baseRefName`. Head at the forge is fb10a8a; it is a draft; base is the CR-657 branch.
- Renders: sections Summary, Deliverables, Blast radius, Known gaps, a folded Details, Internal references; no image. Pass.
- Matches the diff: every deliverable is in the diff; nothing in the diff is unmentioned. Pass.
- Fails: "Local gates: `just check` at `fb10a8a` ran every step": the Driver's log has the note at 4d6b109 only (`chantier log CR-658`). The base moved after it, to 9f832223 (CR-657 adds detect-secrets to `just check`), so the proof was not run at fb10a8a. `git show` patch-id of 4d6b109 and of fb10a8a are both `8ffc115d`: the change is the same, so the proof can be carried, but the line must say so.
- Review line: "approved at `fb10a8a` (carried from `4d6b109` over a clean rebase)": the log has `r1 approved at eece11d, committed as 4d6b109b` and the rebase and push to fb10a8a; the patch-ids are equal. Pass.
- "Verified" box unchecked: correct until this verdict is VERIFIED. No decision invented, no `issue:` line, no UNVERIFIED claim, no STALE mark.

Wording: Test plan: "- [x] Local gates: `just check` at `fb10a8a` ran every step; only `release-tests` failed, on 10 `test_copilot_plugin_publish.py` tests that stop on a Windows shim error of the local `gh` or `git` (not touched by this change); `test_guideline_isolation.py` passes" -> "- [x] Local gates: `just check` at `4d6b109` (the same change, carried to `fb10a8a` over a clean rebase) ran every step; only `release-tests` failed, on 10 `test_copilot_plugin_publish.py` tests that stop on a Windows shim error of the local `gh` or `git` (not touched by this change); `test_guideline_isolation.py` passes"
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green" (proof: `gh pr checks 766` at fb10a8a, claim 6)
