# Verify CR-601 (PR 693)

Head: e3fcc3cf38f3fb865b2f50a15ef28d231120912c
Base (before): dd67399184eee52d369eb263d88be0e673d525b5 (origin/main; head contains it, 0 merge commits: `git merge-base --is-ancestor origin/main HEAD`, `git log --merges origin/main..HEAD` empty)

Evidence files: `work/verifier/evidence/` (named below). Throwaway scripts: `work/scratch/e1b/` and `work/scratch/e5-*.sh`.
Base for before: own detached worktree `v601b-base` at dd673991 (node_modules junction removed after the runs).
Machine: AMD Ryzen 7 7800X3D, 16 logical processors, 31 GB, Windows 11; VS Code 1.150.0. Load observed before each launch: see E5.

## Verdict: NOT VERIFIED

Failed claims: E5 (no gain), E1 (math pages not equal), PR description (stale SHA, UNVERIFIED markers kept, TBD in CHANGELOG).

## E1 same page: FAILED on math pages (judged at e3fcc3cf vs dd673991)

Command: `node --import ./scripts/register-myst-patches.mjs work/scratch/e1b/e1.cjs <docs> <out>` in each worktree (`buildPreviewWebviewHtml`, nonces normalised to NONCE, output dir normalised), then `work/scratch/e1b/cmp2.cjs` (bytes) and `cmp3.cjs` (token diff, parse5 round trip). Output: evidence `e1-compare.log`, `e1-math-diff.log`, `e1-sha256.txt`.

| document | result |
|---|---|
| sphinx-features/included-section.md | BYTE-EQUAL (9027) |
| sphinx-features/missing-input.md | BYTE-EQUAL (9404) |
| sphinx-features/feature-contract.md | DIFFERENT (base 17032, head 16963) |
| frontmatter + math document (docs/frontmatter.md) | DIFFERENT (base 13308, head 13239) |
| math document (docs/math.md) | DIFFERENT (base 19148, head 19079) |
| 500 kB mixed document of perfComplexDocument (500k mix) | BYTE-EQUAL (1567541) |
| 2 MB mixed document (2m mix, extra) | BYTE-EQUAL (6237925) |
| 500 kB mixed + 200 math paragraphs (500k math) | DIFFERENT (base 2589469, head 2589400) |

The difference is the same 20 tokens on every page that has math, all outside the content: base writes every empty attribute of the page shell as `attr=""` (the old math pass parsed and serialised the whole page), head writes it bare, for example `<style nonce="NONCE" data-sphinx-preview-accessibility="">` (base) against `<style nonce="NONCE" data-sphinx-preview-accessibility>` (head); same for `data-sphinx-preview-toolbar`, `-refresh`, `-edit-toggle`, `-export`, `-toolbar-collapse`, and so on. After removing `=""` the pages are identical, and `parse5.serialize(parse5.parse(page))` of base and head are equal (`e1-math-diff.log`: "equal after removing =\"\": true | parse5 parse+serialize equal: true"). So the pages are equivalent HTML, not equal text. The spec accepts "when every page is equal"; the PR body's known gap says "byte-identical ... not compared yet". Math pages are the known risk, and they are not byte-equal. Decision for the Driver: either accept the equivalence in the PR body (state it) or make the head write the same text.

## E2 same decisions (judged at e3fcc3cf)

`node scripts/node-test.mjs unit out/test/core/preview/contentPatch.test.js`: 22 tests, 22 pass, 0 fail (`head-contentPatch.log`). Includes "P-03: a plan of two described pages parses nothing, and a page without a description is parsed once", four "E2:" tests (described plan equals analysed plan for equal shells, mermaid, math, frontmatter, runtime context, content over the limit, look-alike start tags in attribute, comment, code fence, inline code, script/nonce in content, aligned floats on and off, status page, after reusePageNonce, setPageStatus and a properties table edit with 0 parse).
On the base: the same test file copied onto `v601b-base` does not compile (`tsc` exit 2: `replacePropertiesTableInPage`, `pageDescription`, `reusePageNonce`, `setPageStatus` and `PreviewWebviewResult.description` do not exist at dd673991): `base-with-head-tests-tsc.log`. The base worktree was restored after (git status empty).
Extra, my own check of the same decision (evidence `e3-parse-count.log`, script `count.cjs`): the patch content for the same pair of renders has the same length at base and head: 500k mix 2438093 chars both, 500k math 3608917 both, math.md 10738 both.

## E3 no second parse (judged at e3fcc3cf)

`node scripts/node-test.mjs unit out/test/host/lifeReq.requirements.test.js`: 63 tests, 63 pass (`head-lifeReq.requirements.log`), including "E3: a patched render parses its page once, the plan none, with and without math and after a frontmatter edit". On the base this test cannot compile (imports `src/core/preview/pageDescription`, no `description`), see `base-with-head-tests-tsc.log`.
Independent count (not the CR's counter): `count.cjs` wraps `parse5.parse` and `parseFragment` through `Module.prototype.require` and counts calls on inputs over 20000 chars during one keystroke render + build, then one `planContentPatch(loaded, new)`:

| document | base build parses | base plan parses | head build parses | head plan parses |
|---|---|---|---|---|
| math.md (small) | 0 (page under 20000 chars) | 2 | 0 | 0 |
| 500k mix | 1 (rewriteSphinxHtml) | 2 (analyze) | 1 (rewriteSphinxHtml) | 0 |
| 500k math | 2 (rewriteSphinxHtml, renderMathHtml) | 2 (analyze) | 1 (rewriteSphinxHtml) | 0 |

(The base plan count is 2 here because my script plans a loaded page the base never analysed; in a session the base remembers the shell of the page it analysed as new, so one parse.) In-process time, same documents, two runs (`inprocess-timing.log`): plan at base 189-191 ms (500k), 888-969 ms (2m), 286-288 ms (500k math); plan at head 2-3 ms, 10-11 ms, 6 ms. Build at base 384 ms/1730-1799/534-537; at head 382-390/1631-1657/478-492 ms.

## E4 both hosts

The in-memory host session test of E3 passes (above). `test/core/render/mathRenderer.test.ts`: 8 tests, 8 pass (`head-mathRenderer.log`). Web-host Chromium tests (`test/host-web/`, `test/page/runtimeContentPatch.test.ts`, `contentPatchInChromium`) are proved by CI at the head: `gh pr checks 693` at e3fcc3cf: checks, embed, report, security, static, static-windows, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope all pass, heavy jobs skipping on the PR run. Heavy run 48946148139 at headSha e3fcc3cf: conclusion success (integration 1-3, acceptance, perf, stress 1-2, visual 1-4, security, static, static-windows, embed all success).

## E5 the figure: FAILED (no gain)

Command, same arguments at base then head (`work/scratch/e5-run.sh`): `node out/test/integration/perfCampaign.js --document 500k,2m --journey live --launches 3` (journey "live" = keystroke in the source editor to the preview; built-in PlantUML engine, the campaign's default), then with `STUDIO_PERF_MATH=1`, `--document 500k --launches 3`. I ran the recipe's steps (`tsc`, `esbuild.mjs`, then the node command) rather than `just perf-campaign`, because the campaign has no math document: the math document is the 500k mix with 200 paragraphs (inline and display formula) appended, made by a throwaway patch of the build output `out/test/integration/perfComplex.js` (`work/scratch/e1b/patch-math.cjs`, applied identically in both worktrees; no source file touched). Page at rest before each edit and load wait are the campaign's own (`waited for a quiet machine`). The bundle of the head contains the new code (`grep` of `transformTree`/`typesetMathInTree`: 2 in head `out/bundle/extension.js`, 0 in base).

| document | before median (base dd673991) | after median (head e3fcc3cf) | before p95 | after p95 | samples (each) | accepted (after < before) |
|---|---|---|---|---|---|---|
| 500k mix | 874.6 ms | 877.3 ms | 1007.6 | 973.2 | 24 | NO (+2.7 ms) |
| 2m mix | 2791.7 ms | 2805.8 ms | 2888.6 | 3210.5 | 24 | NO (+14.1 ms) |
| 500k math | 1125.3 ms | 1099.1 ms | 1230.0 | 1250.0 | 24 | yes by 26.2 ms (2.3 %), within the spread of the two other documents |

Load before each launch (campaign's measure): base mixed 4, 3, 22, 12, 2, 2 %; head mixed 4, 2, 4, 18, 2, 13 %; base math 2, 2, 3 %; head math 3, 2, 2 %. One launch (base 500k-3) started at 22 %, over the 20 % the spec asks. Other agents ran on this machine; the load never stayed high (waits 21-51 s). Files: `summary-20261212-072224-dd673991.md` (base mixed), `summary-20261212-073241-e3fcc3cf.md` (head mixed), `summary-20261212-074230-dd673991.md` (base math), `summary-20261212-074659-e3fcc3cf.md` (head math), logs `e5-*.log`.
CPU profile, one 2 MB launch each (`--document 2m --journey live --launches 1 --profile`, 2 keystrokes, `summary-profile-*.md`, `e5-profile-*.log`): extension host hottest self time, base then head: `_callState` 608 / 547 ms, `advance` 522 / 456, `updateNodeSourceCodeLocation` 320 / 278, `_runParsingLoop` 150 / 137, `_stateAttributeName` 122 / 122, garbage collector 687 / 591. parse5 is still among the host's hottest functions at the head (the spec asks that it no longer be), and `updateNodeSourceCodeLocation` means parses with source locations still run in the host per keystroke.
Hypothesis, measured only in part: the campaign's documents have frontmatter (`document has frontmatter: true`), and the frontmatter refresh's `replacePropertiesTableHtml` parses the whole recorded page with source locations (out of scope in the spec, PERF-14): 434-526 ms per call on the 2 MB page at the head (`fm-refresh-timing.log`), the same order as the plan parse the CR removed (889-969 ms for two parses at base). It runs on the host thread about 300 ms after each keystroke. I did not prove this causes the flat figure.
Exact figures for the CHANGELOG, if the Driver keeps the line: PR 693; "500 kB: 874.6 ms before, 877.3 ms after; 2 MB: 2791.7 ms before, 2805.8 ms after" (n=24 each). These do not support the line "a keystroke ... is cheaper": it should not be published as a gain.

## Spec claims at the head (sections 1 to 5)

- 1. Builder returns the description from the sanitiser pass, no parse of the finished page: `git diff dd673991 HEAD -- src/session/webview.ts src/core/security/html-sanitizer.ts` (`SanitizedPageParts`, `transformTree`, `description` in `PreviewWebviewResult`); `count.cjs` shows 1 parse (rewriteSphinxHtml) and 0 in the plan at the head. PASS.
- 1. Shell key excludes content, aligned-float attribute, status region, runtime script text, nonces (`shellKeyOf` in `pageDescription.ts`, E2 tests pass). PASS.
- 1. First content container in document order, look-alikes never move it: E2 look-alike test passes at the head. PASS.
- 1. `setPreviewStatus`, `reuseNonce`, frontmatter refresh keep the description true (`setPageStatus`, `reusePageNonce`, `replacePropertiesTableInPage`; E2 and E3 tests pass in the in-memory host). In the real VS Code host the flat E5 figure and the remaining parse5 time are not explained; not proved either way.
- 2. `renderMathHtml` no longer parses the whole page: `grep -rn renderMathHtml src` gives nothing under `src/` (only a test helper `test/core/render/renderMathPage.ts`); `count.cjs` math case: 1 parse at head against 2 at base. PASS. The JAR engine parses are untouched (`git diff --stat` shows no change to `plantUmlRenderer.ts`). PASS.
- 3. Planner decides the same: E2 tests, same patch content lengths at base and head (E2 above). PASS. `extractMainContent` unchanged (diff). PASS. PlantUML deferred patch uses `pageForPlan` (`src/session/features/plantUml.ts` diff). PASS.
- 4. Requirements: LIFE-069 scenario (a) rewritten, files added to LIFE-069/071, THEME-043, TRUST-022 (`git diff dd673991 HEAD -- requirements/`), dated entry in `requirements/tiers/log.md`; `just requirements-lint` at the head: "main paths: 102 StRS checked, 695 SwRS citations, all valid", "use case diagrams: 100 StRS checked, all parse". PASS. Note for the log entry: it says a render parsed "up to three times (sanitiser, math, content security policy)"; at the base the content security policy injection is a string splice on the normal path (a parse only on the fallback `injectContentSecurityPolicyInTree`), the measured count is sanitiser plus math (`e3-parse-count.log`).
- 5. CHANGELOG line present under Unreleased but with `PR #TBD` and `TBD ms before, TBD ms after`: FAIL (placeholders; figures above).
- E6 gates: Driver's note "after rebase onto origin/main dd67399, head e3fcc3c: just check: pass" (`$CHANTIER log CR-601`, 07:17:22Z), cited, not run by me; CI at the head all pass (above). The long gate: none configured (`handoff` shows none; the Driver's call).

## Description of PR 693 as posted (`gh pr view 693 --json title,body`)

Renders (headings, mermaid block, details fold). Faults:
1. A stated fact is stale: "Local gates at `bccc889`" names a commit not in the head's history; `work/pr-body.md` already says `e3fcc3c` but the posted body was not updated.
2. Two `**UNVERIFIED:**` claims left (figures, page equality) and the gap lines "UNVERIFIED ... not measured yet / not compared yet": now measured (E1, E5 above) with the results above: the claim "the same page" is not met on math pages, "sooner" is not met.
3. "The writer sees the same preview, sooner." is not proved: E5 shows no gain on 500 kB and 2 MB.
4. Delivered change unmentioned: `scripts/visual-scope-paths.txt` gets `test/core/render/renderMathPage.ts`; the tests changed (`test/core/preview/contentPatch.test.ts`, `test/host/lifeReq.requirements.test.ts`, `test/core/render/*`, `test/build/bundleSplit.test.ts`, `test/visual/renderFixtures.ts`) are only named by the test plan line.
5. Review box unchecked, no approved pass at e3fcc3c in `$CHANTIER log` other than the carried r2 approval at e31303af (pre-rebase), fine while unchecked.

Wording: title: "perf: plan the preview patch without parsing the page again" -> keep
Wording: Test plan: "Local gates at `bccc889`: `just check` pass (a first run failed one unrelated screenshot test of the requirements viewer; the rerun passed)" -> "Local gates at `e3fcc3c`: `just check` pass (at the previous head `bccc889` a first run failed one unrelated screenshot test of the requirements viewer; the rerun passed)"
Wording: Summary: "**UNVERIFIED:** the figures (E5) and the page equality with the previous builder (E1) are not measured yet." -> "" (remove, and state the measured results; "E5" and "E1" are undefined terms in the body)
Wording: Known gaps: "**UNVERIFIED:** the keystroke figures (before and after) are not measured yet." -> "The keystroke median is not lower: 874.6 ms before and 877.3 ms after at 500 kB, 2791.7 ms before and 2805.8 ms after at 2 MB (24 samples each, base dd67399, head e3fcc3c)."
Wording: Known gaps: "**UNVERIFIED:** the page built is byte-identical to the previous one on the fixtures; this is not compared yet." -> "A page with math differs from the previous page by empty attributes written bare instead of `=\"\"`; parsed, the two pages are equal."
Wording: Known gaps: "The math head assets are built by hand to match the previous parser output; the equality check must confirm it (**UNVERIFIED** above)." -> "The math head assets are built by hand; the comparison above shows only the empty-attribute difference."
Wording: Changes: "" -> "- `scripts/visual-scope-paths.txt`: lists the test helper of the math renderer.\n- tests: `test/core/preview/contentPatch.test.ts`, `test/host/lifeReq.requirements.test.ts`, `test/core/render/mathRenderer.test.ts`."
Wording: Internal references: "CR-601, batch-14." -> keep (allowed place)

## Background tasks and leftovers

All background tasks of mine ended (campaign scripts exit 0, `ALL DONE` / `PROFILE DONE` in `e5-progress.log`; no VS Code or Electron process left: count 0). Leftover for the Driver: the detached worktree `C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/v601b-base` at dd673991 (mine; the previous attempt's `v601-base` at e31303af is not mine). `out/` of both worktrees was rebuilt, and `out/test/integration/perfComplex.js` of both holds the throwaway math patch (build output, ignored by git; `git status` of the head worktree is clean).

NOT VERIFIED
