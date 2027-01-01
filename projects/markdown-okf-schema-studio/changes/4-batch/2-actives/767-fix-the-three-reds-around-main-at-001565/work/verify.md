# CR-767 verification: VERIFIED

Head: 2b535795a588344595dff74c2e315463238c1be3
Shown: claim 1 (held press on a link) and claim 2 (linear-time check), by light local runs.
Red 3: UNVERIFIED (see "Claim 3"): not fixed, claimed only as a Known gap.
CI proof of the specification: UNVERIFIED (see "Claim 5"): not judged here, watched by the steering session.
open: Claim 3 and Claim 5 UNVERIFIED; no claim failed.

## Setup (all at 2b535795a588344595dff74c2e315463238c1be3)

- Head built in the worktree: `npm run compile` (exit 0), `npm run bundle` (exit 0). `git status --short` empty.
- Base 001565767ca8336217daabd95df227190f9cf1f1 (= origin/main = merge base): detached worktree `<wt>/out/verifier-base`, removed at the end.
  Only `test/page/linkEditModeClick.test.ts`, `test/page/runtimeHarness.ts` and `test/walks/preview.test.ts` were taken from the head. `src/` and `test/shared/` stayed those of the base.
  `npm run compile` passed. The full bundle cannot resolve Excalidraw fonts from a parent `node_modules`, so `verifier/build-preview.mjs` built `preview.js` (the only bundle the fix changes).
- No full suite, no real VS Code, no install, no CI re-run.

## Claim 1: a press held then released on a link, editor open, saves then navigates (SHA 2b535795a)

At the head, `node scripts/node-test.mjs verify-walks out/test/walks/preview.test.js` (the whole file: 29 tests, 29 pass, 0 fail), among them:

    pass  walk PREVIEW-015 S1: a link followed from an open editor keeps the text, and Back returns
    pass  walk PREVIEW-015 S1: a held press on a link opens it from an editor with typed text
    pass  walk PREVIEW-015 S1: a held press on a link opens it from an editor with unchanged text

The two held-press walks hold the button 150 ms with Ctrl, wait for the target page, and check that the typed text is in the document.

Without the fix (base tree, same walks, `--test-name-pattern=PREVIEW-015`): tests 3, pass 1, fail 2.

    fail  held press ... typed text       Timed out after 30000 ms waiting for the page to show "Otters swim in the mill race".
    fail  held press ... unchanged text   same message

This is the message of the CI failure of red 1.

Order (save before the link): at the head, `verify-page linkEditModeClick.test.js runtimeEditorFlush.test.js`: 62 pass, 0 fail,
with `CR 025: following a link right after typing posts the final save before the link`.
The walks themselves check both effects (page shown, text saved), not the order of the two messages.
The three new press tests (navigating link keeps focus; link value that edits its field left alone; table cell editor)
pass at the head and fail on the base: 27 tests, 24 pass, 3 fail.

## Claim 2: the linear-time check (SHA 2b535795a)

`node scripts/node-test.mjs verify-growth` on `core/readingGrowth`, `page/plantUmlTieCost`, `core/comments/plantUmlSourceCost` (both users of the helper): 52 tests, 52 pass, 0 fail. Among them:

    pass  a linear reading passes on a core it shares with others
    pass  a quadratic reading fails on a core it shares with others
    pass  one slowed timing of the quarter does not let a quadratic reading pass its step
    pass  CR 763 C16 (8 tests, including "many pages, JAR")

Independent probe, `node verifier/helper-probe.cjs <tree>`: simulated shared core, slices 4, 10, 20, 50 ms, 4 linear and 3 quadratic costs each.

| helper | linear readings accepted | quadratic readings refused |
|---|---|---|
| head | 16 of 16 | 12 of 12 |
| base | 8 of 16 (all refused at slices 20 and 50, e.g. "186 ms at size 32768, 16 ms at a quarter of it") | 12 of 12 |

So the old check refuses a linear reading on a shared core, the new one does not, and it still refuses quadratic ones.
The limit is unchanged in the diff (`MOST = 9`, compared as `full * 4 >= four quarter readings * 9`); no retry or skip added.
The CI runner itself was not reproduced: that its sample came from a shared core is an inference.

## Claim 3: red 3 (theme-zoom, reduced motion): UNVERIFIED, not fixed (SHA 2b535795a)

`git diff --stat 001565767..HEAD` (11 files) has no change to the rendering of the session or to the theme-zoom acceptance step.
The CHANGELOG line speaks of the link press only. PR 940 body as posted (`gh pr view 940`, head 2b535795a), "Known gaps":
"**UNVERIFIED:** a third red, in the reduced-motion theme-zoom acceptance step, is not fixed here." The PR's description was not otherwise judged.

## Claim 4: the diagnosis is in the CR folder (SHA 2b535795a)

`work/debugger/diagnosis.md` exists, with the three reds, their run and job ids (53169326633, 53169511123, 53169563544), a cause each and its proof level.
`evidence/` holds `red1-held-click.txt`, `red2-measure.txt`, `red3-swap-race.txt`. Red 3's occurrence in CI is stated there as UNVERIFIED.

## Claim 5: acceptance and static-windows-unit green in a heavy run: UNVERIFIED, not judged

Brief: runs 53187053505 (ordinary) and 53187061928 (heavy) are watched by the steering session. They were not read or waited for.

## Gate

`work/gates/check-2b535795a.log`: first line `check: format passed (0.3 s)`, last line `check: passed` (unit, security, requirements-lint among the steps).
`handoff CR-767`: head 2b53579, note `before first push at 2b53579: just check: pass`. The long gate box is unchecked there; none was run by this pass.
