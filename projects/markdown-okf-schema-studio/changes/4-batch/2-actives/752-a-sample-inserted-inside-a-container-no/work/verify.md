# CR-752 verification, second pass: NOT VERIFIED (PR description only; no code change asked)

Head: b350ed5ebe668d4255a76c47fb36a20daf68ba43

- FIXED: [Label line directly under a block](#the-failed-point-of-the-first-pass), the code failure of the first pass.
- FAILED: [PR description, Known gaps](#failed-pr-description-known-gaps-as-posted-on-pr-912): gap 2 is false for a one-column table; gap 3 leaves out that the footnote disappears; gap 1 leaves out the definition list.
- UNVERIFIED: [C10](#claims-c1-to-c10), CI green only: the checks are pending.

open: the FAILED PR description; C10 CI

Probes ran at b350ed5 (the worktree's `out/`, newer than every `src/` and `test/` file) and 9108e58b3 (base, transpiled into `scratch/verify-base`). Files: `verifier/` and `verifier/evidence/*-b350ed5.*`. The renderer probes need `node --import <worktree>/scripts/register-myst-patches.mjs`.

## The failed point of the first pass

VERIFIED (b350ed5): a target line directly under a list, quote, table or footnote definition is no longer part of it.

- `label-html-b350ed5.txt`: `- aa§` / `(x)=` / `# Head` and `| bb |§` / `(x)=`: the sample goes between, the heading keeps `id="x"`, no figure takes it (`mermaid`, `math`, `details`, `table`, `card`).
- `followers-b350ed5.txt`: the 11 faults of the first pass are gone ("done", no line).
- `under-b350ed5.txt` (`probe-under.js`, 1536 cases, 16 block shapes): with a target indented 0 to 3, the old content renders as without the sample for every shape but the GitHub alert. The alert cases are the renderer's: without a sample it puts the label's anchor inside the alert, with the sample between the two the heading gets `id="x"` (`alert-b350ed5.txt`).
- Non-target `(x y)=`, `(x, y)=`, `(été)=`, `()=` under a list, quote, alert, table or footnote: the block is left whole, with a heading, a blank line or nothing after (same sweep). Plain text directly after such a line in a list item, quote or footnote is still cut off it (accepted, Known gap 1).

## FAILED: PR description, Known gaps, as posted on PR 912

`gh pr view 912` (`evidence/pr-b350ed5.json`): head b350ed5, base main, draft.

1. "HTML table and Table with caption on a table with a label line directly under it insert a new table instead of converting or wrapping it". False on a one-column table: both still convert or wrap it, and pull `(x)=` and `# Head` into the table (`<td>(x)=</td>`, `<td># Head</td>`; inside `:::{table}`). Two columns or more: a new table, as stated. The base does the same as head on one column (`probe-gap2.js`, `gap2-b350ed5.txt`).
   Replacement: "On a table with a label line directly under it, **HTML table** and **Table with caption** insert a new table when the table has two columns or more; on a one-column table they still take the label and the lines below it into the table, as before this change."
2. "A label line indented into a footnote is no longer shown as a link target once a sample follows it." Incomplete: on `[^1]: a note` / 4 spaces `(x)=`, every sample tried (`mermaid`, `math`, `table`, `details`) makes the whole footnote section vanish from the preview; on the base it stays, cut short. The source text is kept. A footnote of two paragraphs stays (`footnote-gone-b350ed5.txt`).
   Replacement: "A label line indented into a footnote is no longer shown as a link target once a sample follows it, and when it ends a footnote of one paragraph the preview no longer shows that footnote."
3. The `(x y)=` gap names "list item or quote" only. Under a definition it also happens, and differs: `: def§` / `(x y)=`, where the renderer reads the line into the definition (`alert-b350ed5.txt`, `gaps-b350ed5.txt`). The Deliverables row "After the whole list or table" does not hold for that shape.
   Replacement: "A line shaped like a label that the preview does not accept, such as `(x y)=`, is still partly read as one: with the caret above it in the same list item or quote, the sample lands just before the text that follows that line; under a definition, before the line itself, which leaves the definition; and from that line the sample goes after the block below."

Checked true at b350ed5:

- Deliverables example and table, Changes, Autonomous and Human decisions: `pr-claims-b350ed5.txt` is identical to the first pass's run, which proved them; `tables-b350ed5.txt` identical too.
- Row "A `(label)=` line, or the block it names": from the block above, between; from the label line or the named block, after that block (`gaps-b350ed5.txt`).
- Known gap 1 for a list item and a quote, gap 3's first statement, the footnote gap (`takes-b350ed5.txt`, `footnote-sweep-b350ed5.txt`: all with a footnote definition; without it the label stays).
- The remaining gaps (item or alert box, same-fence sample in a directive, multi-line reference definition): carried from 80f865c: the interdiff touches only the target line under a list, quote, footnote or table.
- Test plan: new tests fail on the base (below); unit figures match `out/reports/check/unit.log` (9746 tests, 9642 pass, 0 fail, 103 skipped, 1 todo); "Review: approved, committed as b350ed5": CR log, "r5 approved at 80f865c4b, committed as b350ed5" and the move's "inspector approved at b350ed5"; "CI green" unchecked, true.
- Changelog line and `docs/user/charts.md` in the diff; no image in the body; CR and batch only under Internal references.

## Claims C1 to C10

C1 VERIFIED (b350ed5): `probe-c1-c7.js`, `evidence/c1-c7-b350ed5.txt`: 32 of 32 "base not after, head after", one blank line on each side.
C2 VERIFIED (b350ed5): the 17 sample actions in a list item, same words selected as in an empty text (same file, "C2").
C3 VERIFIED (b350ed5): list in a quote, quote in a list, code in a list item, table in a list; `htmlTable` converts and `tableCaption` wraps (same file, "C3").
C4 VERIFIED (b350ed5): the five places from CR-746 (same file, "C4").
C5 VERIFIED (b350ed5): wrapping actions as on the base, Mermaid after the list (same file, "C5").
C6 VERIFIED (b350ed5): `<br>`, `<div>`, underlined heading (same file, "C6").
C7 VERIFIED (b350ed5): 40 of 40 blocks render as without the sample, "failures: 0"; the whole output is identical to the 80f865c run.
C8 VERIFIED (b350ed5): `/mermaid` typed in a list item through the slash menu: list whole, one replacement (`evidence/c8-b350ed5.txt`).
C9 VERIFIED (b350ed5): the interdiff only adds 3 tests to `sampleInsertion.test.ts`; `git diff 9108e58b3 HEAD -- src/core` is empty, so the raw copy and its tests are untouched; unit: 0 fail (Driver's note "before push at b350ed5eb").
C10 UNVERIFIED (CI only): `just check` passed at b350ed5: Driver's note "before push at b350ed5eb: just check once: every step passed ... 9642 pass, 0 fail, 103 skipped"; `work/just-check-r5.log` (first line `check: format passed (0.4 s)`, `requirements-lint passed`, last `check: passed`). `gh pr checks 912`: static, static-unit, static-windows, static-windows-unit, security, visual-scope, viewer-graph, embed `pending`.

Way out of "no tests": the CR adds tests, so the head's two changed test files were run over the base sources only: 91 tests, 66 pass, 25 fail, the new target-line tests among the failures (`evidence/tests-on-base-b350ed5.txt`). Nothing else of the suite was run.

## Background tasks

None started.
