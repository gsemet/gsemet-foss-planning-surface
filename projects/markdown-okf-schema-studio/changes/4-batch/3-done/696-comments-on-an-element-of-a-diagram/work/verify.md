# CR-696 verification: VERIFIED
Head: 9160101c1ecfad3f5ec66bcd55cc1876ab0a0fc0
Result: VERIFIED for C1, C2, C3, C4, C8, C9, C11, C12, C13, C16, C18, C21, C22, C23, C24
open: none

## Basis

- Head `9160101c1ecfad3f5ec66bcd55cc1876ab0a0fc0`, the head of PR 837 (draft); base `ede76b78225f43d3cb594fb3392c381454af661f`.
- `git status --short`: empty. `git range-diff` of `c4d3476` against the head: `1: c4d34769 = 1: 9160101c` (same patch).
- CI check runs at the head: static, static-unit, static-windows, static-windows-unit, security, visual, visual-2,
  visual-3, visual-4, equality (1 to 4), viewer-graph, embed, visual-scope, report, checks: success.
  integration, acceptance, stress, perf, gallery, release jobs: skipped (not run on a PR).
- Before first push at `c4d3476`: `just check`: pass (`work/check-prepush2.log`, first line `check: format passed (0.4 s)`,
  last step `check: passed`; unit log `out/reports/check/unit.log` of that run: tests 8934, pass 8890, fail 0, skipped 28).
  The first run, `work/check-prepush.log`, failed on `check-limits`; the second passed. No long gate is configured.
- Scripts below are in `work/scratch/verifier/`; `<tree>` is the worktree, built at the head.

## Claims (each judged at 9160101c1ecfad3f5ec66bcd55cc1876ab0a0fc0)

C1: VERIFIED at 9160101c. Command: `node --import ./scripts/register-myst-patches.mjs read.cjs <tree>`. Output:
LF and CRLF, a box label holding `-->`, `</target>`, `&`, `"` and an emoji: `valid: true | target equal: true`.
Each of 15 broken forms (unknown, repeated or missing attribute, unknown element, ends on a box, empty id, rank or
position 0, end before start, empty text, 10 001 characters, two targets): `reason="the thread block is not valid"`,
and 10 000 characters is valid. CI static-unit (`check: unit passed`, `ci-static: passed`) runs `diagramTarget.test.ts`.

C2: VERIFIED at 9160101c. CI visual job: `CR 696 C2: what the lister finds is what Mermaid draws, for the samples and
the visual fixtures` and `... another diagram and a source that cannot be read give no element` passed (tests 137,
fail 0, skipped 0). Own probe `node --import ./scripts/register-myst-patches.mjs lister.cjs <tree>`: 18 more samples
(self loops, semicolons, arrows to a subgraph, chains, unnamed subgraphs, CRLF with tabs, link ids) all `same`.

C3: VERIFIED at 9160101c. CI static-unit passed, with `flowchartSourceCost.test.ts` (counted reads, `ratio <= 1.1`
when doubled, listings for 40 threads equal to 2, more than 500 links not listed). Own probe (`read.cjs`), nine hostile
shapes at 100k, 200k and 400k characters: 0 to 104 ms, growth no worse than about 2 per doubling.

C4: VERIFIED at 9160101c. `read.cjs` output: moved line, changed label and renamed box found; two same labels: the
nearest; subgraph without id found after its line moved; parallel arrows by text then position; text changed:
`NOT FOUND`; renamed end found with `-->|yes|`, `-- yes -->`, `== yes ==>`, `-. yes .->`; bare and blank links,
deleted element, sequence diagram, element only in another diagram, rank naming no diagram: `NOT FOUND`; rank 2 after a
code block and a PlantUML diagram: `B @2:19`. `tie.cjs`: two equal distances give the one after (`R22`).
The cases of `diagramTarget.test.ts` cover each step and each not-found case of the 0.2 rule.
Observation, not a failure: no test case there removes the stored id of an arrow (the "or whose id is gone" part of
step 1). Own probe `gone-id.cjs` shows the behaviour is right: found by its two ends, bare link included; with the end
also renamed, `NOT FOUND`.

C8: VERIFIED at 9160101c. CI visual job: `the element of a thread is highlighted where it is drawn and opens the
thread` passed (within 1.5 px at 100 %, 3 steps of 10 out = 70 %, 13 in = 200 %, `:width: 320px`, subgraph, resolved,
two threads on one element, smaller on top, theme change, edit, comments hidden), and `a highlight changes neither the
drawing nor the content...` passed (content, Markdown copy, HTML export). Real flow (`capture.cjs`, `edit.cjs`): three
highlights and one badge, light and dark, no orphan, no page error; click opens the box thread; 7 and 8 real Tab
presses then Enter open the arrow and subgraph threads; in edit mode, click and Tab then Enter open the thread, a click
beside the highlight opens the block editor (LF and CRLF). Pictures compared with prototype tab B: the product draws a
border or a wide stroke in the comment colour, with no orange fill (difference listed in `before-after.md`).

C9: VERIFIED at 9160101c. Real flow, deleted element: `badges ["t_0a0a0a04"], orphans 0`, popover "Target not found:
the commented element is no longer in this diagram." with the message. Missing diagram and failed draw: CI visual
`a diagram that fails to draw keeps its thread, told as not found` and `an element the drawing does not hold gets the
badge and the line` passed; static-unit passed with `commentDiagramTargets.test.ts` and `diagramComments.test.ts`.
Base, for comparison: four orphaned threads, "the thread block is not valid".

C11: VERIFIED at 9160101c. `node edit.cjs <tree> <prototype folder> <evidence>`, LF and CRLF, through the page: Reply,
Resolve, Reopen keep every target byte for byte: `true`; line ends kept; Delete (confirmed) removes the arrow's block
and keeps the three other targets: `true`. Marker repair: `CR 696 C11: the marker repair keeps the target byte for
byte` in `diagramTarget.test.ts`, run by static-unit (passed).

C12: VERIFIED at 9160101c. `comment.py list order.md` (box, arrow, subgraph without id, deleted box): `target: diagram
1, box B, 2:19 to 2:26`, `arrow B to C, 3:5 to 3:12`, `subgraph, 4:12 to 4:24`, each with its text; `--json` gives all
attributes; `reply` in the three threads, CRLF file: `targets 4 identical True`, no line removed or changed.
`wc -l skills/review/SKILL.md`: 160; it names the diagram target and says "you never write or edit it"; the test
limit and REVIEW-054 are still 160. CI static: `check: release-tests passed` (holds `test_review_skill.py`).

C13: VERIFIED at 9160101c. `read.cjs`: `docs/user/review-comments.md`, `references/examples.md` and CFM 0.2:
`t_9c8d7e6f valid box -> B`. `writingSkill.test.ts` run by static-unit (passed). `MAX_SKILL_LINES` is 180, not in the
diff; the writing `SKILL.md` has 178 lines on base and head.

C16: VERIFIED at 9160101c. CI visual `a highlight changes neither the drawing nor the content, and a page with no
diagram target reads no drawing` passed (asserts 0 layouts with no target, 2 with targets). Tests of REVIEW-043, -044,
-051: CI visual `saving one comment on a large document restyles at most 100 elements` and `a one-word edit touches the
same elements...` passed; static-unit passed; `contentPatchInChromium` and `widthVerdictsInChromium` show as passed in
the pre-push `unit.log` at `c4d3476`. The timed budget of the `perf` job did not run on the PR.

C18: VERIFIED at 9160101c. Pre-push `just check`: pass at `c4d3476` (same patch), then every CI job that runs on a PR
is success at the head (see Basis).

C21: VERIFIED at 9160101c. `git diff --stat origin/main -- docs/cfm/0.1 test/core/render/cfm-spec-examples/0.1.json`:
empty. `git diff --no-index docs/cfm/0.1/index.md docs/cfm/0.2/index.md`: the version, the table row, the part "An
element of a diagram", example 26, later examples moved by one (to 64), and the "not defined" sentence, which still
names "how a tool finds a passage of code again"; `grep -c "Target not found"` on 0.2: 0. The four steps of 0.2,
SwRS-REVIEW-088 and `findDiagramTarget` agree, the labelled arrow included. `cfmSpecExamples.test.ts` compares the
stated target, the found position and 3 difference rows; static-unit passed.

C22: VERIFIED at 9160101c. CI viewer-graph: tests 58, fail 0, skipped 0 (cfm/ and cfm/0.2/ show 0.2, cfm/0.1/ kept and
naming the latest; a stated element with no highlight fails naming the example). `node cfm26.cjs`: `latest 0.2 |
examples 64`, `captured, display as stated`; by eye `after-cfm-example-26.png` shows the box "Review" highlighted and
Ada's thread open.

C23: VERIFIED at 9160101c. CI static: `requirements-lint passed`, `check-markers passed`, `check-requirement-ids
passed (4 ids added)`. REVIEW-087 to -090 each have `implements_req` and `tests_req` markers. `git grep "code or
picture target"` finds no quote of the old title (only history in `log.md`, the 2026-12 id mapping, and a comment on
retarget messages). StRS REVIEW-002 and -005 diffs: `derived_by` ids and generated links only.

C24: VERIFIED at 9160101c. `node c24.cjs <tree> <evidence>`, code block and picture between the markers, popover open:
target found and not found: `setTarget 0, grips 0, frames 0` after selecting code and dragging on the picture, no change
of the document. Controls: a code-target thread shows `setTarget 1`; an image-target thread takes the drag and writes.
Grips need `retarget` "codeBlock" or "text", which a diagram thread never gets (the control shows no grip either).
Host refusal of code and picture retarget with the document unchanged, and dropped create and retarget messages:
`diagramComments.test.ts`, run by static-unit (passed).

## The look

Opened: the 16 PNG files of `work/verifier/evidence/`. None shows a user name or a home folder; each shows what
`before-after.md` says. The PR body and comments carry no image, and the diff adds none.
