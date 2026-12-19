## Summary

The requirements base mixed GitHub Flavored Markdown with the Studio's own syntax inventions, copied the 16 e2e groups as scopes, and carried 672 retired requirement files. This restructures it so a person and an agent can both use it: a `gfm` scope that holds only what GitHub renders or documents, 13 scopes by product area, clean ids, and written guidelines with an advisory wording check.

## Deliverables

| Before | After |
| --- | --- |
| 16 scopes copied from the e2e groups | 13 scopes: `gfm`, `markdown-extensions`, `myst`, `diagrams`, `frontmatter`, `preview`, `editing`, `tables`, `review`, `workspace`, `trust`, `embed`, `delivery` |
| 1,337 requirement files (672 retired, 665 in force) | 671 in-force requirement files, ids restarted at 001 per tier and scope |
| `gfm` mixed GitHub and Studio syntax | `gfm` pure; radio lists, colour spans, legacy bold alert markers and checkboxes outside list items are in `markdown-extensions` (alerts and footnotes stay in `gfm`) |
| No written rules on how a requirement is worded | Scopes, conformance note, identifiers, structure, statement, user need and title rules, with one StRS and one SwRS example, in `requirements/guidelines/project.guidelines.md` |

- `requirements/id-mapping-2026-12.md` and `.csv`: every old id, scenario and scope mapped to its new one, with the reason; the "Hand changes" section lists everything the script did not do.
- `scripts/requirements_renumber.py`: the one-time clean start, plus `--check` (no loss, every citation rewritten) and `--apply-mapping` for a branch already in flight.
- `scripts/check_requirement_wording.py`, run by `just requirements-lint`: advisory warnings (one SHALL, 60 words, no code or pixel or millisecond value in a title or description, 70-character titles, no imperative title); `--strict` blocks only the first two, for the follow-up that rewords the texts.
- Six splits: StRS-GFM-002, SwRS-GFM-009, SwRS-GFM-016, SwRS-GFM-021, StRS-CODE-001, SwRS-CODE-039, each part in its own scope; the parts of three splits are related by `relates_to` links (eight entries), the others point to their parent in `derives_from`.
- The requirements site reads its area titles from a committed scope map, shows `delivery` apart from the product area cards.

## Blast radius

Grade: 3. About 2,600 files change (every marker and citation of an id, 672 deleted requirement files), and ids are renumbered, so history (changelog, release notes, issues) is read through the mapping file. A revert restores the previous files, but a branch in flight must use `--apply-mapping` after the merge.

## Autonomous decisions

- SwRS-CORE-090 goes to `delivery` (beyond the named list), as a project requirement.
- Six `rendering-core` requirements go to `gfm` as CommonMark rendering; SwRS-CORE-077 (table tints) is a borderline case.
- Retired ids cited in code are resolved by hand to their successor, listed under "Hand changes".

## Known gaps

- The wording check reports 683 advisory warnings on the existing texts (the follow-up rewords them and makes two rules blocking).
- SwRS-GFM-004 (table tints) and SwRS-GFM-012 (dark code background by a setting) stay in `gfm` as the requirements brief names them, though `gfm` should hold no display setting: the owner decides.

<details>
<summary>Details</summary>

## Changes

- `requirements/config.yml`, `requirements/tiers/`, the id mapping, the project guidelines, the glossary, the constitution (a dated one-time exception for the deletion and renumbering), `AGENTS.md`, `CONTRIBUTING.md`, `docs/how-we-test.md`.
- Every `@implements_req`, `@tests_req`, `@accepts_req` marker and id citation in `src`, `test`, `scripts`, `docs`, `skills` and `.agents`, rewritten under the mapping.
- `test/site/requirementsViewer/scopes.ts` and the model; fixtures follow.

## Evidence and lists for review

No loss, every citation rewritten (`scripts/requirements_renumber.py --check` on the `okfreq trace` at the base and at the head): 665 requirements in force at the base, 671 at the head (six split parts); marker lines 9,536 to 9,556 (the added lines are the hand markers on split parts); 1,976 files and 13,418 citations compared; 52 hand changes matched, all listed under "Hand changes" of `requirements/id-mapping-2026-12.md`. Not provable by this check: new files of this change (read in review), history files (left as they are by design), ids outside the repository.

Wording check at the head: 671 requirements, 683 advisory warnings: 261 `description-length`, 154 `one-shall`, 197 `title-length`, 65 `implementation-detail`, 6 `title-imperative`. The parts of the six splits get none.

`gfm` after the change, each with what it renders (GFM spec 0.29 section or GitHub page) and its deviation:

| Id | Renders | Deviation |
| --- | --- | --- |
| StRS-GFM-001, 002 | fenced code blocks (spec 4.5), diff highlighting and copy of the code | none |
| StRS-GFM-003 | the GFM constructs as on GitHub | none |
| SwRS-GFM-001, 002, 003, 005, 006 | CommonMark blocks and inline code (spec 4, 6), wrapping, right-to-left text | none |
| SwRS-GFM-004 | pipe table tints (spec 4.10, extension) | display setting, see below |
| SwRS-GFM-007, 008, 009 | fenced code highlighting, diff blocks | none |
| SwRS-GFM-010, 011 | copy button on code blocks | none |
| SwRS-GFM-012 | code block background | display setting, see below |
| SwRS-GFM-013 | autolinks (spec 6.9 extension) | bare e-mail addresses are not linked |
| SwRS-GFM-014 | strikethrough (6.5), footnotes (GitHub), pipe tables (4.10) | a single `~x~` pair stays literal |
| SwRS-GFM-015 | GitHub alerts end with their block quote | none |
| SwRS-GFM-016 | task list items (5.3) | none |
| SwRS-GFM-017 | raw HTML tables (6.6) | the tagfilter is replaced by the sanitizer allow-list |

`markdown-extensions`: StRS-MDEXT-001 (legacy bold alert markers as admonitions, coloured spans with safe colours; reworded in this change, approved, see "Approved requirements changed"), StRS-MDEXT-002 (radio choices), SwRS-MDEXT-001 to 006 (legacy bold markers, task markers outside list items, toggling a checkbox in a table cell, colour spans, radio list, choosing an option).

The `rendering-core` and `code-blocks` moves, the six splits with the old scenario or path and its new place, and the eight `relates_to` entries are in `requirements/id-mapping-2026-12.md` (reasons per row; scenario rows per split) and in the log entry.

Open points for the owner: SwRS-GFM-004 (table tints) and SwRS-GFM-012 (dark code background by a setting) sit in `gfm` as the requirements brief names them, though `gfm` should hold no display setting; the owner decides whether they move to `preview`.

## Human decisions

The owner decided the 13 scopes, the clean start with a committed mapping, the six splits and the title and statement rules.

## Approved requirements changed

The 16 approved StRS keep `approved` with new ids and a new `approved_at`; the owner's review is requested. The two parts of the GFM-002 split change meaning, and StRS-MDEXT-001 is reworded: it now covers only the Studio's additions (legacy bold alert markers and coloured spans with safe colours), no longer GitHub alerts, footnotes, details, kbd and HTML tables (those are in `gfm`, StRS-GFM-003). It keeps `approved` and its `approved_at`: the owner re-approves it before the merge (the merge stays the owner's word).

| Old id | New id |
| --- | --- |
| StRS-CORE-001 | StRS-PREVIEW-001 |
| StRS-GFM-002 (split) | StRS-GFM-003 and StRS-MDEXT-001 |
| StRS-DIAG-001 / DIAG-006 | StRS-DIAG-001 / DIAG-002 |
| StRS-LAYOUT-001 / LAYOUT-003 | StRS-PREVIEW-004 / PREVIEW-005 |
| StRS-BLOCK-003 / 011 / 025 | StRS-EDIT-003 / 006 / 009 |
| StRS-PALETTE-015 | StRS-EDIT-015 |
| StRS-TABLE-001 | StRS-TABLE-001 |
| StRS-REVIEW-001 / 003 / 012 / 015 | StRS-REVIEW-001 / 002 / 004 / 005 |
| StRS-TRUST-015 | StRS-TRUST-007 |

## Impacts

No visual change; the requirements site shows the 13 scopes with `delivery` apart.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_requirements_renumber.py`, `test_check_requirement_wording.py`, scope-map test; verified at `4ddfa49`
- [x] Requirements: bundle restructured, markers followed, `just requirements-update`; verified at `4ddfa49`
- [x] Changelog: No user-facing change
- [ ] Local gates not rerun at `4ddfa49` (CI is the proof); at `cbbb791` (carried from `8df179f`, same patch on the new base): `just check` passed (17 steps); `requirements-ids-check` and `check-no-merge-commits` passed; `requirements_renumber.py --check` passed
- [x] Review: inspector approved at `6e9fbcd`, committed as `4ddfa49`
- [x] CI green at `4ddfa49`

</details>
