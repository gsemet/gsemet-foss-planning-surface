# index: refresh every entry's description at each run

Code described: `main` ced5465 (okf-schema 0.19.0 plus the OKF 0.3 change). Decisions:
`02-answers.md` (index-desc-Q1 and Q2). Points the answers leave open are marked "(open question N)"
and listed at the end, each with a proposal. The proposals are not decisions.

## Goal

A person who changes the `description` of a concept, or the introduction of a subdirectory's
`index.md`, finds the new text in the index entries after the next `okf-schema index` or
`okfkb update`. They no longer have to delete the old line first.

In return, the text of an entry belongs to the tool: text edited by hand inside an entry is
overwritten. Hand-written content goes in the titles, introductions and sections of an index, which
the CR `index-drops-authored-sections` protects (index-keep-Q1).

## Today

Run at ced5465. First run with `a.md` holding `description: first` and `sub/index.md` holding the
introduction `Intro one.`:

```markdown
- [A](a.md) — first  [t]
- [sub](./sub/) — Intro one.
```

After changing them to `second` and `Intro two.`, a second run reports the root `index.md`
`unchanged` and both lines keep the old text.

The cause is in `src/okf_schema/api.py`. `_parse_existing_index` reads the descriptions already
written, and `_generate_index_content` prefers them:

- for a concept, `preserved.get(rel_path, info.description)`;
- for a subdirectory, the written summary, unless it is the exact generic sentence or
  `_is_damaged_summary` recognises a link copied by an old version.

OKF 0.3 section 8 says: "Entries SHOULD include the `description` from the frontmatter of the linked
concept."

## What changes

### 1. Concept entries (index-desc-Q1)

At every run, the description of a concept's entry is the `description` in its frontmatter. The text
already in the entry is never read. The form stays `- [title](name.md) — description  [type]`.

- A `description` that ends with `[...]` is written whole, followed by the `[type]` tag.
- A concept with no `description`, or an empty one, gets an entry without one:
  `- [title](name.md)  [type]`. Text written there by hand is overwritten too. This is the literal
  reading of "always" (open question 1). `validate` already reports the missing field (W1).
- A `description` of several lines is written on one line (open question 2). Today the first run
  writes it on several lines, which breaks the entry, and the second run drops all but the first
  line. Reusing the frontmatter at each run would bring the broken form back for good.

### 2. Subdirectory entries (index-desc-Q2)

At every run, the summary of a `./<dir>/` entry is computed again. The order becomes:

1. the schema `x-okf-summary`, else its `description` cut at 120 characters, when all concepts of
   `<dir>` share one type with a schema. Unchanged;
2. the introduction of `<dir>/index.md`;
3. the generic sentence ``Auto-generated index for concepts in `<dir>`.``, when there is no
   introduction (open question 1).

The step "summary already written in the parent index" disappears. This replaces the part of CR 57
that kept such a summary (index-links-Q1, Q2, Q5 and Q14). Its other rules stay: the whole text
before the first list, on one line, links rewritten for the parent index, cut at 120 characters
without splitting a link, never a list entry or a heading.

Two consequences:

- A summary damaged by an old version, and a generic one, are still repaired, since every summary is
  computed again. The detection code has no use any more.
- A schema with neither `x-okf-summary` nor `description` does not count as a schema summary: the
  introduction is used. Today such a subdirectory gets an empty summary,
  `- [sc](./sc/) — `, even when its index has an introduction.

### 3. What does not change

- Which entries exist, their order, their title, their link and their `[type]` tag.
- The frontmatter of the root index, and the title and introduction of each index. Keeping
  hand-written ones is the other CR.
- Exit codes, options and the line `N updated, N created, N unchanged, N skipped`. No message says
  that a hand-written description was replaced. The file is counted as `updated`.
- The root is processed before its subdirectories. On the first run of a new bundle, an introduction
  is picked up only if the subdirectory `index.md` already exists.
- A run with no change in the bundle reports every index `unchanged`, except for that first-run case.

### Example

`tables/` holds `a.md` with `description: Orders, one row per order.` and an `index.md` whose
introduction is now `Tables of the sales domain.`

| Entry before | After `okf-schema index` |
|---|---|
| `- [A](a.md) — my own words  [table]` | `- [A](a.md) — Orders, one row per order.  [table]` |
| `- [tables](./tables/) — Old introduction.` | `- [tables](./tables/) — Tables of the sales domain.` |

## Link with `index-drops-authored-sections`

Both CRs change the same functions, so they cannot be coded in parallel without a conflict.

**Order.** Proposal: that CR lands first (open question 3). Until it does, `index` also erases the
titles and sections where answer 1 sends hand-written content. At ced5465, an introduction in a
subdirectory index without a `# ` title is also erased by the first run. With this CR alone, the next
run would then replace it in the parent index by the generic sentence.

**If that CR landed first**, this one changes two of its rules, in the code, its documentation and its
tests:

- "a description already written is kept" becomes: the description of an item in entry form is
  always refreshed, in place;
- a concept filed in two sections shows the same description in both, whatever is decided on its open
  question 5.

What it calls hand-written text is not touched: a numbered item, an item with several links or with
an anchor, an entry that reaches no concept, or a link to a folder elsewhere such as
`* [Sub](../sub/) - other`.

## Where

- **Runtime, `src/okf_schema/api.py`.**
  - `_generate_index_content`: the concept entry uses `info.description`, and the subdirectory entry
    always calls `_get_subdir_description`, which already applies the order of section 2.
  - `_parse_existing_index`: stops returning `descriptions`. `_is_damaged_summary`,
    `_subdir_entry_key` and the `preserved_descriptions` argument are removed if nothing else uses
    them at this CR's base. `_subdir_entry_key` may serve the other CR.
  - `index_bundle` docstring: the new order of sources, and a `versionchanged:: 0.20.0` note.
- **CLI help.** `index` in `src/okf_schema/cli.py` and `update` in `src/okf_schema/okfkb/cli.py`: one
  sentence saying that entry descriptions come from the concepts and replace edited text.
- **Human documentation.**
  - `docs/source/reference/cli.md`, `## okf-schema index`: a paragraph on concept descriptions. In
    "Subdirectory summaries", remove point 2 and the closing "Limit" paragraph, which tells the user
    to delete the line by hand. Say where hand-written content goes, and what the first run after the
    upgrade replaces.
  - `docs/source/reference/kb-commands.md`, `## okfkb update`: the same rule in one sentence.
  - `docs/source/how-to/migrate-existing-docs.md`, step 6: before the first run on an existing
    bundle, move text written only in an index entry to the concept's `description` or to the
    subdirectory's introduction.
  - `docs/source/reference/validation-codes.md`, W2: "it repairs the line" stays true. Checked, not
    changed.
  - `README.md` and `docs/source/how-to/write-custom-schema.md`: their schema sections stay true.
- **Agent skills.**
  - `skills/okf-schema/SKILL.md`, the `index` row: replace "a subdirectory summary already written is
    kept" by the new rule. An agent edits the concept or the introduction, never the entry.
  - `skills/okfkb/references/navigation-and-maintenance.md`: the same instruction in one line.
- **Scaffold guidance** (`src/okf_schema/data/`). Expected unaffected: the index that `okfkb init`
  writes has no entries, and the guideline only names the command. The coding agent checks and says so.
- **Requirements.** `requirements/tiers/swrs/core/SwRS-OKFSCHEMA-CORE-004.md`:
  - S1: "authored descriptions remain intact" becomes: entry descriptions follow the concepts and the
    introductions;
  - S3: it applies to every parent entry, not only a missing, generic or damaged one, and "other
    authored summaries are kept as written" is removed;
  - a new scenario with the next free number, "Refresh the description of existing entries": a
    changed `description`, a changed introduction, and text edited by hand in an entry;
  - ID, UUID and other authored fields unchanged, generated fields refreshed by `okfreq`, and an entry
    in `requirements/tiers/log.md` that names the CR 57 rule it replaces.
- **Feature map.** `docs/source/explanation/project-feature-coverage.md`: a line for this behaviour
  and its evidence.
- **Examples.** A trial of the new rule on copies of `examples/ai-llm-knowledge-base` and
  `examples/okfkb-hw-knowledge-base` changed no index. The coding agent runs
  `just refresh-all-examples` and reviews the diff.
- **Changelog.** Generated from the commits, not edited by hand. Open question 4 covers the commit
  type.
- **CR 108** (`108-public-specifications-okf-schema-okf-rec`, same batch) plans a known gap, "an
  existing entry keeps its old text". This CR closes it. If 108 landed first, this CR removes the
  line from `docs/spec/okf-schema.md`.

## Out of scope

- Titles, introductions, sections, and entries that reach no concept: `index-drops-authored-sections`.
- `okfreq lint` and its marked blocks in requirement indexes.
- Filling a missing `description` in a concept from the text of an old entry.
- `okfkb update --check` and `--diff`, which write the indexes although the documentation says they
  write nothing. Already reported to the Chief of Staff with the other CR. It weighs more here: such a
  "dry run" would overwrite text edited in an entry. This CR does not fix it.

## Evidence

Tests in `tests/test_api.py` unless said otherwise, marked with the new scenario of
`SwRS-OKFSCHEMA-CORE-004`. They compare whole entry lines, not substrings.

1. **The reported case.** Index, change `description: first` to `second`, index again: the entry says
   `second` and the index is `updated`. A third run reports `unchanged`. Fails at ced5465.
2. **Introduction.** The same with a subdirectory introduction, for an entry in the root index and
   for one in a nested parent index. Fails at ced5465.
3. **Text edited by hand** in a concept entry and in a subdirectory entry is replaced, for the link
   spellings `tables/`, `./tables/` and `./tables`.
4. **Nothing to copy.** A concept whose `description` is missing, empty or removed since the last
   run, and a subdirectory whose introduction is missing or removed: the result of sections 1 and 2.
5. **Form of the description.** One that ends with `[draft]`, one with a link, and multi-line ones
   (`|`, and `>` with two paragraphs): one entry on one line, and a second run reports `unchanged`.
6. **Schema.** The schema summary still comes before the introduction. A schema with neither
   `x-okf-summary` nor `description` gives the introduction.
7. **CLI.** `okf-schema index` (`tests/test_cli_remaining.py`) and `okfkb update`
   (`tests/test_kb_cli.py`) refresh a changed description, with exit code 0 and the usual summary
   line.
8. **Installed product** (`tests/test_acceptance_core.py`). With the installed `okf-schema`: index,
   change a description, index twice. The entry is refreshed and the last run changes no file.
9. **Shipped examples.** On copies of the two example bundles taken from the repository at the head
   under test, `index_bundle` reports every index `unchanged`.
10. **Existing tests.** In a trial at ced5465 on eight test files that use `index`, seven test
    functions failed because they encode the replaced rule. They are rewritten for the new one:
    - `test_index_bundle_preserves_existing_descriptions`
    - `test_index_bundle_keeps_a_summary_without_the_damage_signature`
    - `test_index_bundle_decodes_paths_to_detect_damage`
    - `test_index_bundle_keeps_a_text_close_to_the_generic_one`
    - `test_index_bundle_keeps_type_like_tag_of_a_subdirectory_entry`
    - `test_index_bundle_keeps_summary_for_every_subdirectory_spelling`
    - `test_index_bundle_keeps_the_later_line_of_two_subdirectory_spellings`

    `test_parse_existing_index_subdirectory_keys` follows the private helper it tests. The hand-back
    lists any other changed test with its reason.
11. `just preflight` passes and its generated diffs are reviewed.

The result does not depend on the host, so there is no host matrix. The tests run on the systems of
the existing CI.

## Questions for the Chief of Staff

1. **What if there is nothing to copy?** A concept may have no `description`, and a subdirectory no
   introduction, while the entry holds text written by hand. Read literally, the answers overwrite
   it: the concept entry loses its description, and the subdirectory entry gets the generic sentence.
   The text then exists only in the Git history.
   Proposal: keep the literal reading, so that the rule has no exception and a removed description
   disappears from the index. The alternative is to keep the written text in that case only. It loses
   nothing at the upgrade, but a description removed from a concept stays in the index for ever.
2. **How is a description of several lines written in an entry?**
   Proposal: whole, on one line, with line breaks replaced by spaces and no cut. The alternative is
   the first line only, which is what a second run leaves today.
3. **In what order do the two index CRs land?** The specification of `index-drops-authored-sections`
   says that either order works.
   Proposal: that one first, then this one stacked on it, both in the same release, so that
   hand-written content has a safe place before entries are overwritten.
4. **Is this a breaking change for the release notes?** The first run after the upgrade replaces text
   that 0.19.0 promised to keep.
   Proposal: yes. The commit carries `!` and a `BREAKING CHANGE:` section that says to move such text
   to the concept's `description` or to the subdirectory's introduction before running `index`.
