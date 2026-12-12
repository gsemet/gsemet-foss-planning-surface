# Diagnosis CR-601 (head e3fcc3cf): the planner still parses the page in the real host

## Cause (proved)

The loaded page's description is destroyed by `reusePageNonce` after every patched render, so the next
keystroke's `planContentPatch` gets a (described new page, undescribed loaded page) pair, which the
planner analyses with `analyze` (parse5 with source locations of the whole page: this is the
`updateNodeSourceCodeLocation`). One parse of the whole 2 MB page per keystroke remains, plus the
frontmatter refresh's parse.

Mechanism, in `src/core/preview/contentPatch.ts` and `src/core/preview/pageDescription.ts`:

1. `showPreview` (`rendering.ts` ~326) records `reusePageNonce(page, webview.nonce, previousNonce)`.
2. `reusePageNonce` computes the moved offsets and calls `redescribe(page, html, shift, contentChange)`.
3. `redescribe` checks `CONTEXT_CHECK` = 48 characters after `contentEnd` of the old text against the
   same range of the edited text (`sameAfter`). On a page with a diagram engine (mermaid, vega, drawio,
   plantuml: every campaign document, and any real document with a diagram) the 48 characters after the
   content are `</main><script type="module" nonce="hXGSLhc4EXuF...`: they hold the nonce, which
   `reusePageNonce` has just replaced. The two texts differ, `redescribe` returns undefined, the record has
   no description.
4. Next keystroke: `pageForPlan(previousPage)` is the text, `pageForPlan(page)` the description:
   "mixed pair: analyse both" (`planContentPatch`): the new page is parsed with locations, the loaded page
   is found in `rememberedShells` (no parse), except on the first keystroke after a reload (two parses).

The in-memory session test and E2 tests do not see it because their pages have no nonce within 48
characters after the content (no engine script, or equal nonces). The verifier's unit probe pages
(`docs/*.md`) likewise.

## Evidence

- Real host, instrumented copy of the head bundle (scratch, removed), 500 kB mix, journey live, 1 launch: every
  parse of a string over 20000 chars with its call stack: `evidence/debugger-real-host-parse-log-500k.jsonl`
  (`dt` in ms from the first line). Per keystroke, in order:
  1. `parse` 982 kB, no locations: sanitiser `rewriteSphinxHtml` (the one wanted parse; no locations).
  2. `parse` 2.18 MB with locations, stack `uR` (analyze) < `qv` (planContentPatch) < `showPreview`: the
     fallback (two such parses on the first keystroke: `rBe` then `uR`).
  3. `parse` 2.18 MB with locations, stack `eNe` < `dX` (replacePropertiesTableInPage) < `patchPropertiesTable`,
     about 250 ms after the keystroke (the frontmatter refresh, PERF-14, out of scope).
  Other `patchPropertiesTable` parses come from timers outside the keystroke (3 per cycle in the log, two
  more than the one after the key).
  So the page is parsed with locations once for the plan (should be 0) and once for the frontmatter
  refresh (out of scope), and the sanitiser once. The profile's `updateNodeSourceCodeLocation` = these two.
- Reproduction without VS Code, `work/debugger/nonce-probe2.cjs` (log `evidence/debugger-nonce-probe.log`),
  from the worktree: `node --import ./scripts/register-myst-patches.mjs <CR work>/debugger/nonce-probe2.cjs <empty scratch dir>`
  (generates the 500 kB mix, builds two pages with two nonces, same steps as `showPreview`):
  `plan 1 true parses 0`, then `after reusePageNonce described: false`, `48 chars after content: "</main><script type="module" nonce="nYa2...`,
  then the next plan: `CURRENT record described: false | parses by plan: 2`.
  The same probe with `docs/active-file-rendering.md` (no engine script): `after reusePageNonce described: true`.
- The same probe with the fix below applied in the probe only: `FIXED record described: true | plan patch: true | parses by plan: 0`.
- Why the figure did not move: at base, a keystroke had one `analyze` of the new page (loaded page
  remembered). At the head it still has the same one, because the description is lost at every patch. The
  head removed only the `renderMathHtml` pass (no math in the mix) and left the rest.

## Fix (smallest, `src/core/preview/contentPatch.ts`, `reusePageNonce`)

Do not validate by context: the description is true by construction (it was true of `page.html`, and only
the nonce text is replaced). Build it directly:

```ts
const start = reuseNonce(page.html.slice(0, description.contentStart), nonce, loadedNonce).length;
const end = html.length - reuseNonce(page.html.slice(description.contentEnd), nonce, loadedNonce).length;
return { html, description: { html, contentStart: start, contentEnd: end, key: description.key } };
```

(`key` ignores nonces; a nonce cannot straddle the content boundary.) Keep `redescribe`'s check for
`setPageStatus` (there the nonces are the same on both sides, so it passes) but see risk 2.

Tests to add (these fail at the head):
- unit: `reusePageNonce` on a built page whose 48 characters after the content hold a nonce (any page with an
  engine script after `</main>`, e.g. a document with a mermaid fence) keeps a description, with differing
  nonces of the same length; then `planContentPatch(record, nextDescribed)` makes 0 parses (`parsedPageCount`).
- session E3 test: use a document with a mermaid (or vega/drawio) block and frontmatter, so engine scripts
  follow the content, and assert 0 plan parses on the second AND third keystroke (the second keystroke is
  where the record was built by `reusePageNonce`); the current test stops at one patched render, which is
  why it passed.

## Risks and second causes to check after the fix

1. `redescribe` has the same fragility for any edit whose text within 48 characters of the content changes:
   `freshNonceRecord` (`pageDocument.ts`) also goes through `reusePageNonce`, so it is fixed with it.
   `redescribeAfterContentEdits` (frontmatter refresh) passes context only inside the content: not affected.
2. The frontmatter refresh `replacePropertiesTableEdits` parses the whole recorded page with locations once per
   refresh, 3 times per keystroke cycle in the log (one about 250 ms after the key, two from timers); about
   0.45 s each on 2 MB (verifier, `fm-refresh-timing.log`). Spec marks it out of scope (PERF-14), but after the
   fix it is the largest remaining parse5 cost and the keystroke journey will still show parse5 in the
   profile; the CR text "parse5 no longer among the hottest" cannot hold without it. The description
   makes it avoidable: with a true description the table's place is `contentStart` and the old section is
   found inside `describedContent` (a fragment parse of the content, or none when the markup is unchanged).
   Decision for the Driver: fix the first cause only and report honestly, or pull this in.
3. After the fix, re-run E5 (`just perf-campaign`, `--document 500k,2m --journey live`) and the profile; expect
   about `analyze` time off the host thread per keystroke (at base 189 ms at 500 kB, 889-969 ms for two parses
   at 2 MB in process, verifier `inprocess-timing.log`), not the whole 2.8 s: the render worker and the page's
   own cost remain (spec A3).

## Probe hygiene

Probes: `work/debugger/patch-bundle.cjs` (wraps parse5 `parse` and the fragment parser in a scratch copy of the
bundle), `nonce-probe.cjs`, `nonce-probe2.cjs`. The instrumented copy lived in `out/d` of the worktree (git
ignored build output) and in `work/scratch/dbg-host`; both removed, with their `node_modules` junctions
(`git status` of the worktree: clean). No project file changed, no fast gate needed (nothing to check).
