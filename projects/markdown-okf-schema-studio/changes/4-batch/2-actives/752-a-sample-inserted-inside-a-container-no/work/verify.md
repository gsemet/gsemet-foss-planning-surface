# CR-752 verification: NOT VERIFIED

Head: 80f865c4b9557bcca9650e8c717e068b633bb425

- FAILED: [Label line directly under a block](#failed-a-label-line-directly-under-a-list-quote-table-or-footnote): the sample goes after the `(label)=` line and takes the label.
- FAILED: [PR description](#pr-description-as-posted-on-pr-912): one Deliverables row is false for that shape and the gap is not listed.
- UNVERIFIED: [C10](#claims-c1-to-c10), CI green only: the checks are queued.

open: the two FAILED claims; C10 CI

All probes ran at 80f865c4b (head, the worktree's `out/`) and 9108e58b3 (base). Files are in `verifier/` and `verifier/evidence/` (`before-after.md` lists them).

## FAILED: a label line directly under a list, quote, table or footnote

Claims: the specification's "after the last line of the list / quote / table / footnote definition", "a block ends where the renderer ends it", SwRS-EDIT-094 Details (same words), and the PR's row "A `(label)=` line, or the block it names: After the block, so the label stays on it".

Judged at 80f865c4b. `evidence/label-html.txt` (`probe-label-html.js`), caret `‸`:

```text
"- a‸a\n(x)=\n# Head\n"
  without sample : <ul>..aa..</ul> <h1 id="x">Head</h1>          (the renderer ends the list before (x)=)
  head writes    : "- aa\n(x)=\n\n```mermaid ...```\n\n# Head\n"
  with sample    : <ul>..</ul> <figure id="x" class="... myst-mermaid-figure">     the label moved to the sample
  math, details, table, card: same place, "- aa\n(x)=§\n# Head\n"
"| a |\n| - |\n| b‸b |\n(x)=\n# Head\n" : same result
```

- `evidence/followers.txt`: the same with a quote and a footnote definition, and with `Zed.` in place of the heading (with and without a blank line). Of nine constructs written directly under a block, only `(x)=` changes the old content.
- `evidence/label.txt`: on the base the label stays on the heading (the base cuts the block at the caret instead), so the moved label is new with this change. A paragraph (`a‸a\n(x)=`), a definition list, and a blank line before `(x)=` are all right.
- Cause, read in the code: `sampleBlocks.ts:113` `isLazy` tests `other.has(row - 1)` but not `other.has(row)`, so the `(x)=` line counts as a lazy line of the list item, quote or footnote; a table takes its `lastLine` from the line scan, which includes that line.
- Reach: it needs a text box that holds both the block and the line under it (a box being typed or extended, or a larger block). Not tried in a VS Code window.
- Known gap 4 does not cover it: no footnote definition is needed.

## Claims C1 to C10

C1 VERIFIED (80f865c4b): each row, with the Verifier's own inputs, caret in the middle, text after, `mermaid` and `math display`: `probe-c1-c7.js`, `evidence/c1-c7.txt`: 32 of 32 "base not after, head after", one blank line on each side.
C2 VERIFIED (80f865c4b): the 17 sample actions with the caret in a list item: sample after the list, same words selected as in an empty text (`c1-c7.txt`, "C2").
C3 VERIFIED (80f865c4b): list in a quote, quote in a list, code in a list item, table in a list (`mermaid`, `math`, `table`): after the outermost block. `htmlTable` converts and `tableCaption` wraps, now keeping the item's indent (`c1-c7.txt`, "C3").
C4 VERIFIED (80f865c4b): before the first character of the block `§- alpha`; before the second item and on a blank line between items or in code, after the block; on a blank line after the block, at the caret as on the base (`c1-c7.txt`, "C4").
C5 VERIFIED (80f865c4b): selection in a list item: the 7 wrapping actions give the base's text and selection; `mermaid` goes after the list, selected text unchanged (`c1-c7.txt`, "C5").
C6 VERIFIED (80f865c4b): `<br>`, `<div>` and underlined-heading shapes: base cuts the heading (`# Ti§tle`), head writes after it (`c1-c7.txt`, "C6").
C7 VERIFIED (80f865c4b): for every C1 and C3 block, `renderMyst` of the result equals the HTML without the sample plus the sample block before the next heading: 40 of 40, all differ on the base (`c1-c7.txt`, "C7"). The failed claim above is a shape outside these blocks.
C8 VERIFIED (80f865c4b): real slash menu, `/mermaid` typed in a list item, Enter: one replacement, list whole, sample after it; the base cuts the item (`probe-c8.js`, `evidence/c8.txt`).
C9 VERIFIED (80f865c4b): `git diff --stat 9108e58b3 HEAD -- test src/core` lists only `sampleInsertion.test.ts` and `slashMenu.test.ts`: raw copy code and tests are untouched. The removed lines of the diff are the "at the caret, as before" rows of containers; the paragraph and heading rows are kept. Unit tests passed at head (see C10).
C10 UNVERIFIED (CI only): `just check`, which includes `requirements-lint` and `unit`, passed at 80f865c4b: Driver's note "before first push at 80f865c4b: just check: pass"; log `work/gates/conflict-resolver-just-check-80f865c4b.txt` (first line `check: format passed (0.4 s)`, last `check: passed`); `out/reports/check/unit.log`: tests 9743, pass 9639, fail 0, skipped 103. `gh pr checks 912`: static, static-unit, static-windows, static-windows-unit, security, visual-scope, viewer-graph, embed all `pending`.

Way out of "no tests": the CR adds tests, so the head's two changed test files were run over the base sources only (a run nobody else owes): `sampleInsertion` 12 pass, 21 fail; the new `slashMenu` case fails (`evidence/tests-on-base.txt`). Nothing else of the suite was run.

## PR description, as posted on PR 912

Head of the PR = 80f865c4b (`gh pr view 912`). NOT VERIFIED for the failed claim: the `(label)=` row says the label stays, and Known gaps leaves the shape out.

Checked true at 80f865c4b:

- Deliverables example: base `- one\n- tw` + sample + `o\n- three`; head the list whole then the sample (`evidence/pr-claims.txt`).
- Deliverables table, the other rows: containers (C1); `<details>` content stays inside, summary and closing tag go after `</details>`; note, card, tab bodies written in; opening, option, closing lines and `list-table`, `toctree` go after the directive; a label line over its own block stays on it (`pr-claims.txt`).
- Changes: new module `sampleBlocks.ts` and one placement rule (`sampleOffset`, every `insertBlockAt` caller); before the first character of a table the table actions now write above, the base below; `%`, `+++`, rule, front matter not cut; `<br>`/`<div>` (C6); `htmlTable` and `tableCaption` keep the table in the item, rendered inside `<li>` (the base's left the list); a nameless `:::` renders as `<pre><code>` and is left whole; the old table test row had its pipes read as caret marks (diff of the test file).
- Autonomous decision: directive in a list or quote, sample after the list or quote (`pr-claims.txt`).
- Known gap 1: the box's own text only, sample after it. Gap 2: admonition in `:::{note}` and mermaid in a backtick `{note}` close the directive; the base does the same for mermaid. Gap 3: `(l‸bl)=\n[ref]:\n  url\n# Heading` puts the sample between the label and the heading. Gap 4: shapes found by `footnote-sweep.txt` (they involve the fault above).
- Test plan: new tests fail on the base; `just check` figures match `unit.log`; "Review: approved": Driver's note "move 23837fa..80f865c ... inspector approved at 80f865c4b"; "CI green" unchecked, true.

No wording remark.

## Observation, no claim failed

`evidence/tables.txt`: an HTML table with a blank line inside is two HTML blocks for the renderer. With the caret above the blank line, the head writes the new table or sample after that first part, so inside `<table>`; the base wrote at the caret. It follows the specification's "as the renderer reads it", while TABLE-015 S4 says an HTML table stays whole. No worse than the base.

## Background tasks

None started.
