# CR-744 investigation (base 27cd6f626, CR-729 merged)
Smallest change: (1) a loop in `mystUnclosedFences.ts` that parses only up to the next open fence; (2) one `myst-parser` patch that bounds the tree in `tokensToMyst` at `MAX_TREE_DEPTH`.
Both specified solutions hold, under R1 to R4. Case 3 is the same defect as case 2: the same patch fixes it.
Risk R1: a parsed tree is not a list of the open fences.
Risk R2: definitions written after a later open fence.
Risk R3: C2 depends on which case 1 input is taken.
Risk R4: the `PREVIEW-011` sentence does not cover the new patch.
Risk R5: the private folders may be closed to other roles.
open: none for the user. One item is kept out of this public file (investigator's reply).

## Files and entry points

- `src/core/render/mystUnclosedFences.ts`: `visit` and `reparse` call each other once per open fence. `splitUnclosedFences` takes `context.parse`, so a test can count the text parsed.
- Its caller: the "unclosed fences" pass of `mystRenderer.ts`, on the tree of the first parse.
- `scripts/myst-patches.mjs`: add the entry, add `myst-parser` to `TARGET` and to the `onLoad` filter, fix the "five" of the header. The load hook needs nothing.
- `node_modules/myst-parser/dist/tokensToMyst.js` 1.8.1: the bound goes before `remove(tree, '_remove')`. The package exports only `dist/index.js`, so every bundle loads this file (C8).
- No change in `mystEngine.ts` (both parse paths reach the function, as specified), `mystNode.ts` or the comment readers.
- Tests: `test/build/mystSourcePatches.test.ts` (copy `myst-parser` in `scratchInstall`, add the refusals), plus new tests under `test/core/render/`.
- Requirements: `MYST-029` new boundary scenario, `TRUST-009` S7 new row, `PREVIEW-011` (R4), `requirements/tiers/log.md`. Then `CHANGELOG.md` and `CONTRIBUTING.md` "Dependency overrides".
- Context-tag pairing: not touched. CR-736 (in flight) shares only `CHANGELOG.md` and `log.md` with this list.

## Case 1: the splitter

Checked with a prototype built in memory (no file written):

- Scan the lines of the open fence's region once, from the end. A cut line is an opening line indented at most three spaces, with no closing line after it and a heading after it.
- Loop, no recursion between siblings: parse from the cursor to the next cut line. Accept when the piece ends with a fence node that starts on that line; keep what precedes it, add the raw opening and its warning.
- Else parse the rest of the region once, as today, take its first open fence, and go on from there.
- Recursion only goes down the tree, which is capped.

The specified property holds for the text given to the parser by the pass, at the places section 1 names. The indent condition matters: without it an indented code line is taken for a fence.

## Cases 2 and 3: the patch

- Both fail on the base after the tree is built, in the same walks (`liftChildren` of `myst-common`, then `unist-util-remove`).
- With the bound equal to `MAX_TREE_DEPTH`, same rule as `capTreeDepth`: both render, the sanitized page holds the marker and `truncated-depth`, doubled inputs pass (C3, C4 on a prototype).
- C5 holds with it: the five readers of `inFileSource.ts` answer on cases 1, 2 and 3. Several of them throw on the base.
- Case 1 needs this patch too: its first parse goes through the same walks. Do it first.
- Case 3 needs no row, code or test of its own: the `TRUST-009` S7 row of case 2 covers it.
- Test seam checked on the base: `tokensToMyst` with a token list built in code overflows. In the committed test, use a container token type unrelated to either case, so that the test names no Markdown (spec, "Tests"). Assert the depth of the result against `MAX_TREE_DEPTH`; that also keeps the two values consistent.

## Risks

- R1. Besides `MAX_TREE_DEPTH` (the spec's trap) and the new bound, the parser stops nesting directives on its own and turns the rest into an error node, without an error raised. No solution may collect open fences from one tree.
- R2. A piece parsed up to a cut line no longer sees footnote definitions written inside a later open fence; today it can. The random comparison with the base found a few such differences and no other. The coder either keeps them (for example by giving each piece those definitions) or records the difference; add one such document to the C6 set.
- R3. The first parse, before the pass, is the parser's own work: for small inputs of case 1 it grows faster than the document, and neither change touches it. The prototype met C2's limit on the larger private input, for the fence kinds tried (not all). Take that input for C1 and C2.
- R4. `PREVIEW-011` states parse time only, and S3 lists the patched versions. A depth bound needs its own clause there, and `myst-parser` 1.8.1 in S3.
- R5. The guard refused this role a write into the private folder. No probe script or raw output of this round is saved. Existing generators: `verifier/desc-gaps.cjs` (cases 1 and 2; the `render.cjs` it loads is not there) in the CR-729 folder, case C of `reproductions.mjs` (case 3) in the CR-736 folder.
- Values measured from the bound: none changes. `MAX_TREE_DEPTH` and the 256-level limit stay. The comment readers no longer read a marker below the cut; the page does not show it.

## Questions for the user

None.

## Evidence plan

- Kind: robustness and speed fix; the only visible change is that the documents now show a page.
- Before and after: C1 to C5 with the private inputs on the base and the head; C6 by comparing HTML and diagnostics; C7 the committed tests, which fail on the base; C8 by bundling. Publish claim id, commit and pass or fail only.
- Technique: unit tests and private Node scripts, on the main thread. No real VS Code window.
- Cannot be shown: no image, since it would show an input (D2); no timing or size.
