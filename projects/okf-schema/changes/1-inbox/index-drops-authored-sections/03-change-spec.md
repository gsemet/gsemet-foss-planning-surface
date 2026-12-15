# index: keep the hand-written text of an index, change only its entries

Code described: `main` ced5465 (okf-schema 0.19.0 plus the OKF 0.3 change). Decisions:
`02-answers.md` (index-keep-Q1 to Q3). Points the answers leave open are marked "(open question N)"
and listed at the end, each with a proposal. The proposals are not decisions.

## Goal

A person who arranges an `index.md` by hand, with a title, an introduction and sections, can run
`okf-schema index` or `okfkb update` without losing any of it. The command only touches the entries:
it refreshes those of existing concepts where they stand, adds those that are missing, and warns
about a hand-written entry whose link reaches no concept.

## Today

Run at ced5465 on a bundle with `tables/a.md`, `tables/b.md` and `sub/s.md`.

| Written by hand | After `okf-schema index` |
|---|---|
| Root: `# Root`, `Root intro.`, `## Areas` with the entry for `tables/`, `## More` with two entries | `# root` (the folder name) and one flat list: `sub`, `tables`. The introduction, both headings and the `## More` entries are gone |
| `tables/index.md`: `# Tables`, `Intro.`, `## Core` with `* [A](./a.md) - mine`, `## Other` with `* [Sub](../sub/) - other` | `# tables`, `Intro.` with `## Core` stuck to it as if it were introduction text, then A and B. `## Other`, its entry and the text `mine` are gone |

The cause is in `src/okf_schema/api.py`. `_parse_existing_index` extracts only a title (then
unused), an introduction (everything between the title and the first list, headings included) and a
map from link target to description. `_generate_index_content` then builds a new file from them. It
uses the folder name as title, or the schema `title`, and keeps the introduction only for
non-root folders without a schema.

## Words

- **Folder entry / concept entry:** a list item for a direct subfolder that holds concepts, or for a
  concept of the same folder. These are what `index` generates, with
  `_get_immediate_subdirs_with_content` and `_get_concept_files`.
- **Entry form:** a `- ` or `* ` list item made of one leading link, then optionally a separator
  (`—` or `-`) and a description, then optionally the `[type]` tag, and nothing else.
- **Hand-written text:** every other line of the file.

## What changes

### 1. An existing index is edited in place (index-keep-Q1)

`index_bundle` no longer rebuilds an `index.md` that has a body. It walks the existing body and
writes back everything that is not a generated entry, unchanged and in the same order:

- the title, in the root and in every folder;
- the introduction, in the root and in every folder;
- every section heading, at its level, and the order of the sections, including a section left
  without entries;
- paragraphs, comments, code blocks, tables and other lists, wherever they are;
- blank lines. Line endings stay as they are through `write_text_keeping_newlines`.

The root frontmatter is kept as today. Frontmatter in another folder's `index.md` is not a generated
entry either, so it is kept, and `validate` still reports it as E3. Today `index` removes it
silently.

Lines inside a fenced code block or an HTML comment are never read as headings or entries.

**New index.** When `index.md` does not exist, or its body is empty (what `okf-schema init` writes),
the result is the same as today: the folder name or the schema `title` as title, the schema
`description` as introduction, then the alphabetical list.

**Folders with a schema.** The schema `title` and `description` now only serve a new index. In an
existing one the title and introduction are kept, as answer 1 says, even if an earlier run took them
from the schema. A later change to the schema `title` or `description` therefore no longer reaches
an existing index. To take the new text, the user edits it there. The documentation says so. The
summary of a *folder entry* in the parent index is an entry: the schema still replaces it, as today.

**The placeholder.** `No concepts or subdirectories found.` is generated text. It is written as today
when the index has no entry of any kind, and that exact line is removed once the index has one.

### 2. Existing entries stay in their section (index-keep-Q2)

For each list item, `index` resolves the leading link from the folder of the index. The `#...`
anchor is ignored and the path is percent-decoded, as the W2 check does (`is_broken_link` and its
helper in `src/okf_schema/_internal/utils.py`). So `a.md`, `./a.md`, `/tables/a.md` and an encoded
name all find the same concept. For folders, `sub/`, `./sub/`, `./sub` and `sub/index.md` all find
`sub`.

- An item that reaches a concept of this folder or a direct subfolder **files** it there. It is not
  added again elsewhere.
- If the item is in entry form and its link has no anchor, it is rewritten in place, at the same
  indentation, in the form generated today: `- [title](name.md) — description  [type]` or
  `- [dir](./dir/) — summary`.
- Any other item that files a concept (numbered, `+`, several links, text around the link, an
  anchor, `sub/index.md`) is hand-written text. It is kept as written, and the concept still counts
  as filed.

What the rewritten entry says does not change:

- a description already written is kept, otherwise the concept's `description` is used. This now also
  works when the link was written `./a.md`, whose description is lost today;
- the trailing `[type]` of a concept entry is written again from the concept;
- folder summaries follow the order and the repairs described in the `index_bundle` docstring
  (schema, written summary, introduction, generic sentence).

The order of entries inside a section is open question 2, and a concept listed twice is open
question 5.

### 3. New concepts go to a default section at the end (index-keep-Q2)

A concept or subfolder that no item files gets a generated entry in a default section, placed after
all the other content of the file. If the default section already exists, the entries are added to it
and no second one is created. A user can then move an entry to another section by hand, and the next
run leaves it there.

Open question 1 covers the heading of that section, and whether an index with a single list and no
sections, which is what `index` itself generates, gets one.

### 4. An entry whose link reaches no concept is kept, with a warning (index-keep-Q3)

A hand-written item in entry form whose link reaches no concept stays exactly as written, marker and
separator included, and the command prints one line per entry on standard error:

```text
Warning: tables/index.md: entry 'Gone' links 'gone.md', which reaches no concept; kept as written
```

- "Reaches a concept" covers a concept anywhere in the bundle and any folder of the bundle that holds
  concepts. `* [Sub](../sub/) - other` in `tables/index.md` is kept, without a warning.
- The warning is printed on every run, also when the index is `unchanged`, until the entry is fixed
  or removed.
- It is printed by `okf-schema index` (also with `--quiet`, which hides only the summary line) and by
  `okfkb update`. Exit codes and the line `N updated, N created, N unchanged, N skipped` do not
  change.
- `IndexUpdate` (`src/okf_schema/_internal/models.py`) gets a field `warnings: list[str]`, empty by
  default, that holds these messages without the `Warning: ` prefix. `index_bundle` fills it and
  prints nothing.
- This adds no validation code. `validate` keeps reporting a link to a missing file as W2.

Two limits are open: what happens to a line `index` wrote itself for a concept deleted since (open
question 3), and links to a web page or to an existing file that is not a concept (open question 4).

### 5. Stable result

A second run with no change in the bundle reports every index `unchanged`, except for the case that
exists today: a folder introduction that did not exist yet when the parent index was written on the
first run.

### Example

`tables/index.md`, with concepts `a.md` and `b.md`:

```markdown
# Tables

Intro.

## Core

* [A](./a.md) - mine

## Other

* [Sub](../sub/) - other
```

After `okf-schema index`, with the proposals of open questions 1 and 2:

```markdown
# Tables

Intro.

## Core

- [A](a.md) — mine  [t]

## Other

- [B](b.md) — d B  [t]
* [Sub](../sub/) - other
```

## Where

- **Runtime.** `src/okf_schema/api.py`: `index_bundle`, `_parse_existing_index` and
  `_generate_index_content`, with the `index_bundle` docstring and a `versionchanged:: 0.20.0` note.
  `src/okf_schema/_internal/models.py`: `IndexUpdate`. `src/okf_schema/cli.py`: the `index` command
  and its help. `src/okf_schema/okfkb/cli.py`: the `update` command and its help.
- **Human documentation.**
  - `docs/source/reference/cli.md`, `## okf-schema index`: what is kept, where new entries go, the
    warning, a before/after example, and the effect on folders with a schema.
  - `docs/source/reference/kb-commands.md`, `## okfkb update`: the warning.
  - `docs/source/how-to/write-custom-schema.md`, "Schema metadata for index generation", and
    `README.md`, "Schema-aware index generation": `title` and `description` serve a new index only.
  - `docs/source/how-to/migrate-existing-docs.md`, step 6: hand-written indexes are kept.
- **Agent skills.** `skills/okf-schema/SKILL.md`, the `index` row: the same rules in short, and that
  an agent may arrange sections by hand. `skills/okfkb/references/navigation-and-maintenance.md`: a
  warning calls for fixing or removing the entry.
- **Scaffold guidance** (`src/okf_schema/data/`). Expected unaffected: the knowledge-base guideline
  only names the command that rebuilds the index. The coding agent checks and says so.
- **Requirements.** `requirements/tiers/swrs/core/SwRS-OKFSCHEMA-CORE-004.md`:
  - the normative sentence and S1 say that hand-written text is kept and only entries change;
  - new scenario S6 "Keep the hand-written text of an index": sections and introduction kept, a new
    concept in the default section, an entry that reaches no concept kept with a warning;
  - "SHALL NOT list a file that is not a concept" and S5 become a rule on the entries `index` adds,
    since a hand-written one is now kept;
  - ID, UUID and other authored fields unchanged, generated fields refreshed by `okfreq`, and an entry
    in `requirements/tiers/log.md`.
- **Feature map.** `docs/source/explanation/project-feature-coverage.md`: a line for this behaviour
  and its evidence.
- **Examples.** The checked-in indexes under `examples/` are expected to stay byte for byte the same.
  The coding agent runs `just refresh-all-examples` and reviews the diff.
- **Changelog.** Generated from the commits, not edited by hand.

**Neighbours**

- CR 108 (`108-public-specifications-okf-schema-okf-rec`, same batch) plans to write in
  `docs/spec/okf-schema.md` that the body of an index is rewritten. That sentence becomes false. The
  CR that lands second corrects it.
- `index-stale-descriptions` (inbox) will change which description an entry shows. This CR keeps
  today's rule, so the two can land in either order.

## Out of scope

- Refreshing a written description from the concept's frontmatter: `index-stale-descriptions`.
- The content, order of sources and 120-character cut of folder summaries.
- `okfreq lint` and its marked blocks in requirement indexes.
- `log.md`.
- `okfkb update --check` and `--diff`, which write the indexes although the documentation says they
  write nothing. Seen at ced5465 through `update_bundle(check=True)`, and reported to the Chief of
  Staff. This CR neither fixes it nor relies on it.

## Evidence

Tests in `tests/test_api.py` unless said otherwise, marked
`# @tests_req SwRS-OKFSCHEMA-CORE-004#S6`. Comparisons are on the whole file, not on a substring.

1. **The two reported cases.** The `tables/index.md` and the root index of "Today" keep title,
   introduction, sections and their order. The test fails at ced5465.
2. **Text outside entries.** An index with paragraphs between and after lists, an HTML comment, a
   fenced block that contains `## x` and `- [A](a.md)`, a table, an empty section and double blank
   lines: after the run, only entry lines differ.
3. **Same text with CRLF endings:** the endings are kept.
4. **Filed entries.** A concept filed in the second of three sections stays there, for each spelling
   of section 2, and is not added to the default section. The written description survives for
   `./a.md`.
5. **Items that are not in entry form** (numbered, `+`, two links, anchor) are unchanged, and their
   concept is not added again.
6. **New concept.** It lands in the default section at the end. A second new concept joins the same
   section. Once moved by hand to another section, it stays there.
7. **No concept behind the link.** The line is unchanged, `IndexUpdate.warnings` holds the message,
   also on an `unchanged` run. `* [Sub](../sub/) - other` gives no warning.
8. **CLI** (`tests/test_cli_remaining.py`, `tests/test_kb_cli.py`). `okf-schema index`, with and
   without `--quiet`, and `okfkb update` print the warning on standard error, with exit code 0 and
   the usual summary line.
9. **Schema folder.** A new index takes the schema `title` and `description`. An existing one keeps
   its own, and its entry in the parent index still shows the schema summary.
10. **New and empty index.** The output is identical to ced5465 for a missing `index.md` and for the
    one `okf-schema init` writes. The placeholder disappears when the first concept arrives.
11. **Stability.** In every case above, a second run reports `unchanged`.
12. **Shipped examples.** On a copy of `examples/ai-llm-knowledge-base` and of
    `examples/okfkb-hw-knowledge-base` taken from the repository at the head under test,
    `index_bundle` reports every index `unchanged`.
13. **Installed product** (`tests/test_acceptance_core.py`). Arrange an index by hand, add a concept,
    run the installed `okf-schema index` twice: the text is intact, the entry is added, and the
    second run changes no file.
14. **Existing tests.** They pass unchanged, except those that encode a replaced rule. Two depend on
    the answers: `test_index_bundle_drops_entry_of_a_folder_without_markdown` (open question 3) and
    `test_index_bundle_keeps_the_later_line_of_two_subdirectory_spellings` (open question 5). Tests of
    the private helpers may follow the new code. The hand-back lists every changed test with its
    reason.
15. `just preflight` passes and its generated diffs are reviewed.

The result does not depend on the host, so there is no host matrix. The tests run on the systems of
the existing CI.

## Questions for the Chief of Staff

1. **What is the default section called, and does a plain list need one?** The answer says "a default
   section at the end" without a name. The indexes `index` generates have one list under the title and
   no section.
   Proposal: `## Other`, at the level of the last heading that holds entries. An index whose only list
   is directly under its title gets no heading: that list is its default section. An existing section
   named `Other` is used as the default one, wherever it stands.
2. **In what order are the entries of a section?** Today the single list is alphabetical.
   Proposal: an existing entry never moves, and a new one is inserted in the default section before
   the first entry that sorts after it. A generated list stays alphabetical, and an order chosen by
   hand is respected.
3. **What happens to the entry of a deleted concept?** Today it disappears. Answer 3 covers a
   "hand-written" entry, but nothing in the file tells a line written by `index` from one written by
   hand.
   Proposal: keep every such entry, with the warning, and let the user delete it. Nothing is lost, but
   each deleted or renamed concept leaves a line to remove. This also keeps the entry of a folder that
   no longer holds concepts, which CR 102 drops. The alternative is to remove a line that has exactly
   the generated form (`- [title](x.md) — text  [type]`), at the risk of removing a description
   written by hand.
4. **Does a link to a web page, or to an existing file that is not a concept (`README.md`), give the
   warning?** Read literally, answer 3 says yes: it reaches no concept.
   Proposal: no warning for either, because the link works and the author meant it. Only a target that
   does not exist, or a folder without concepts, gives one.
5. **What if the same concept is listed twice?** Today the entries are merged, and for two spellings
   of one folder the later line wins (CR 102). Answer 2 says a filed entry stays where it is.
   Proposal: keep both when they are in different sections, each with its own description. Within one
   section, keep today's rule.
