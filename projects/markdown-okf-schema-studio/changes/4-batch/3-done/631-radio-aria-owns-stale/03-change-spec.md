# A radio group keeps naming its own options when lines move above it

Code references are to `main` at `230f888f`. Other changes land first (see "Order"), so the Driver reads
the files and the requirement again at the starting head.

## Goal

A reader who uses a screen reader has a long document open in the preview. It holds a list that mixes
checkboxes and radio options. Someone adds or removes a line above that list. The radio group must still
own its own options, exactly as if the preview had just been opened. Today it can name elements that no
longer exist, or the wrong option.

The rule, after any sequence of content patches: the ids of the options, and the `aria-owns` of their
group, equal those of a page freshly loaded with the same text.

## The defect

Two facts about the page:

- The id of an option is `myst-radio-<line>`. In a list that mixes radio options with other items, the
  group is an empty `span.myst-radio-group[role=radiogroup]` whose `aria-owns` lists those ids
  (`src/core/render/radioGroups.ts`). A list made only of radio options carries the role itself and has
  no `aria-owns`.
- In a long document, an edit sends only the changed blocks (a delta). `applyDelta` in
  `src/page/modules/contentMorph.ts` keeps the blocks below them and renumbers them in place with
  `shiftSubtreePositions`.

That gives two ways to go stale.

**Path 1: `aria-owns` is not renumbered.** `shiftSubtreePositions` renumbers `id`, `aria-controls`,
`aria-labelledby` and `data-myst-radio-group`, and leaves out `aria-owns`.

**Path 2: the recorded key is not renumbered.** For each block, the page records a key: a hash of the
HTML the host sent, without the source-position attributes. The ids and `aria-owns` are part of it.
When `applyDelta` moves a kept block, it updates the recorded `position` but not the `key`. A later
patch that carries the block with its former ids then matches the old key. The page keeps the block and
writes only the source-position attributes onto it, so its ids and `aria-owns` stay at the wrong lines.

Both were reproduced in Chromium with the `contentMorph.ts` of `main`, on a small page with options at
lines 10 and 11:

| Step | Ids of the options | `aria-owns` |
| --- | --- | --- |
| start | 10, 11 | 10, 11 |
| a line is added above, the group is in the kept part | 11, 12 | **10, 11** (path 1) |
| then the line is removed, the group is in the kept part again | 10, 11 | 10, 11 (right again) |
| or the line is removed by a patch that carries the group | **11, 12** (path 2) | 10, 11 |

Path 2 happens with a delta that carries the group and with a full patch. It also leaves stale ids in a
list made only of radio options and in tabs (`myst-tab-<line>-<n>`), because they use the same key.

**Trap for the tests:** in the third row, the stale value is right again by chance. A check made only at
the end passes on the broken code, so the tests check after each patch.

## What changes

### Page: `src/page/modules/contentMorph.ts`

1. `shiftSubtreePositions` also renumbers `aria-owns`: every id of the list, in the same order.
2. When `applyDelta` renumbers the ids of a kept block, it also updates its `recorded.key`. The new key
   is the one the host's HTML for the block has at its new lines.

Conditions on the second point:

- The key is a hash, so it cannot be renumbered itself. It is computed from the HTML the host sent, with
  its identifiers renumbered.
- It is never computed from the block as it stands in the page: the page may have added elements or
  drawn a diagram in it.
- Only identifier attributes inside tags are renumbered. A paragraph that says `myst-radio-5` keeps its
  text.
- The key and the page renumber the same attributes. If not, the keys stop matching.
- A block without such identifiers keeps its key and costs nothing more.

Resulting behaviour: a later patch that carries the group at its current lines keeps the block in place.
One that carries it at other lines rebuilds it, as for any block whose ids differ. Tabs get the same
correction, since they share this code.

Suggested way, the Driver's choice: keep, in the record of a block that holds tab or radio identifiers,
the text the key was made from. Renumber that text with `shiftAttributes`
(`src/core/render/attributeShift.ts`), then hash it again. For the attribute names, use the shared list
`IDENTIFIER_ATTRIBUTES` (`src/core/comments/threadChangeLines.ts`), which holds `aria-owns` and which
`shiftAttributes` already uses. A throwaway prototype of this way gave the freshly loaded page for both
paths, for mixed lists, radio-only lists and tabs. If the import boundaries or the performance checks
refuse it, another way is fine when it meets the conditions above.

The ids keep their form, `myst-radio-<line>`, and follow the line numbers.

### Tests

1. **Unit tests, no browser**, in `test/page/modules/contentMorph.test.ts`, run by `just check`:
   - Path 1: a kept block holds a mixed list. `applyDelta` with `suffixLineDelta: 1`, then with `-1`.
     After each, `aria-owns` equals the ids of the group's options, in document order.
   - Path 2: `applyDelta` with `suffixLineDelta: 1`, then a patch that carries the group itself at its
     first lines. The ids and `aria-owns` equal those of a fresh load.
   - The key is updated, not only dropped: after `suffixLineDelta: 1`, a patch that carries the group at
     its new lines keeps the same node.
2. **Rendered document**, in `test/page/contentPatchDeltaInChromium.test.ts`: a long document with a
   mixed list in its last third, and two patches one after the other on the same page.
   - Sequence A: a line is added above the list, then removed. The test asserts that each edit gives a
     delta and that the group is in the kept part.
   - Sequence B: a line is added above the list. The next edit removes it and changes another block of
     the group's chunk. The test asserts that the second delta carries the group in its `replaceHtml`.
   - After each patch, `aria-owns` equals the ids of the options, in order, and both equal those of a
     fresh load.
   - Without the assertions on where the group is, the test could pass and prove nothing. The file's
     `applyPatch` helper always sends revision 2, so it needs the identifiers of the last patch for the
     second one.
3. **Edit equality tests**: in `test/page/editEqualityCorpus.ts`, remove `RADIO_SHIFT`,
   `withKnownDivergences` and its use on the `blocks` document. These cases are to-dos today because of
   path 1. They become ordinary tests in `test/page/editEqualityInChromium.test.ts` and
   `test/host-web/editEqualityInChromium.test.ts`. Nothing else sets the `knownDivergence` field today:
   if that still holds, remove it and its read in both files. If one of these cases still fails for
   another reason, report it; do not mark it again.

On the code before the fix, the tests of path 1 and sequence A fail at the check after the added line.
The unit test of path 2 and sequence B must also be shown red at the check after the second patch, with
only point 1 of the fix in place: sequence B would otherwise stop at its first check.

### Continuous integration

No CI job runs `test/page/contentPatchDeltaInChromium.test.ts` with Chromium today; without Chromium it
is skipped. It joins `test:breakout`, which `just ci-visual 1` (job `visual`) runs with
`STUDIO_REQUIRE_CHROMIUM=1`:

- `package.json`: add `out/test/page/contentPatchDeltaInChromium.test.js` to the `test:breakout` script.
- `test/build/test_workflows.py`: add the file, at the same place, to the list that the test of
  `ci-visual` expects. The pull request says why this assertion changes: the suite gains a file.

`test:breakout` is chosen over `test:equality` because the latter runs in three shards and would run the
file three times. The whole file joins, so its existing tests run in CI too. No path is added to
`scripts/visual-scope-paths.txt` unless `test/build/visualScope.test.ts` asks for it. The job `visual` has
a limit of 15 minutes: the Driver gives its duration before and after. Only the first CI run proves the
file on Linux.

### Requirement: `SwRS-MDOKFSTUDIO-MDEXT-005`

"A radio choice list renders as a radio group" (`requirements/tiers/swrs/markdown-extensions/`) covers
radio groups. Its scenario S2 says that a mixed list is owned through `aria-owns`, but nothing says what
happens after an edit. The rule is added to it as a scenario; its SHALL sentence stays, and no new
requirement is created.

- Add S4 after S3, the last one today, in the frontmatter `scenarios:` and in the body:

  ```markdown
  ### Scenario S4 (boundary): A patched page keeps the group's identifiers right

  - GIVEN a rendered list that mixes checkbox items and a radio group
  - WHEN edits add or remove lines above the list and the preview is patched after each one, whether a
    patch keeps the list in place or carries it
  - THEN after each patch the aria-owns of the group lists exactly the ids of the radios of that group,
    in order, as in a page loaded after the edit
  ```

- Put `@implements_req SwRS-MDOKFSTUDIO-MDEXT-005` at the code that renumbers the identifiers and at the
  code that updates the key. Put `@tests_req SwRS-MDOKFSTUDIO-MDEXT-005#S4` at tests 1 and 2. The edit
  equality tests keep their markers (`SwRS-MDOKFSTUDIO-WORK-015#S11` and `#S13`).
- Name the new tests in "Verification notes".
- Run `just requirements-update`, commit what it generates, and add a dated entry to
  `requirements/tiers/log.md`.

### Changelog

One `fix:` line under "Unreleased" in `CHANGELOG.md`, naming the pull request. For example: "fix: in a
list that mixes checkboxes and radio options, the radio group still names its own options to assistive
technology after lines are added or removed above it (PR #NNN)".

## Decisions

All are the Chief of Staff's.

| Decision | Where it applies |
| --- | --- |
| Radio-Q1, revised: the ids stay `myst-radio-<line>` and follow the lines. After any patch, `aria-owns` names exactly the ids the group's radios have at that moment, in order. Stable ids are out of scope. | Goal, page, scenario S4 |
| Radio-Q2: use the requirement that covers radio groups; a new one only if none exists. | MDEXT-005 exists: it gains S4 |
| Radio-Q3: a unit or host test adds then removes one line above a radio group by patches and checks `aria-owns`. It fails before the fix, and the red output is kept in `evidence/`. | Tests 1 and 2, Evidence |
| The test checks after each patch, not only at the end. | Tests 1 and 2 |
| Radio-Q4, revised: do not wait for CR-625. Run after CR-619, before CR-624 and before `part-a-steps-2-and-3`, never beside another Driver on `contentMorph.ts`. | Order |
| Second stale path: after any sequence of patches, ids and `aria-owns` equal those of a fresh load. `applyDelta` also updates `recorded.key`. A test covers "add a line, then a patch that carries the group and removes the line". | Page, tests 1 and 2 |
| The Chromium test file joins a suite that CI runs with Chromium. | Continuous integration |
| The new scenario is S4, after S3, with a kind and a title in the project's form. It is the rule; the SHALL sentence stays. | Requirement |
| Changelog: one `fix:` line naming the pull request. | Changelog |

## Order

- After CR-619 (edit mode and diagrams near the viewport).
- Before `part-a-steps-2-and-3`, which also changes `contentMorph.ts`, and before CR-624 (requirement
  texts, part 4).
- Never at the same time as another Driver on `src/page/modules/contentMorph.ts`.
- It does not wait for CR-625 (the radio example of the home page), which changes nothing in `src/`. The
  three rules above still hold.

CR-621 rewrites the requirement texts of `markdown-extensions`, MDEXT-005 included. If it has landed, keep
its wording and add S4 to it.

## Out of scope

- Ids that do not depend on the line number.
- The other known differences of the edit equality tests (front matter, the `eq` role, the shipped
  documents): their marks stay.
- How a radio group looks, how an option is selected, and which items form a group. No rendered syntax
  changes, so the writing skill stays as it is.
- `src/page/features/threadChange.ts` and `src/core/render/attributeShift.ts`: they already renumber
  `aria-owns`. See the question below for what follows a comment change.

## Evidence

In the CR's `evidence/` folder:

- The red output of tests 1 and 2 before the fix, with the stale and the expected ids: path 1 and
  sequence A on the old code, path 2 and sequence B with only point 1 of the fix. Then the same tests
  green at the final head.
- The edit equality run of the `blocks` document, in the page and in the Studio, with its former to-dos
  passing as ordinary tests (`npm run test:equality` with `STUDIO_REQUIRE_CHROMIUM=1`).
- The `visual` job of the pull request at its final head: its log shows the tests of
  `contentPatchDeltaInChromium` run, not skipped. Its duration, before and after.
- `just requirements-lint`, `just check` and `just preflight` green. On Windows `just preflight` runs only
  the static and security stages, so the four visual jobs of the pull request must be green at its head.

## Question for the Chief of Staff

1. **Who fixes the same kind of stale record after a comment change?** When a comment is added or removed,
   `applyThreadChange` renumbers the page but does not tell the records of `contentMorph.ts`. If a later
   full patch then brings a block back to its former lines, the page believes it has not moved and writes
   nothing. Even an ordinary paragraph keeps a wrong `data-line`, and an edit writes at that line. This
   was seen by imitating the renumbering on a small page in Chromium, not yet in the Studio. The decided
   fix covers `applyDelta` only. Recommended: a separate change request that first reproduces it in the
   Studio, because it concerns every block, not radio groups. Until you answer, it is out of scope here,
   and the rule of this change covers sequences of content patches without a comment change between them.
