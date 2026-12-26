# CR-686 description pass, PR 815

Result: NOT VERIFIED (D4: one stated figure is false)
Head: f819ef29adb74fafc00730682534fe40af31327d
open: D4 "Known gaps", row `BRACKET_TEXT`: "did not finish in several minutes" is false (4 to 23 s measured)
Wording: 2 (at the end)

## Method

Judged SHA for every claim: f819ef29adb74fafc00730682534fe40af31327d (PR head and worktree head). Base: 0a076aa77e3a522374d22c4dfd48b3b1a6be79e0.
Judged text: the body as posted (`gh pr view 815`, `gh api ... body_html`) and its title.
Probes: `verifier/desc-probe.mjs` and `verifier/bracket-exec.mjs`, log `verifier/evidence/desc-probes.log` (all exit 0).
The base was rebuilt in the ignored `out/verify-base` (`git archive`, `tsc -p`, exit 0) and removed afterwards; the head build is the worktree's `out/`.
No test suite, lint or gate was run. My one background task (expression timings) ended with exit 0.

## D1 rendering and look: PASS

`body_html`: seven headings, both tables (the second inside its list item), seven checked boxes; no image, no fold, no `STALE`.
The text holds no user name and no home folder. No image to look at.

## D2 same as the diff: PASS

`git diff 0a076aa f819ef2`: the two source hunks, two test files, one new scenario in each of MYST-010 and WORK-015, the known issue, the log entry, the `CHANGELOG.md` line. Each claimed change is there; none that a reader needs is left out.
"Used for every page": `resolveAnchorIds` is the pipeline step "anchor ids" (`mystRenderer.ts:452`), `splitIntoRenderChunks` runs in `renderMyst` (`:546`).

## D3 facts and checked boxes proved: PASS but for D4

- Summary, "waiting for seconds after each keystroke": `renderMyst` after one typed character, base then head: 8,000 labels 5,097 ms then 296 ms; a 200 KB line of `<a ` in a 14-chunk document 5,188 ms then 52 ms.
- Deliverables, Changes, Impacts, test figures: `verify.md` C1, C2, C4, C5, C6 (`c5-compare.log`: 850 + 142 + 149 = 1,141 tracked, 645 generated).
- "Thousands of unclosed tags still overflow the stack": 20,000 unclosed tags, three shapes, base and head: `RangeError: Maximum call stack size exceeded`.
- "Two paragraphs, or two headings, still repeats its id, as before": 2 elements with `id="x"` in each case, base and head.
- Boxes: requirements, `requirements-lint passed` in `work/gates/just-check.log` line 16 (its recipe runs the `--check` forms of what `just requirements-update` writes); changelog, the diff; `just check`, `verify.md` C9; review, `chantier log CR-686`: "move 0a076aa..f819ef2 (commit) inspector approved at f819ef29..."; verified, verdict VERIFIED logged at f819ef2; CI, `gh pr checks 815` at f819ef2: every run job passes, the others are skipped.
- No `issue:` line, no `**UNVERIFIED:**` claim, no before and after pair (no visible change).

## D4 the table of neighbouring scans: FAIL

`node verifier/bracket-exec.mjs <worktree>` (the source's expression, the source's `exec` loop, `[` repeated; Node 24.22.2, same machine model):

```text
50 KB run 1: 4.1 s, 0 matches
50 KB run 2: 3.9 s, 0 matches
100 KB run 1: 20.5 s, 0 matches
100 KB run 2: 18.5 s, 0 matches
```

Earlier runs of the same: 50 KB 4.0, 5.0, 5.1 s; 100 KB 14.9, 16.8, 22.5 s. The posted "50 KB and 100 KB did not finish in several minutes" is false. The figure comes from the specification's table and was not re-measured.

Fix, in `work/pr-body.md`, then post it:
`expression alone: 50 KB and 100 KB did not finish in several minutes` -> `expression alone: 50 KB 4.1 s, 100 KB 20.5 s`

The other three rows hold: the two expressions span 1.1 to 8.8 s over my runs (same order as posted), `normalizeAnchors` on the parsed tree of 8,000 labels 368 to 806 ms (posted 458 ms).

Outside this PR: `changes/4-batch/1-pending/693-renderer-long-line-scans-footnote-direct/intake/request.md` repeats the false figure (line 17) and ranks `BRACKET_TEXT` "the worst" (line 25).

## Wording (no weight on the verdict)

Wording: Autonomous decisions: "" -> "## Autonomous decisions (new section, before Test plan) - The new requirement scenario for the anchor icons was to say that no id is duplicated. It says that an icon does not repeat an id that a heading or figure already carries, and a known issue records repeated labels: the rendered HTML had to stay the same."
Wording: Known gaps: "The footnote tail is not changed." -> "The work on the footnotes at the end of a page is not changed." ("footnote tail" is defined nowhere; this is my reading of it, to be confirmed.)
