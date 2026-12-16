# A radio group keeps naming its own options when lines move above it

Code references are to `main` at `230f888f`. Other changes may land first (see "Order"), so the Driver
reads the files and the requirement again at the starting head.

## Goal

A reader who uses a screen reader opens a long document in the preview. It holds a list that mixes
checkboxes and radio options. Someone adds a line above that list. The radio group must still own its
own options, as it does when the preview is opened again. Today it can name elements that no longer
exist, or the wrong option, until the group is rendered again.

## The defect

- In a list that mixes radio options with other items, the group is an empty element
  `span.myst-radio-group[role=radiogroup]`, and its `aria-owns` lists the ids of its options
  (`src/core/render/radioGroups.ts`). A list made only of radio options carries the role itself and has
  no `aria-owns`: it is not affected.
- The id of an option is `myst-radio-<line>`. In a long document, an edit sends only the changed part;
  the page keeps the blocks below it and renumbers them in place
  (`shiftSubtreePositions`, `src/page/modules/contentMorph.ts:231`).
- That function renumbers `id`, `aria-controls`, `aria-labelledby` and `data-myst-radio-group`. It
  leaves out `aria-owns`.

Reproduced by calling the `applyDelta` of `main` on a small fake page with options at lines 10 and 11:

| Step | Ids of the options | `aria-owns` |
| --- | --- | --- |
| start | 10, 11 | 10, 11 |
| one line added above | 11, 12 | **10, 11** (stale) |
| that line removed | 10, 11 | 10, 11 (right again) |

**Trap for the test:** after the line is removed, the stale value is right again. A check made only at the
end passes on the broken code, so `aria-owns` is checked after each patch.

## What changes

### Page: `src/page/modules/contentMorph.ts`

`shiftSubtreePositions` also renumbers `aria-owns`, every id of the list, in the same order. The existing
pattern for radio ids already replaces each id of a space-separated value, so it needs no change.

Suggested way, the Driver's choice: the two other places that renumber these ids, `src/page/features/threadChange.ts`
and `src/core/render/attributeShift.ts`, already use the shared list `IDENTIFIER_ATTRIBUTES` of
`src/core/comments/threadChangeLines.ts`, which holds `aria-owns`. Using it here too avoids a second list
that can fall behind. It also holds `aria-describedby` and `for`; the values the function rewrites stay
limited to tab and radio ids. If the import boundaries or the performance checks refuse it, add
`aria-owns` to the local list.

The ids themselves keep their form, `myst-radio-<line>`.

### Tests

1. **Unit test, no browser**, in `test/page/modules/contentMorph.test.ts`: a kept block holds a mixed list.
   `applyDelta` with `suffixLineDelta: 1`, then with `-1`. After each, `aria-owns` equals the ids of the
   group's options, in document order. It runs everywhere, in `just check` too.
2. **Rendered document**, in `test/page/contentPatchDeltaInChromium.test.ts`: a long document with a mixed
   list in its last third is rendered. One line is added above the list, then removed, as two patches on
   the same page. The test asserts that each edit gives a delta and that the group is in the kept part
   after the change; otherwise the group is rebuilt and the test proves nothing. After each patch,
   `aria-owns` equals the ids of the options in order, and equals the value of a fresh load. Without
   Chromium this file is skipped, so run it with `STUDIO_REQUIRE_CHROMIUM=1`.
3. **Edit equality tests**: in `test/page/editEqualityCorpus.ts`, remove `RADIO_SHIFT`,
   `withKnownDivergences` and its use on the `blocks` document. These cases are to-dos today because of
   this defect; they become ordinary tests in the page run and in the Studio run
   (`test/page/` and `test/host-web/editEqualityInChromium.test.ts`). Nothing else sets the `knownDivergence` field
   today: if that still holds, remove it and its read in each of the two test files. A to-do hides any failure: if one of these cases
   still fails for another reason, report it, do not mark it again.

Tests 1 and 2 fail on the code before the fix, at the check that follows the added line.

### Requirement: `SwRS-MDOKFSTUDIO-MDEXT-005`

"A radio choice list renders as a radio group" (`requirements/tiers/swrs/markdown-extensions/`) covers
radio groups. Its scenario S2 says that a mixed list is owned through `aria-owns`, but nothing says what
happens after an edit. So the rule is added to it, and no new requirement is created.

- Add a scenario after the last one (S4 today), in the frontmatter `scenarios:` and in the body:
  - GIVEN a rendered list that mixes checkbox items and a radio group
  - WHEN an edit adds or removes lines above the list and the preview is patched
  - THEN the `aria-owns` of the group lists exactly the ids of the radios of that group, in order, as in
    a page loaded after the edit
- Put `@implements_req` at `shiftSubtreePositions`, and `@tests_req ...#S4` at tests 1 and 2. The edit
  equality tests keep their markers (`SwRS-MDOKFSTUDIO-WORK-015#S11` and `#S13`).
- Run `just requirements-update`, commit what it generates, and add a dated entry to
  `requirements/tiers/log.md`.
- If the starting head already states the rule, only the scenario is added.

### Changelog

One `fix:` line under "Unreleased" in `CHANGELOG.md`, naming the pull request. For example: "fix: in a list
that mixes checkboxes and radio options, the radio group still names its own options to assistive
technology after lines are added or removed above it (PR #NNN)".

## Decisions

| Decision | Where it applies |
| --- | --- |
| Radio-Q1: after any patch, the `aria-owns` of every radio group lists exactly the ids of the radios of that group, in order. A shift of lines never changes the ids of the radios of a group that did not change. | Page, tests, scenario S4. The second sentence: question 1. |
| Radio-Q2: read the requirement that covers radio groups against the code; add a scenario if it states the rule, otherwise add the rule to it; a new one (`okfreq new`, `proposed`) only if none exists. | MDEXT-005 exists and does not state the rule: the rule is added to it. |
| Radio-Q3: a unit or host test renders a document with a radio group, adds then removes one line above it by patches, and checks `aria-owns`; it fails before the fix; the red output is kept in `evidence/`. | Tests 1 and 2, Evidence. |
| Radio-Q4: in the stack after CR-625, never at the same time as another Driver on the radio code. | Order. See question 2. |
| Changelog: one `fix:` line naming the pull request. | Changelog. |

## Order

This change goes in the stack after CR-625 (the radio example of the home page). No other Driver works on
the radio code at the same time. CR-621 and CR-624 rewrite requirement texts, MDEXT-005 and WORK-015 among
them: keep their wording and add to it.

## Out of scope

- The other known differences of the edit equality tests (front matter, the `eq` role, the shipped
  documents): their marks stay.
- How a radio group looks, how an option is selected, and which items form a group. No rendered syntax
  changes, so the writing skill stays as it is.
- The other two places that renumber ids: they already handle `aria-owns`.

## Evidence

In the CR's `evidence/` folder:

- The output of tests 1 and 2 on the code before the fix, red at the check after the added line, with the
  stale and the expected ids; then the same tests green at the head.
- The edit equality run of the `blocks` document, in the page and in the Studio, with its former to-dos
  passing as ordinary tests (`npm run test:equality` with `STUDIO_REQUIRE_CHROMIUM=1`; in CI, the visual
  jobs run it).
- `just requirements-lint`, `just check` and `just preflight` green. On Windows `just preflight` runs only the
  static and security stages, so the visual jobs of the pull request must be green at its head as well.

## Questions for the Chief of Staff

1. **Radio-Q1, second sentence: may the ids follow the line numbers?** It says that a shift of lines never
   changes the ids of an unchanged group. In the code they are `myst-radio-<line>`, so they change with
   every shift, and a fresh load gives the new ones. Recommended: the group keeps the same radios in the
   same order, their ids follow the lines, and `aria-owns` follows the ids. This specification is written
   that way. Ids that never change would need another id scheme in the renderer, the host and the page:
   a much larger change.
2. **Radio-Q4: is the wait for CR-625 still wanted?** The reason given is that it touches the same radio
   code, but its specification changes nothing in `src/` and leaves the radio requirement as it is.
   CR-625 itself waits for part 4 of the requirement rewrite. Recommended: let this fix start without
   CR-625, still never beside another Driver on the radio code. Until you answer, the order stays as decided.
