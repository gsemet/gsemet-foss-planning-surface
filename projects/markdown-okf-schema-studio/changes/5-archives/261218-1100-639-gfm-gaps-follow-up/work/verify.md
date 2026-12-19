# Verify CR-639 at fe343cdc (pass 1)

Result: NOT VERIFIED (the behaviour, the documents and the requirements are proven; the PR description is not)
Head: fe343cdc4bb3d590dd82c76ebda41074f5550f6c
Failed: PR description: the diff changes `CONTRIBUTING.md` (the strikethrough sentence of the patch list) and the body names no such change
Wording: 4, in this file (section "Description")
Everything else: VERIFIED at fe343cdc (claims 1 to 8 below); `open: none` for the behaviour
Not run by me: the test suite, the fast gate, lint, types (CI and Driver own them); I ran only the tests this CR adds or changes (the "way out" case)
Background tasks started: none. Detached base worktree created under work/scratch and removed (its `node_modules` junction removed first; the head's `node_modules` intact: 539 entries)

## 1. Render of the spec rows, through the Studio's render path (judged at fe343cdc)

Command (the compiled `renderMyst`, the same cached and stock parser paths as the tests; the script is `work/verifier/render-rows.mjs`):
`node --import ./scripts/register-myst-patches.mjs <work>/verifier/render-rows.mjs <worktree>` after `node node_modules/typescript/bin/tsc -p .`.
Full output: `work/verifier/evidence/after-head-render.txt`. No row printed "stock path differs" except the line `~~~x~~~`, an artefact of my probe: a line of `~~~x~~~` plus my appended "`{`" paragraph is a fence swallowing the rest, not the rule.

| Written | HTML at the head |
| --- | --- |
| `react@19.0.0-rc` | `<p>react@19.0.0-rc</p>` (text) |
| `pkg@1.x` | `<p>pkg@1.x</p>` (text) |
| `lodash@4.17.21` | `<p>lodash@4.17.21</p>` (text) |
| `ada@example.com` | `<a href="mailto:ada@example.com">` (link) |
| `pkg@v2.x` | `<a href="mailto:pkg@v2.x">` (link) |
| `ana@163.com` | text (the stated consequence) |
| bare `mailto:pkg@1.x`, `xmpp:pkg@1.x` | text |
| `xmpp:ana@example.com/laptop2` | `<a href="xmpp:ana@example.com/laptop2">` (link) |
| `[x](mailto:pkg@1.x)`, `<mailto:pkg@1.x>` | links (written links unchanged) |
| `5~10 and 20~30`, `a~b~c`, `H~2~O` | as written, no `del` |
| `5~10 and ~x~` | `5~10 and <del>x</del>` |
| `~x~`, `This ~x~ text`, `(~x~)`, `**~x~**`, `~*y*~` | struck (`<del>`) |
| `a~~b~~c` | `a<del>b</del>c` |
| `~x~~` | `~x~~` as written |
| `` `5~10 and ~x~` `` | `<code>5~10 and ~x~</code>` unchanged |
| `git@github.com:org/repo.git` | `<a href="mailto:git@github.com">git@github.com</a>:org/repo.git` (the changelog's visible change) |

## 2. Each Evidence test exists, passes at the head, and the behaviour ones fail on origin/main (judged at fe343cdc, base 3968e8c4)

Head: `node --import ./scripts/register-myst-patches.mjs --test --test-reporter=spec <13 compiled test files>`: 208 tests, pass 208, fail 0.
Output: `work/verifier/evidence/after-head-tests.txt`. The files: mystStrikethroughPatch, inFileAddresses, rawCopyTildes, bareAddresses,
bareUrlAutolink, disallowedHtml, strikethrough, cellInlineMarkdown, toggleStrikethrough, runtimePaletteActions, cfmSpecExamples,
gfmSpecExamples, writingSkill.

Before: detached worktree of `origin/main` (3968e8c4, no change of the CR in `src`, `scripts` or docs), the head's changed test files copied in,
the same command: 205 tests, pass 193, fail 12. Output: `work/verifier/evidence/before-base-tests.txt`. The failures, each for the stated reason:

| Evidence item | Fails on base | Reason in the output |
| --- | --- | --- |
| 1 addresses | `a version number after the @ ...`, `version numbers after the @ are text ...`, `the scanner refuses an address whose part after the @ starts with a digit` | `react@19.0.0-rc` linked as `mailto:` |
| 2 comments | `a comment on the words around a version number is placed as around plain text` | marker placed on the link of `react@19.0.0-rc` |
| 3 tildes | `strikethrough.test.ts` (glued, both paths), `rawCopyTildes`, `toggleStrikethrough`, `mystStrikethroughPatch.test.js` | `~0 and 20~30` instead of `0 and 20~30`; the patch test cannot load `gluedTilde` on base |
| 8 CFM | examples 9 and 11, and "every declared difference has an example" | "An example states the difference number 3, which is not in the table"; example 9 text lacks `react@19.0.0-rc or pkg@1.x` |

Items 4 to 7 (removed containers, outside a cell, alignments, Ctrl+E in a cell) pass on base too: the specification calls them "met in the code, not tested" and asks for tests, "no code change unless it fails". They exist and pass at the head:
- 4: `one of the nine tags inside a raw block removed with its content ...`, `... inside an SVG picture ...`, `... inside a raw table element that is removed ...`, `a raw embed element in a table cell ...` (disallowedHtml.test.ts).
- 5: `one of the nine tags directly in a raw table, outside any cell, shows its text above the table`.
- 6: `a table written inside one of the nine tags does not shift the alignment of the tables after it` (textarea, xmp, plaintext, script).
- 7: `T35: the inline code shortcut (Ctrl+E) ...` and `(Cmd+E) works in an open cell editor and stays out of the browser` (runtimePaletteActions.test.ts, lines 188 and 189 of the output): selects `foo` in "say foo now", sends `keydown` with `ctrlKey` or `metaKey` (platform `MacIntel`), asserts value "say `foo` now", `stopPropagation` called, `preventDefault` called, no commit message (cell stays open). Marker `@tests_req SwRS-MDOKFSTUDIO-TABLE-012#S3` present.

The 100 000-character case `a@1` is in the bound test (`the address scanner reads in linear time`, bareAddresses.test.ts diff), passing.

## 3. CFM page and examples (judged at fe343cdc)

`git diff origin/main...HEAD -- docs/cfm/0.1/index.md` read whole. At the head:
- "Where CFM 0.1 differs from GFM" (line 126 on) has three rows: addresses (`react@19.0.0-rc`, `pkg@1.x`, `lodash@4.17.21`), tildes (`5~10 and 20~30`), unclosed `<strong>`/`<em>`.
- Line 30 says "three differences"; line 132 holds both address refusals and the single-tilde exception.
- Line 51 no longer says scripts are removed: "removes the other elements and attributes, in particular event handlers. The nine tags that GFM disallows are shown as text, not removed." `grep -n -i "script\|removes\|removed"` finds no other sentence on scripts being removed in the raw HTML section (line 642 says scripts are removed from an SVG drawing, which is true and unrelated).
- Line 242 "web, e-mail, `mailto:` or `xmpp:` address".
- Examples 9 and 11 extended in place with the stated sentences; `0.1.json` examples 9 and 11 follow (one link; one `del` holding "x", the paragraph text), and example 14 moves to difference 2.
- `cfmSpecExamples` and `gfmSpecExamples` pass (claim 2); `git diff --stat origin/main...HEAD -- test/core/render/gfm-spec-examples` is empty: `deviations.json` unchanged.
- The version stays 0.1.

## 4. Changelog, skill, CONTRIBUTING, requirements (judged at fe343cdc)

- `CHANGELOG.md` "Unreleased" first entry corrected in place: names `react@19.0.0-rc` and `pkg@1.x` with `lodash@4.17.21` and says GitHub links the first two; the single-tilde sentence with `5~10 and 20~30`; "Three visible changes" with `git@github.com:org/repo.git` and "a code span keeps it as text".
- `skills/writing-for-markdown-okf-schema-studio/SKILL.md` GFM row carries both rules; `writingSkill` tests pass (claim 2).
- `CONTRIBUTING.md` line 153: the strikethrough patch sentence gets the glued-tilde exception (delivered, not named in the PR body: see "Description").
- Requirements: GFM-013 (S4 rows, S9 line, notes), GFM-014 (statement, S3 rows, files, notes), GFM-017 (two S5 rows), GFM-020 (new S3), PREVIEW-012 (two S7 rows), TABLE-012 (S3 retitled, E row, notes), `swrs/gfm/index.md`, and the dated entry `## 2026-12-18` in `requirements/tiers/log.md` naming answers 1 and 2 and the findings closed. `just requirements-lint` is a step of `just check`, which the `static` job runs: green at the head (claim 6).
- `StRS-MDOKFSTUDIO-GFM-003`: `git diff --name-only origin/main...HEAD | grep -i StRS` prints nothing: untouched. The log entry and the PR body "Known gaps" name its stale option line.
- Code: `src/core/render/disallowedHtml.ts` comment now states the observable rule (critic finding 2); the other source diffs match the specification sections 1 and 2 (`bareAddresses.ts` `domainEnd` returns -1 on an ASCII digit after the `@`; `gluedTilde.ts` shared by `rawCopyInline.ts`, `cellInlineMarkdown.ts`, `inlineEditActions.ts`; `STRIKE_PATCHED` in `myst-patches.mjs`; a drift test compares the patch with the module through the patched markdown-it, no dynamic code).
- Rebase identity: `git range-diff 44acb957..ceb7f547 3968e8c4..fe343cdc` shows both commits unchanged (`=`); the base move touches only `CONTRIBUTING.md` and `scripts/stryker.config.mjs`.

## 5. CI at the head (judged at fe343cdc)

`gh run view 50264693542 --json headSha,conclusion,attempt`: `fe343cdc4bb3d590dd82c76ebda41074f5550f6c success attempt 2` (one rerun of the failed `visual` job, an unrelated embed reload test, passed at d8a3dcf; the Driver's note and `work/ci-50264693542.log`).
`gh pr checks 741`: static, static-windows, security, embed, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope, report, checks: pass; the real-window jobs skipping (expected: nothing changes in the host). The head contains `origin/main` (`git merge-base --is-ancestor origin/main HEAD`, base 3968e8c4). The PR is a draft.
The Driver's notes: `before first push at d8a3dcf` (check and unit pass), `just security-scan pass at ceb7f54`; the CI `security` job passes at fe343cd.

## 6. Gates

No long gate is configured for this CR in the brief ("none in chantier.yaml"); the handback line stays with the Driver. Not run by me.

## Description (the posted body, `work/verifier/evidence/pr-body-posted.md`, identical to `work/pr-body.md`)

Checked: renders (sections, table, `<details>` with a blank line after the summary); Summary, Deliverables, Known gaps (GFM-003 stale line and the digit-domain consequence) and Autonomous decisions match the diff and decisions 1 to 8; "Review: approved at fe343cd (carried from ceb7f54)" has the Driver's note `r3 approved at d8a3dcf, committed as ceb7f547`, and `range-diff` proves the same patches; Internal references only in their section.
Failed: "a delivered change unmentioned": `CONTRIBUTING.md` (one sentence) is in the diff and absent from "Changes".
Wording only, not a verdict cause: the unchecked "CI green at fe343cd" box (CI is green, claim 5), the carried gates with no earlier SHA, and the "they fail on the previous code" box text. The verdict rests on the unmentioned `CONTRIBUTING.md` change.

Wording: Changes: "- `docs/cfm/0.1/index.md`, `CHANGELOG.md`, the writing skill and the requirements." -> "- `docs/cfm/0.1/index.md`, `CHANGELOG.md`, `CONTRIBUTING.md` (the strikethrough patch sentence), the writing skill and the requirements."
Wording: Test plan: "- [ ] CI green at `fe343cd`" -> "- [x] CI green at `fe343cd` (the `visual` job passed on one rerun of an unrelated embed reload test)"
Wording: Test plan: "Local gates at `fe343cd` (carried from the same changes before a rebase onto a docs-only commit)" -> "Local gates at `fe343cd` (carried from `ceb7f54` and `d8a3dcf`: the rebase onto a docs-only commit left the change unchanged)"
Wording: Test plan: "New or changed tests (they fail on the previous code)" -> "New or changed tests (the behaviour tests fail on the previous code; the tests-only ones pass on it, by design)"
