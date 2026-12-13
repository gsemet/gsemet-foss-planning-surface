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
7. Second pass at f117d09. `gh run view 49003770071` (workflow_dispatch, heavy=true): integration (1), (2), (3), perf, stress (1) and (2), acceptance, static, static-windows, security, embed, viewer-graph, visual x4, report, gallery, checks: all success (integration (1) rerun green; toc-loop, release-check, tag-release, pages, release skipped as on any branch). `gh pr checks 697`: checks, static, static-windows, security, visual x4, embed, viewer-graph, visual-scope, report pass; the rest skipping. Head on the forge: f117d09feac0ac52038e14faec3e2526b6c57521 (`gh pr view 697` headRefOid).
8. PR body as posted (`gh pr view 697`) against the diff (git diff --stat origin/main...HEAD, 28 files): deliverables, changes list, tests, glossary, requirements, REVIEW-223, changelog, package.json and test_workflows.py match; the previous Wording lines on the figure (3,973), the test-plan figure (1,628 of 1,628) and "they fail on the previous code" are applied; boxes checked have proof (claims 1-7; Review: notes `r3 approved at 834162f, committed as f117d09`). The `**UNVERIFIED:**` perf-campaign gap is declared in Known gaps. No STALE mark. Internal references sit in the folded section only.
9. Not run by me: E5 (`just perf-campaign`), visual and real-input scenarios (CI), `just check` (Driver's pre-push note).

## Verdict

VERIFIED (second pass, f117d09: heavy run green, PR checks green, description matches the diff).

## Wording

Wording: Changelog (CHANGELOG.md line): "CR-604 keep-edit-mode-restyle-small-on-a-live-u" -> "(PR #697)" (left on purpose by the Driver: guideline format, no round left)
