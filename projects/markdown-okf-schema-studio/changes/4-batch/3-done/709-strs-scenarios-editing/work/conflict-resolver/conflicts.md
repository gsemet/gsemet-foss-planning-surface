# CR-709 restack onto CR-725 (5eb9a89d), old head 5d026487

- Rebase: done, 11 commits, head 191779a8, no merge commit, clean, not pushed.
- Fast gate: `just check` NOT run (low memory: the order allows narrow checks only). Full suite left to CI.
- Narrow checks, all passed: `npm run compile`; `just requirements-lint`; `just check-no-merge-commits 5eb9a89d`; `node scripts/check-file-sizes.mjs`.
- `node scripts/node-test.mjs unit` on runtimeBlankLines, runtimeBlankLinesContainers, blankRunSearch, runtimeRawCopy, lineMarkerCodeLines, eventFanOut, toolbarReq: 155 of 155.
- `uv run --no-sync pytest test/build/test_workflows.py -k breakout`: 5 passed.
- Editing scope recount: 141 SwRS, 746 scenarios (one more: CR-730's S9), 0 without a tests marker.
- open: none

## Conflicted hunks (stopped at the scenarios test commit)

- package.json (test:breakout), test/build/test_workflows.py: union; the CR's blockEditorInChromium and rawCopyChromeInChromium, the base's findBarReadsInChromium.
- EDIT-049 tested_in_files: the CR's lineMarkerCodeLines.test.ts and the base's blankRunSearch.test.ts added. test/integration/blankLines.test.ts stays removed, as in the CR (no EDIT-049 marker in it).
- EDIT-049 verification notes: the CR's longer runtimeBlankLinesContainers line, then the base's line on blankRunSearch.

## Fixed after a clean-looking merge (log.md, merge=union)

- Restored the blank line between CR-730's entry and CR-709's (scenarios test commit).
- Removed the old "seven product bugs" heading kept beside the "eight" one (copy fix commit).
- The CR's added log lines are now the same as before the restack (34 of 34); CHANGELOG keeps its 8 CR-709 lines.
- Both fixes, and the EDIT-049 path, were put in their own commits with `rebase -i` "edit" stops and `rebase --continue`.
- docs/how-we-test.md: not touched by the CR.

## Earlier rebase (onto origin/main, from 8b1b9ce0): seen on main, not changed

- A selection wholly inside the current side of a side-by-side card got the shown text, not Markdown (pointInPageBlock and isPageChrome in src/page/features/rawCopy.ts). The CR's copy fix commit is about this case.
