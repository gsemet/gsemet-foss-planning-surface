# Verify CR-601 (PR 693)

Head: 8b9e5f7a4d44874a72696f78980bf9c7cdb9c477

Short pass at 8b9e5f7a (changelog-only commit above 6d6a8df3): proof in `work/verify-short.md`. Every claim below is judged at 6d6a8df34dfc5a1561a56c4020134d1d48651783 and carried from 6d6a8df: `git diff 6d6a8df 8b9e5f7 --stat` shows CHANGELOG.md alone (1 line), so no code, test or measured page changed.
Base (before): dd67399184eee52d369eb263d88be0e673d525b5 (origin/main; head contains it). The previous verdict (NOT VERIFIED at e3fcc3cf) is kept whole in `work/verifier/verify-e3fcc3cf.md`. This pass redoes what the move e3fcc3cf..6d6a8df3 (one commit, `reusePageNonce` keeps the page description, `contextWindow` in `pageDescription.ts`) can change.

Machine: AMD Ryzen 7 7800X3D, 16 logical processors, 31 GB, Windows 11; VS Code 1.150.0. Evidence: `work/verifier/evidence/`; throwaway scripts: `work/scratch/e5-head2.sh`, `e1b/`, `sumlog.cjs`, `prof.cjs`.

## E5 the figure (judged at 6d6a8df3): PASS

Command (`work/scratch/e5-head2.sh`, same arguments as before, built at head with `npm run compile`, `npm run bundle`, then the throwaway math patch of the build output):
`node out/test/integration/perfCampaign.js --document 500k,2m --journey live --launches 3` (built-in engine), `STUDIO_PERF_MATH=1 ... --document 500k --journey live --launches 3`, then `--document 2m --journey live --launches 1 --profile`.
The base was NOT rerun: before = my previous base figures (dd673991, same machine, same day, a few hours earlier; v601b-base untouched). Load: before launches (campaign's measure) at head: mixed 25, 3, 3, 20, 5, 3 %; math 6, 3, 6 %; profile 3 %; the previous base runs had 4, 3, 22, 12, 2, 2 % and 2, 2, 3 %: comparable, never high for long (waits 21-31 s). Other agents ran on the machine.

| document | before median (base) | after median (head 6d6a8df3) | before p95 | after p95 | samples (each) | after < before |
|---|---|---|---|---|---|---|
| 500 kB mix | 874.6 ms | 799.8 ms (-74.8, -8.6 %) | 1007.6 | 838.8 | 24 | yes |
| 2 MB mix | 2791.7 ms | 2572.3 ms (-219.4, -7.9 %) | 2888.6 | 2842.2 | 24 | yes |
| 500 kB + math | 1125.3 ms | 970.7 ms (-154.6, -13.7 %) | 1230.0 | 1050.3 | 24 | yes |

Files: `summary-r2-mixed-6d6a8df3.md`, `summary-r2-math-6d6a8df3.md`, logs `e5r2-mixed-6d6a8df3.log`, `e5r2-math-6d6a8df3.log`. (Previous head e3fcc3cf was 877.3 / 2805.8 / 1099.1 ms.) The campaign's 24 samples per document are 8 per launch; all patches were content patches, no reload during a key.

CPU profile, one 2 MB launch at head (`summary-r2-profile-6d6a8df3.md`, `e5r2-profile-hotspots-6d6a8df3.txt`; its 2 keystrokes 2641 and 2689 ms): host profiled 5106 ms. Host self time, hottest first: garbage collector 477, `_callState` 459, `writeChannelMessage` 414, `advance` 370, `writeUtf8String` 245, `rLe` 216, `updateNodeSourceCodeLocation` 213, `post` (inspector) 186, `_leaveAttrName` 156, `_runParsingLoop` 108, `_flushRun` 103, `_extendRun` 94. parse5 is still among the hottest functions: the parse5 functions in the list (`_callState`, `advance`, `updateNodeSourceCodeLocation`, `_leaveAttrName`, `_runParsingLoop`, `_flushRun`, `_extendRun`) add up to 1503 ms, 29 % of the host's profiled time (base, same list of five hottest: `_callState` 608, `advance` 522, `updateNodeSourceCodeLocation` 320, `_runParsingLoop` 150 plus `_stateAttributeName` 122; e3fcc3cf 547, 456, 278, 137, 122; head now 459, 370, 213, 108). The spec's "parse5 no longer among the hottest" is therefore NOT met; the cause is the frontmatter refresh (out of scope, PERF-14), shown next. Split of what remains (profile, host only; the render worker is another process and is not in this profile): host parse5 about 29 %, GC 9 %, message serialisation to the worker/inspector (`writeChannelMessage`, `writeUtf8String`, `post`) about 17 %, the rest host page build; page (renderer, 2503 ms profiled): the page's own patch (`index.html` anonymous 687, `replace` 241, layout calls getBoundingClientRect 153).

Count of whole-page parses per keystroke in the real host (instrumented copy of the head bundle, scratch only: `work/debugger/patch-bundle.cjs` applied to `out/bundle/extension.js` for one run, restored byte-equal after, `cmp` ok; 500 kB mix, journey live, 1 launch; the instrumented run's median 800.2 ms equals the plain run's 799.8): `e5r2-host-parse-log-500k.jsonl`, summarised by `sumlog.cjs`: 38 parses of over 20000 chars in the run: 10 without locations (982 kB, `rewriteSphinxHtml` of the sanitiser, one per render: wanted) and 28 with source locations (2.15 MB, all with the stack `tNe < fX < Tv.patchPropertiesTable`: the frontmatter refresh of the recorded page, about 3 per render cycle, one about 0.2 s after the key and two from timers a few seconds later). Zero parses come from `analyze` / `planContentPatch` (no `uR`/`qv` stack as at e3fcc3cf): the cause the debugger found is fixed in the real host. Remaining parse per keystroke on the path: sanitiser once (wanted) plus the frontmatter refresh once after the key (out of scope).

Exact figures for the CHANGELOG line: PR #693; "500 kB: 874.6 ms before, 799.8 ms after; 2 MB: 2791.7 ms before, 2572.3 ms after" (medians, 24 samples each; with math at 500 kB: 1125.3 ms before, 970.7 ms after). The CHANGELOG at the head still has `PR #TBD` and `TBD ms before, TBD ms after` (`grep -n TBD CHANGELOG.md`, line 5); and its text "the plan of an update no longer parses either page" is true; "the preview page is parsed once per render instead of three times" holds for the sanitiser path (measured earlier, E3 of the previous file).

## E2 same decisions (judged at 6d6a8df3): PASS

`node scripts/node-test.mjs unit out/test/core/preview/contentPatch.test.js`: 23 tests, 23 pass (`r2-head-contentPatch.log`), including the new "R3: a nonce reuse keeps the description of a page whose engine script follows the content" and "E2: a description stays true after a nonce reuse, a status change and a properties table edit".

## E3 no second parse (judged at 6d6a8df3): PASS

`node scripts/node-test.mjs unit out/test/host/lifeReq.requirements.test.js`: 65 tests, 65 pass (`r2-head-lifeReq.log`), including "R3: with a mermaid diagram after a first patch the next keystrokes parse once each and the plan none" and "R3: with math after a first patch ...". The real-host count above agrees.

## E4 both hosts (judged at 6d6a8df3): PASS

`test/core/render/mathRenderer.test.ts`: 8 tests, 8 pass (`r2-head-math.log`). Web-host and page tests proved by CI at the head: `gh pr checks 693` at 6d6a8df3: checks, embed, report, security, static, static-windows, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope all pass (heavy jobs skipping on the PR run). Heavy run 48952827953 at headSha 6d6a8df3 (`gh run view`): integration (1-3), acceptance, perf, stress (1-2), visual 1-4, security, static, static-windows, embed all success when I read it; its `report` job was still in progress (not a check of the CR's content).

## E1 same page (judged at 6d6a8df3): PASS with the reported equivalence

Same command and scripts as before (`e1.cjs`, `cmp2.cjs`; output `r2-e1-compare.log`): 500k-mix BYTE-EQUAL (1567541), 2m-mix BYTE-EQUAL (6237925), included-section and missing-input BYTE-EQUAL; the pages with math (math.md, frontmatter.md, feature-contract.md, 500k-math) differ from the base by the same 69 characters, the empty attributes written bare instead of `attr=""` (previous file: parse5-equal, `e1-math-diff.log`). The move changes only the description, not the text: the sizes and first-diff offsets are the same as at e3fcc3cf.

## Other claims

Carried from e3fcc3cf (the move touches only `contentPatch.ts` and `pageDescription.ts` and their tests): spec sections 1 to 4 (builder returns the description, shell key, first content container, math in the tree, planner decides the same, requirements LIFE-069 and lint). Section 5: CHANGELOG still has the placeholders (above): FAIL until the Driver fills them.
Gates: Driver's notes in `$CHANTIER log CR-601`: "r3 approved at e3fcc3cf, committed as 6d6a8df; just check pass on the same tree (coder)"; CI at the head above. `$CHANTIER handoff CR-601`: long gate unchecked, none configured in chantier.yaml (the Driver's call, `--no-gate`).

## Description of PR 693 (posted body read; the Driver finalises it)

It renders. It matches the diff in what it delivers (the nonce reuse keeps the description is within "Status changes, nonce reuse and the frontmatter refresh ... keep the description true"). Still to change before ready, given the figures above: the stale `bccc889` (the body says `bccc889` where the file says `e3fcc3c`; now `6d6a8df`), the three `**UNVERIFIED:**` lines, the CHANGELOG TBDs, "(E5)", "(E1)".
Wording: Test plan: "Local gates at `bccc889`: `just check` pass (a first run failed one unrelated screenshot test of the requirements viewer; the rerun passed)" -> "Local gates at `6d6a8df`: `just check` pass"
Wording: Summary: "**UNVERIFIED:** the figures (E5) and the page equality with the previous builder (E1) are not measured yet." -> "A keystroke's median in the performance campaign goes from 874.6 ms to 799.8 ms (500 kB) and from 2791.7 ms to 2572.3 ms (2 MB), 24 samples each."
Wording: Known gaps: "**UNVERIFIED:** the keystroke figures (before and after) are not measured yet." -> "The page after the change still shows parse5 among the hottest functions of the host: the frontmatter refresh parses the whole recorded page about three times per render cycle (29 % of the host's profiled time at 2 MB)."
Wording: Known gaps: "**UNVERIFIED:** the page built is byte-identical to the previous one on the fixtures; this is not compared yet." -> "A page with math differs from the previous page only by empty attributes written bare instead of `=\"\"`; parsed, the two pages are equal. Pages without math are byte-equal."
Wording: Known gaps: "The math head assets are built by hand to match the previous parser output; the equality check must confirm it (**UNVERIFIED** above)." -> "The math head assets are built by hand; the comparison above shows only the empty-attribute difference."
Wording: Summary: "A profile of the host shows it spending its time parsing the whole page with parse5 several times" -> keep, it is now partly remaining (see known gaps)
Wording: Changes: "" -> "- `scripts/visual-scope-paths.txt`: lists the test helper of the math renderer.\n- tests: `test/core/preview/contentPatch.test.ts`, `test/host/lifeReq.requirements.test.ts`, `test/core/render/mathRenderer.test.ts`."
Wording: Test plan: "[ ] Changelog: one line under `## Unreleased` (figures to fill in once measured)" -> "[ ] Changelog: one line under `## Unreleased`, with the figures above"
Wording: CHANGELOG line: "PR #TBD; figures to fill in from the before/after measure: TBD ms before, TBD ms after" -> "PR #693; 500 kB: 874.6 ms before, 799.8 ms after; 2 MB: 2791.7 ms before, 2572.3 ms after"

## Background tasks and leftovers

All mine ended (the campaign script exit 0 with `R2 DONE` in `e5-progress.log`; the instrumented run exit 0; waiting loops ended). The bundle of the head worktree was restored byte-equal. Leftover for the Driver: detached worktree `C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/v601b-base` at dd673991 (mine, kept as asked); `out/test/integration/perfComplex.js` of both worktrees holds the throwaway math patch (build output, git-ignored).

Not met, reported: the spec's "parse5 no longer among the hottest" (frontmatter refresh, out of scope); the gain is about 8 to 14 %, not the removal of a whole parse's time.

VERIFIED
