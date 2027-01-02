# CR-686 investigation (before round 1)
Smallest change: two edits, in `resolveAnchorIds` (one Set of ids) and the tag loop of `splitIntoRenderChunks` (slice to the last `>`).
Plus one new cost test file, two tests in `scanEquivalence.test.ts`, two scenarios, one marker, the log, one CHANGELOG line.
Questions for the user: none.
Risk R1: the specification's tag-counting wording needs two precisions, or the figures are wrong.
Risk R2: a tags cost line with no `>` stays green on a wrong fix.
Risk R3: the tags comparison needs a small reference of the cut rule, and balanced tags.
Risk R4: C5 on repository documents barely reaches the two changed paths.
Checked: counting method on the worktree sources (Node 24.22.2 type transforms), today and an in-memory fix. Not run: compile, tests, just (node_modules was not there yet).

## Files and entry points (worktree-relative)

- `src/core/render/mystInlineTransforms.ts:104-109` `resolveAnchorIds`. Only caller: `mystRenderer.ts:452` (HTML pass "anchor ids", for a whole document and for each chunk). No marker on it today; `normalizeAnchors` above already carries MYST-010. `LABEL_NAME` (`src/core/mapping/labelRename.ts:15`) is already imported here.
  - Edit: after the early return, `const ids = new Set([...html.matchAll(/ id="([A-Za-z0-9_.:-]+)"/gu)].map((m) => m[1]))`, then `ids.has(label)` in place of `html.includes(...)`. Matches cannot overlap an occurrence of ` id="L"` (a match has its only space at its start).
- `src/core/render/incrementalRender.ts:275-288`, expression at `:129`. Caller: `mystRenderer.ts:546`, before any cache; also `test/page/editEqualityCorpus.ts:84`.
  - Edit: `const tags = withoutComments.slice(0, withoutComments.lastIndexOf(">") + 1)` and `exec(tags)`. No `>` gives `""`, no match. 622 lines, limit 800, not on the size baseline.
- No size or value that other code measures from changes.
- Looked at the other expression on that line: the comment strip `/<!--[\s\S]*?-->/gu` only runs when the last `-->` is at or after the last `<!--`, so it is not a neighbour to report.

## Tests to follow

- `test/core/comments/inFileReadCost.test.ts`: header comment, `t.mock` or saved originals, assert something was counted, `// @tests_req ...#S<n>` above each test.
- `test/core/render/scanEquivalence.test.ts`: reuse its `random(seed)` (`below`, `joined`), one reference function beside each test, a share assertion at the end.
- New file, e.g. `test/core/render/scanCost.test.ts` (in the `unit` glob; `linearScans.test.ts` has time limits, not the model).

## R1: counting precisions

Figures with these rules: labels today 101.01 -> 201.00, fixed 2.01 -> 2.00; tags (`<a ` only) today 109.50 -> 209.50, fixed 8.00 -> 8.00. They match the specification.

- A failed sticky attempt reads 1 character. Counted as 0, the fixed code shows 0.00 and the "8 from the other expressions" do not exist.
- A call counts the attempts from its `lastIndex` (global or sticky; else 0) up to its match, plus the match length, not every start position of the line. Otherwise a line with two `exec` calls (it holds a `>`) is counted twice.
- Calls on the long line: non-empty inputs that are a prefix of the line (`line.startsWith(input)`); sticky copy run on `input + ">"`. This leaves out `split` and the whole document.
- Labels: `exec` reads `(match end, or input length) - lastIndex`; `includes`/`indexOf` likewise from `from`. `.test`, `matchAll` and `replace` all reach the patched `exec`.
- Restore `lastIndex` and the originals (`try`/`finally`); the sticky copy calls the saved `exec`.

## R2: which long line

Guard-only wrong fix (`line.includes(">")` added to the `if`): on `<a ` repeated, 8.00 -> 8.00 (green); on `<br> <a <a ...`, 108.67 -> 208.67 (red). The correct fix gives 8.01 -> 8.00 there, today 108.67 -> 208.67. Use the line that starts with a closed void tag; it still is "tags never closed".

Fixture used: 700 filler lines (heading every 4th, a paragraph, blanks), the long line, 700 more: 20.5 KB, 24 chunks. Assert the chunk start lines.

## R3: tags comparison

"Today's code as reference" for `splitIntoRenderChunks` needs the depth loop with today's expression and the cut rule (60 lines at a heading, 180 at a safe start, after a blank, depth 0, not after an indented or list line), over generated lines that trigger no other rule; HTML comments, single and multi line, included. A depth above 0 at the end returns `undefined`, so random tags must be sparse or closed, else few documents are cut.

## Requirements

- `SwRS-MDOKFSTUDIO-MYST-010`: add S5 (boundary); `SwRS-MDOKFSTUDIO-WORK-015`: add S18 (boundary). Each: `scenarios:` entry in the frontmatter, `### Scenario S<n> (boundary): ...` body, a `- Method:` verification note.
- `// @implements_req SwRS-MDOKFSTUDIO-MYST-010` (no fragment) on `resolveAnchorIds`.
- `just requirements-update`, then a `## 2026-12-26` entry at the top of `requirements/tiers/log.md`; `just requirements-lint`.
- CHANGELOG: top of `## Unreleased`, `- perf: ... (CR-686 linear-scans, PR #N)`. Commit `perf:` without scope. PR base is the cr-682 branch.

## Evidence plan

Kind: performance change with identical output. Nothing to see: the PR says "No visual change", no screenshot.

Before editing `src/` (HEAD is the base, `0a076aa7`): `npm run compile`, keep a copy of `out/src` as the base build (e.g. `out/base-src`, inside `out/` so packages resolve), and write the cost tests first. Raw logs go under the CR's `work/` folder.

| | Before | After | How |
| --- | --- | --- | --- |
| C1 | labels test red | green | `node --import ./scripts/register-myst-patches.mjs --test --test-reporter=spec out/test/core/render/scanCost.test.js`; both sizes printed with `t.diagnostic` before the assertion, so the green run shows them too. Assert large <= small x 1.1 |
| C2 | tags test red | green | same run |
| C3 | - | no `Date`, `performance`, `cpuUsage`, `timeout` in the file | read and search |
| C4 | - | two comparisons green | `t.diagnostic`: inputs, changed (labels), cut (tags) |
| C5 | hash per document from the base build | same hashes from head | script in `work/`: `renderMyst` over `git ls-files "docs/**/*.md" "test/**/*.md"` (275), with the myst patches import |
| C6 | function alone, base build | function alone, head | one script, one machine: 2,000/4,000/8,000 labels; 50/100/200 KB line; state Node version and that only the function is timed |
| C7 | - | PR text | the three points not done, the specification's neighbour table |
| C8 | - | scenarios linked | `just requirements-update`, `just requirements-lint` |
| C9 | - | pass | `just check` on the rebased head, PR CI green at the pushed head |

R4 (C5): of the 275 documents, 10 are 16,384 characters or more and 4 have a `(label)=` line. Add generated documents to the set (many labels, some with an id already in the page; a large one with long unclosed tag lines before and after a `>`), and report how many were chunked and how many held anchors.

Cannot be shown: the gain in a real VS Code window per keystroke (not asked; C6 times the functions alone).

Scratch scripts of the check: `work/scratch/count-hooks.mjs`, `count-reads.mjs`, `count-tags-refined.mjs`.
