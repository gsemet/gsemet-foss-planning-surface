# The HTML writer no longer crashes on context tags

Code read and run at `main` `ea11446b2`, and at `c83b8613`, the base on which CR-736 saw the crash.

This folder is public. This specification gives names only: no input, no size, no reproduction. They
are in the maintainer's private folder for CR-736, in `reproductions.mjs`, under the letters used below.

## Goal

A document with context tags shows its preview. It never fails because the HTML writer throws.

## What happens today

No input was saved when the crash was seen. A search found two crashes in the HTML writer
(`createFastMystToHtml`, `src/core/render/fastMystToHtml.ts`).

| Crash | At `c83b8613` | At `main` `ea11446b2` | Depends on context tags |
| --- | --- | --- | --- |
| A (inputs `A`, `A2`) | crashes | renders | yes |
| B (inputs `B`, `B2`) | crashes | crashes | no, but also happens between them |

- **Crash A** is most likely the one CR-736's Coder saw: it needs context tags, it ends in the HTML
  writer, and `c83b8613` has it. This is an inference, as the original input is lost.
  CR-729 (commit `363ad3455`) already fixed it on `main`, with the limit in `groupContextTagChildren`
  (`src/core/render/mystContextTags.ts`) and the pass "context tag depth" (`capTreeDepth`) in
  `TREE_PASSES` (`src/core/render/mystRenderer.ts`). With both removed in memory, `main` crashes again.
  No context tag case in `test/security/renderDepth.test.ts` or
  `test/core/render/contextTagDepth.test.ts` guards this.
- **Crash B** is open on `main`. `expandWikiLinks` (`src/core/render/mystInlineTransforms.ts`) leaves
  some nodes in a state the HTML writer cannot read. `autolinkBareUrls`, in the same file, has the
  guard that `expandWikiLinks` lacks.

## What changes

### 1. Crash A stays fixed

- `test/core/render/contextTagDepth.test.ts`: tests that render inputs `A` and `A2` through
  `renderMyst`, marked `@tests_req SwRS-MDOKFSTUDIO-MYST-005#S8`.
- `requirements/tiers/swrs/myst/SwRS-MDOKFSTUDIO-MYST-005.md`: S8 also covers this case, with its
  verification note.
- No change in `src/` for crash A.

### 2. Crash B is fixed (only if question 2 is answered yes)

- `expandWikiLinks` returns early on a node without children, as `autolinkBareUrls` does. A trial of this
  guard, in memory at `ea11446b2`, rendered inputs `B` and `B2`.
- `test/core/render/mystFeatures.test.ts`: a test that renders both inputs, marked
  `@tests_req SwRS-MDOKFSTUDIO-PREVIEW-004`.
- `requirements/tiers/swrs/preview/SwRS-MDOKFSTUDIO-PREVIEW-004.md`: a scenario for this case.
- `CHANGELOG.md`, `## Unreleased`: one `fix:` line.

### 3. Both parts

- A dated entry in `requirements/tiers/log.md`, then `just requirements-update`.
- No rendered syntax changes: the writing skill and `docs/cfm/` stay as they are.
- CR-736 changes `mystContextTags.ts` too and is not on `main` yet. If it merges first, rebase on it and
  run the evidence again.

## Decisions applied

The CR has no `01-intent.md` and no `02-answers.md`. The only decisions are those of the request and of
the order to write this specification:

- Names only in this folder; inputs stay in the private folder.
- The input was not saved, so it was searched for again: done, see above.

## Out of scope

- The limits CR-729 chose, and what the page shows beyond them.
- Crashes in the Markdown parser, before the HTML writer runs.
- The behaviour of context tags that CR-736 changes.

## Evidence

- **C1**: the tests of part 1 pass on the head. They fail when the limit in `groupContextTagChildren` and
  the pass "context tag depth" are both removed; the change is then undone.
- **C2**: if part 2 is in, its test fails on `ea11446b2` and passes on the head, and the wiki links of
  the same document are still links.
- **C3**: the existing tests of `test/core/render/` and `test/security/` pass with no assertion changed.
- **C4**: `just requirements-lint` passes, and `just requirements-update` leaves nothing to commit.
- **C5**: no file of this CR's folder holds an input, a size or a reproduction.
- **C6**: `just check` passes on the rebased head, then `just preflight` passes or the pull request CI is
  green at the same commit.

## Questions for the Chief of Staff

1. **Is the CR grilled enough?** It has no intent and no answers file. Are the decisions above complete?
2. **Is crash B in this CR?** Proposed: yes. It is the only one still open on `main`, and the guard is one
   line. If no, this CR only adds tests and a requirement scenario, and B needs its own CR.
3. **May the tests be public?** The repository is public, so the pull request shows the inputs that this
   folder withholds. Crash A is fixed on `main` but in no release yet. Proposed: yes, with the pull
   request opened when the fix is ready. The other choice is to wait for the next release.
