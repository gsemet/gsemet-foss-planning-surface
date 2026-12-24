# CR-671 round 1, package B (passage following)

Result: done. B1 done, B2 done, B3 done (below).
Gate: tests of the two new files (command under "Checks"): pass, 21/21.
Gate: `npm run -s check-types`, `check:limits`, `check:boundaries`, `check:markers`, `check:browser`, `just check-secrets`: pass.
Gate: `npm run -s check:exports`: fail, only on package A's `src/core/protocol/commentMessages.ts` (3 alert constants not used yet).
open: none

## New files (uncommitted)

- `src/core/comments/followPassage.ts`: follows a passage from the old text to the new one.
- `src/core/comments/mergeEdit.ts`: applies the writer's edit on the disk text (canvas).
- `test/core/comments/followPassage.test.ts`, `test/core/comments/mergeEdit.test.ts`.

Both modules are pure. Lines are 1-based in the APIs, offsets are source offsets (UTF-16, end excluded).

## API of followPassage.ts

```ts
type FollowFailure = "changed" | "doubtful";

followSelection(oldText, newText, selection: CommentSelection): FollowedSelection | FollowFailure;
interface FollowedSelection {
  selection: CommentSelection | SourceRange;          // plan the comment on newText with this
  passage?: { old: SourceRange; new: SourceRange };   // set when oldText holds both ends as read
}
followRange(oldText, newText, range: { start; end }): SourceRange | FollowFailure;   // { kind: "offsets", start, end }
followLines(oldText, newText, span: LineSpan): LineSpan | FollowFailure;             // the lines must be untouched
followCodeTarget(oldText, newText, from: SourceRange, to: SourceRange, target: CodeTarget): CodeTarget | undefined;
```

Also exported, for mergeEdit only: `TextLines`, `textLines`, `isBlankLine`, `Alignment`, `alignLines`, `certainPlace`.

Failures map to the two alerts of the specification: `"changed"` is "This passage changed while you were writing", `"doubtful"` is "can no longer be found for sure".

## For the host coder (C)

`oldText` is the document as it was when the box opened, `newText` the current one. Two things are the host's job, not this module's:

- run the following only when the document changed since the box opened (cost);
- the "today's rule" fallback: what today's code accepts stays accepted.

Per kind of box:

- **Text or whole block**: `followSelection(old, new, selection)`, then pass `.selection` to `planNewThread` on `newText` (tested end to end). A string result is the failure.
  - A block selection comes back as `{ kind: "block", line, endLine }`, with the trailing blank lines of the block left out.
  - A range selection comes back with shifted lines when its elements' lines moved as they are, else as source offsets.
- **Passage of a code block**: `followSelection` as above, then `followCodeTarget(old, new, passage.old, passage.new, target)` for the new target positions, then `placedTargetBlock` as today. Treat a missing `passage` or an `undefined` target as `"doubtful"`.
- **Picture**: compute the picture's source span in `oldText` (for instance by exporting `writtenSpan` of imageComments), call `followRange` on it, or `followLines` when the picture takes its own lines (directive, SVG). Then recompute the request's `line`, `endLine` and picture rank on `newText`.

## For the canvas coder (E)

```ts
mergeEdit(base: string, edited: string, current: string): string | undefined;
```

`base` is the text the writer started from, `edited` what the writer sent, `current` the disk. The result is `current` with the writer's edit. `undefined` means it cannot be applied without doubt: keep today's draft and pause.

- Two different neighbouring lines are two places. The same line, or insertions at the same point, are the same place.
- Kept lines keep the disk's line endings, written lines take them.
- Two replies to the same thread return `undefined`. For "both replies kept", take the writer's reply out of the sent text, merge the rest, then `planReply`.
- `mergeEdit` does not look at threads. Reading the threads of the result (invalid, orphaned) is yours.
- `mergeEdit.ts` and its test carry no requirement marker: add the `SwRS-MDOKFSTUDIO-DELIV-044` markers when you update that requirement (`check:markers` requires a `#S` scenario fragment for it).

## Choices made where the specification was silent

- The start and the end of the document count as lines found once (needed for appended thread blocks and for the last lines).
- Blank lines are never anchors. This is stricter than the literal text.
- A whole line or paragraph, unique in both texts, that moved is followed. Words cut from a paragraph and written in another block are `"changed"`.
- Second certainty case (another word or code line of the block changed): the passage must also keep its block position, counted from above or from below, and its word boundaries (a word that grew or was cut is `"changed"`).
- The canvas merge refuses when the disk added lines at the writer's insertion point, even when a human would see the order.

## Requirements

`followPassage.ts` and its tests are marked `SwRS-MDOKFSTUDIO-REVIEW-084` (created by package A). Its two `### Scenario:` headings are still placeholders in the file, which this package did not edit.

## Checks

```sh
npx tsc --ignoreConfig --target ES2022 --module NodeNext --moduleResolution NodeNext --lib ES2022,DOM \
  --outDir out/pkg-b --rootDir . --strict --esModuleInterop --skipLibCheck --types node,vscode --sourceMap \
  test/core/comments/followPassage.test.ts test/core/comments/mergeEdit.test.ts
node --import ./scripts/register-myst-patches.mjs --test \
  out/pkg-b/test/core/comments/followPassage.test.js out/pkg-b/test/core/comments/mergeEdit.test.js
```

The private output folder `out/pkg-b` keeps clear of the other coder's build, and was removed afterwards.

On texts of about 2 MB: following a selection or a range takes about 50 ms, `mergeEdit` 60 to 70 ms, and texts that differ almost everywhere 100 to 150 ms (measured by hand, no test asserts it).
