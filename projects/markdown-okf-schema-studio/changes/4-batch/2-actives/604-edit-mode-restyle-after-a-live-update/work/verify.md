# Verify CR-604

Head: f117d09feac0ac52038e14faec3e2526b6c57521

Base for before: d8633688 (parent of 834162f), a detached worktree with the head's new and changed test files copied in (removed after). Screenshots: none, no visual change claimed (E6 left to the visual jobs, green below).

## Claims

1. E1 fails on the base, passes at the head. SHA f117d09 and d8633688.
   - Command (both): `STUDIO_REQUIRE_CHROMIUM=1 node scripts/node-test.mjs x out/test/page/insertHoverInChromium.test.js out/test/page/commentRestyle.test.js`
   - Head: tests 7, pass 7, fail 0.
   - Base: tests 7, pass 5, fail 2: "the bar of the hovered block is shown by a mark the page sets..." (every step `marked [], not [n]`: no bar carries the mark; the opacity steps pass on the base, by design) and "a content patch of one paragraph ... edit mode on" (`0 !== 285`: every table handle is the same element).
2. Restyled counts, content patch of one paragraph, generated review document, Chromium. Same test, printed with `t.diagnostic`.
   - Edit mode on: base 1840 elements (4 passes, largest 1177), head 359 (4 passes, largest 154). Matches the PR (1,840 / 359).
   - Edit mode off: 3 on both. Matches.
   - Handles kept: base 0 of 285, head 285 of 285; bars 112 of 115 on both. Matches the PR.
   - Comment save, edit mode on: base 24, head 21 (REVIEW-223 text says the same).
3. Handles, bar rules, gutter tests. Command: `node scripts/node-test.mjs u out/test/page/runtimeTableHandlesKept.test.js out/test/page/runtimeTableRowMove.test.js out/test/core/preview/blockReq.requirements.test.js out/test/core/preview/previewStylesGutter.test.js out/test/core/preview/previewStylesRestyle.test.js`
   - Head: tests 71, pass 71, fail 0.
   - Base (new files copied): tests 71, pass 62, fail 9: the 4 bar-rule tests (mark selector missing, sibling combinator found, keyboard selection, T28) and the 5 handle tests of runtimeTableHandlesKept. runtimeTableRowMove passes on both (it is unchanged).
4. No built-stylesheet selector has `:hover` followed by `+` or `~`.
   - Command: node on `out/src/core/preview/previewStyles.js` `PREVIEW_THEME_CSS`, comments removed, regex `/:hover(?:\([^)]*\))?\s*[+~]/g`.
   - Head: 0 matches, 3 `data-sphinx-insert-hover` selectors. Base: 3 matches, 0 mark selectors.
   - `grep -rnE ':hover(\([^)]*\))?\s*[+~]' src sphinx`: one hit, a comment in src/page/features/insertHover.ts.
5. All page tests at the head: `STUDIO_REQUIRE_CHROMIUM=1 node scripts/node-test.mjs pg "out/test/page/*.test.js"`: tests 1628, pass 1628, fail 0, skipped 0.
6. Gates. `$CHANTIER handoff CR-604`: note `before first push at 834162f: just check: pass`; head f117d09 differs from 834162f by the changelog line only (commit f117d09f, docs). The project's rules name no long gate (the handoff shows none). `gh pr checks`/status rollup at f117d09: checks, static, static-windows, security, visual x4, embed, viewer-graph, report: success.
7. Heavy run 49003770071 at f117d09 (workflow_dispatch, heavy=true), completed with conclusion failure.
   - Success: acceptance, stress (1) and (2), perf, integration (2) and (3), static, static-windows, security, embed, viewer-graph, visual x4.
   - FAILED: `integration (1)`: `STEP failed: stock-coexistence (1631 ms): Open With of the delayed document left a ready preview active` (test/integration/stockCoexistence.test.ts:243, a 1 s vs 2 s render-delay race). `checks` and `report` fail as a consequence. Main's last push run (48999912338 at d863368) was green, so the red is not main's. The test does not touch the hover mark or the table handles and looks like a timing flake, but nothing at hand proves it: the spec's E6 asks the real-input scenarios to pass in the heavy run, and that run is red at this head. A rerun of the job at this head is needed.
8. PR body (`gh pr view 697`) against the diff: Summary, deliverables, changes list, tests, glossary, REVIEW-223 figures, changelog line and `package.json`/`test_workflows.py` additions all match the diff. The `**UNVERIFIED:**` perf-campaign gap (E5) is declared in Known gaps, not mine to run; the changelog line carries E4 figures only (spec asks E5 figures too: declared gap). Boxes all unchecked; Review not checked.
9. Not run by me: E5 (`just perf-campaign`), visual and real-input scenarios (CI), `just check` (Driver's pre-push note).

## Verdict

NOT VERIFIED: claim 7, the heavy run at the head is red on integration (1) and not shown unrelated.

## Wording

Wording: Summary: "Elements restyled by a content patch of one paragraph of the generated review document (3,983 elements)" -> "(3,973 elements)" (the content-patch diagnostic prints 3973; 3,983 is the comment-save case)
Wording: Changes: "(they fail on the previous code)" in Test plan names `previewStylesGutter.test.ts` and `commentRestyle.test.ts`: both fail on the base only in the cases changed (T28, the edit mode on patch case); say so or leave as is.
Wording: Test plan: "43 of 43 in the last run, 98 of 98 and 33 of 33 over the page test files in the first" -> "1,628 of 1,628 over the page test files at the head" (the only figure proven here)
Wording: Internal references: the changelog line holds "CR-604 keep-edit-mode-restyle-small-on-a-live-u" outside Internal references -> "(PR #697)" (the spec asked to name the CR and the PR; the branch-name fragment is cut mid-word)
