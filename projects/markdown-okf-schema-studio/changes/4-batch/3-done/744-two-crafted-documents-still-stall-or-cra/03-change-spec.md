# Two crafted documents no longer stall or crash the preview

Destination: batch-16, before the 1.19.0 release. Base: `main` with CR-729 (pull request #877) merged, because this change builds on its depth cap (`capTreeDepth`, `MAX_TREE_DEPTH` in `src/core/render/mystNode.ts`).

## Goal

Opening either of these documents shows a page, in a time that grows with the size of the document:

- **Case 1, fences**: a heading after many unclosed note fences.
- **Case 2, emphasis**: a very large number of nested emphasis markers on one line.

Today, case 1 holds the preview for minutes and then fails, and case 2 fails with a stack overflow. Every other document keeps its page and its warnings.

## Decisions

From `02-answers.md` (the owner, 2026-12-29):

- **D1**: both cases are fixed, in batch-16, before the 1.19.0 release.
- **D2**: public text names the two cases only: no input, no size, no reproduction.
- **D3**: the private inputs stay in the local, untracked folder `Projets/.private-cr729-backup/`. A test that needs them does not publish a working reproduction of a case that stays open.

The solutions, the tests and the limits below are proposed by this specification. The Chief of Staff confirms them by accepting it.

## What D2 covers

D2 applies to everything that can be read publicly:

- this folder, with its `work/` notes, logs, evidence and verdicts;
- the branch: code comments, test names, test inputs and commit messages, including commits replaced later;
- the pull request, its comments and its CI logs;
- `CHANGELOG.md`, the requirements and the release notes.

Raw outputs, timings and scripts of the two cases go to the private folder. Public evidence gives the claim id, the commit and pass or fail. A failure message of a committed test must not print its input.

## What changes

The coder may choose another solution if the evidence holds.

### 1. Fences: `src/core/render/mystUnclosedFences.ts`

`splitUnclosedFences` parses the same text again and again, and recurses as it does so. Both must go:

- the total text parsed grows in proportion to the document, however many fences are left open;
- the depth of the call stack does not depend on the number of open fences;
- this holds for every fence kind the pass handles: backticks, colons and tildes, directives and plain code blocks, at the top level or inside a closed directive.

The result stays the one `SwRS-MDOKFSTUDIO-MYST-029` states: each opening line is shown as a code block with its `unclosed-fence` warning on its own line, and what follows renders as ordinary content. These opening lines are not nested in the page, so nothing is cut and no "nesting is too deep" marker appears.

One trap: CR-729 cuts each parsed tree at `MAX_TREE_DEPTH`. A solution that looks for the open fences in one parsed tree would lose those below the cut, and the heading with them.

### 2. Emphasis: the tree builder of `myst-parser`

The overflow happens inside the parser packages, before CR-729's cap can act. The tree is built without trouble, then several recursive walks read it. A private check showed that making the first walk (`unist-util-remove`) iterative only moves the failure to the next one (`liftChildren` in `myst-common`). So the tree is bounded before the first walk, instead of each walk being rewritten:

- a reviewed patch in `scripts/myst-patches.mjs` bounds the depth of the tree in `tokensToMyst` (`myst-parser` 1.8.1, `dist/tokensToMyst.js`), without recursion, before its first walk;
- both parse paths of `src/core/render/mystEngine.ts` go through this function, so one patch covers them, as well as the comment readers that call the parser directly (`src/core/comments/inFileSource.ts`, `shownCode.ts`);
- the bound is not lower than `MAX_TREE_DEPTH`, and a test keeps the two values consistent;
- like the other patches, it is applied in memory to the bundles and to the code Node runs, and it refuses another version or another content of the package.

The page is cut as for any nesting that is too deep: the visible marker below 256 levels and the diagnostic `truncated-depth` (scenario S7 of `SwRS-MDOKFSTUDIO-TRUST-009`).

## Tests

The committed tests prove the property without the documents. Each fails on the previous code.

- **Fences**, `test/core/render/renderReq.syntaxErrors.requirements.test.ts` or a new file beside it: count, without a clock, the text given to the parser by `splitUnclosedFences` for two small numbers of open fences. The count per line stays the same. The numbers are too small to slow anything.
- **Fences, result**: expected pages and warnings for a few open fences of mixed kinds, at the top level, inside a closed directive, after frontmatter and after a GitHub alert.
- **Emphasis**: give the patched function a deep tree or token list built in code, not a Markdown text, and check that it returns and that the depth is bounded. The test and its comments do not name the Markdown that leads there.
- **Patch**, `test/build/mystSourcePatches.test.ts`: the new patch is applied, and another version or content is refused.

The full-size documents run from the private folder only, by the coder and by the Verifier (C1 to C4). Question 1 asks when they may become committed tests.

## Requirements

- `SwRS-MDOKFSTUDIO-MYST-029`: a new boundary scenario: the work for unclosed fences grows in proportion to the document.
- `SwRS-MDOKFSTUDIO-TRUST-009`, S7: one row for inline formatting nested too deep, with no input and no number other than the 256 levels already stated.
- `SwRS-MDOKFSTUDIO-PREVIEW-011`: the new patch of `myst-parser`.

The `@implements_req` and `@tests_req` markers go with them, then `just requirements-update` and a dated entry in `requirements/tiers/log.md`. All of it under D2.

## Changelog and documentation

- `CHANGELOG.md`, "Unreleased": one `fix:` line that says two crafted documents that could hold or crash the preview now render. It names the two cases, with no figure.
- `CONTRIBUTING.md`, "Dependency overrides": the patch of `myst-parser`, described by what it does (it bounds the depth of the tree).
- The 1.19.0 release notes follow the same wording.

## Out of scope

- Other slow or overflowing inputs. One found during the work is reported to the Chief of Staff privately, not written here.
- Rewriting the recursive walks of the parser packages, or upgrading them.
- Changing the 256-level limit, its marker or `MAX_TREE_DEPTH`.
- `src/core/paste/htmlToMarkdown.ts`, which reads the clipboard and not a document.

## Evidence

"Base" is the `main` commit the branch is rebased on. C1 to C4 use the private inputs, on the main thread, and publish only pass or fail.

- **C1**: at the head under test, the private input of case 1 renders to the end without an error. Every opening line has its code block and its warning, the heading and the text after it are shown, and there is no nesting marker.
- **C2**: with the number of open fences of the C1 input doubled, the render takes at most 3 times longer. The same holds with the other fence kinds.
- **C3**: at the head under test, the private input of case 2 renders without an error, and the sanitized page holds the marker and the diagnostic `truncated-depth`.
- **C4**: with the C3 input doubled, the render still ends without an error and takes at most 3 times longer.
- **C5**: the readers of `src/core/comments/inFileSource.ts` answer on both private inputs without an error.
- **C6**: the HTML and the diagnostics equal those of the base on every `.md` file of the repository, and on a set of small documents that mix closed and unclosed fences.
- **C7**: the new committed tests pass at the head under test, and those of the two fixes fail on the code of the base.
- **C8**: the patch is present in every built bundle that holds the parser, and the build fails on another version or content of `myst-parser`.
- **C9**: the diff, every commit message pushed to the branch, the pull request and this folder hold no input, size or reproduction of the two cases.
- **C10**: `just check` passes on the rebased head, and the pull request's CI is green at the same commit.

## Questions for the Chief of Staff

1. **When may the full-size documents become committed tests?** The repository is public, so a test merged before 1.19.0 is published shows the reproduction while users still run the affected version. Recommendation: not in this pull request; add them in a later change, once 1.19.0 is published.
2. **For the owner: is a GitHub security advisory wanted for these two cases?** `SECURITY.md` promises one for a confirmed vulnerability. Its scope names running code, reading files and loading remote resources "in particular", and does not mention a preview that hangs. Recommendation: no advisory, the changelog line is enough.
3. **Who amends CR-716?** Its specification says no other change of batch-16 merges before 1.19.0, which D1 contradicts. CR-729 raised the same point.
