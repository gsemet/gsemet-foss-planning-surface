# init and new: write OKF 0.3 provenance, not timestamp

Code described: `main` at ced5465, which targets OKF 0.3 and still reads 0.2 and 0.1 bundles.
The request was written against OKF 0.2. Its subject is unchanged; the fields are now those of
OKF 0.3, as the answers say.

## Goal

A person or an agent who starts a bundle with `okf-schema init` and adds a concept with
`okf-schema new` gets the OKF 0.3 fields from the start:

- the schema they copy from describes `generated`, `verified`, `status`, `stale_after` and
  `sources`, and no longer the superseded `timestamp`;
- a new concept already says when it was written, and the tool reminds them to say who wrote it.

## Today

Seen by running the code at ced5465:

- `okf-schema init` writes `okf_version: "0.3"` in `bundle/index.md`. Beside it,
  `bundle/_schema/_base.schema.yaml` declares `timestamp` and none of the five fields above.
- `okf-schema new` writes `type`, `title`, `description` and `tags`. `okf-schema validate` then
  reports W3 (no `generated.at`) on the file the tool has just made.
- In a 0.3 bundle, a concept with `generated.at` and no `generated.by` gets W22 and not W3. The
  result is the same when `by` is missing, is `""`, or is an empty YAML value.
- `_base.schema.yaml` applies to a concept only when the schema of its type refers to it with
  `$ref`. When it does and `by` is declared as a string, an empty YAML value (`by:`) is an error
  (E4), and a missing `by` or `by: ""` is not.

## Decisions taken

| Answer | Decision |
|---|---|
| scaffold-ts-Q1 | In the scaffold schema, `timestamp` is replaced by the OKF 0.3 fields: `generated` (`by`, `at`), `verified`, `status`, `stale_after`, `sources`. |
| scaffold-ts-Q2 | `okf-schema new` writes `generated.at` with the current time. `by` stays for the author to fill in, and a warning reminds them. The CR goes to the running batch, batch-02. |
| scaffold-ts-Q3 | Both give the warning: `validate` and `lint` (W22, in bundles that declare 0.3), and one help line printed by `okf-schema new` when it creates the file (stderr, exit code 0, kept by `--quiet`). |
| scaffold-ts-Q4 | `new` leaves `by` as `by: ''`, a visible empty value to fill in. |
| scaffold-ts-Q5 | The scaffold schema allows only `draft`, `stable` and `deprecated` for `status`, as the `okfkb` base schema. Any other value is an error (E4) for the types that use the base schema. |

## What changes

### 1. The schema written by `okf-schema init`

In `src/okf_schema/cli.py`, the schema text of `init` loses the `timestamp` property and gains
five properties. Each has a `description` that says what the field is for, in the style of the
properties already there.

| Property | Shape | What the description says |
|---|---|---|
| `generated` | mapping with `by` and `at`, both strings | who or what wrote the content, and when it last changed in a meaningful way; `by` is an actor, `<producer>/<version>` or `<scheme>:<id>` such as `human:<id>` |
| `verified` | list of mappings with `by` and `at`, or one such mapping | who confirmed the content, and when |
| `status` | string, `enum: [draft, stable, deprecated]` | where the concept is in its life, with the three values |
| `stale_after` | string, a date or a date-time | when the content must be checked again; left out when unknown |
| `sources` | list of mappings, or one such mapping; keys `resource`, `id`, `title`, `author`, `usage_count`, `last_modified`, `usage_window` | what the concept was derived from; `resource` is a URL, a path in the bundle, or a description of a scope |

Rules for the text:

- A missing `generated.by`, an empty one (`""`), a date without a time, a date written without
  quotes, and one mapping in place of a list are accepted, as OKF 0.3 reads them. No key inside
  these fields is `required`. The descriptions say which keys OKF 0.3 requires: `by` in
  `generated`, and `resource` in a `sources` entry.
- `status` is the one field limited to a list of values. The validator itself has no finding for
  an unknown `status`: the E4 comes from this schema, so it concerns only the types whose schema
  refers to it. A project that needs another value widens the list in its own file.
- `by:` with nothing after it stays an error (E4), because `by` is a string. This is why `new`
  writes `by: ''`.
- Nested mappings accept unknown keys, as the top level does.
- The rest of the file stays as it is: `required: [type]`, `additionalProperties: true`, `links`,
  `backlinks`, `resource`.

`init` still refuses an existing target and never rewrites a schema. Bundles already created keep
their `_base.schema.yaml`. A `timestamp` in a concept is still read and reported (W8) as today.

### 2. The concept written by `okf-schema new`

`new` adds a `generated` block after `tags`. Its `at` is the current time in UTC, as
`YYYY-MM-DDTHH:MM:SSZ`, the form `okfkb` already writes. Its `by` is an empty string:

```yaml
---
type: concept
title: fresh
description: ''
tags: []
generated:
  by: ''
  at: '2026-12-15T10:00:00Z'
---
```

- `new` never fills `by` with a name: not the user's, not the tool's, not a placeholder that looks
  like a real actor.
- The block is written in every bundle, whatever `okf_version` it declares, because the answer
  makes no exception. `new` still accepts a `--path` that is not the root of a bundle.
- The exit code stays 0, and the refusal of an existing file is unchanged.

### 3. The warning about `by`

The author is reminded that `generated.by` is empty, in two places:

- `okf-schema validate` and `okf-schema lint` already report W22 for this file in a 0.3 bundle.
  This is kept as it is.
- W22 is not given in a bundle that declares 0.2, 0.1 or no version, and it comes only when the
  author validates. `new` therefore prints one help line itself, when it creates the file, after
  `Created concept '<path>'.`:

  ```text
  Warning: 'generated.by' is empty in '<path>'. Set it to the author, such as 'human:<id>' or '<producer>/<version>'.
  ```

  The line goes to stderr and the exit code stays 0. `okf-schema --quiet new` hides
  `Created concept` and keeps this line, as `validate` and `lint` keep their warnings under
  `--quiet`. When `new` refuses an existing file, it prints only its error.

As a result, `okf-schema validate --strict` fails on a fresh concept until `by` is filled. It
already fails there today, on W3. The pages that run `--strict` after `new` must say to fill `by`
first.

## Where, by surface

| Surface | Change |
|---|---|
| Runtime | `src/okf_schema/cli.py`: the schema text and docstring of `init`; the frontmatter, the warning and the docstring of `new`, with `.. versionchanged:: 0.20.0` (or the next version at the CR's base) |
| Human docs | `docs/source/reference/cli.md`: what `init` and `new` write, and the warning, which `--quiet` keeps. `docs/source/tutorials/getting-started.md`: the file shown, and the step that fills `by` before `--strict`. `docs/source/tutorials/knowledge-graph.md`: the same step for the document made by `new`. `docs/source/how-to/write-custom-schema.md`: the fields that `_base.schema.yaml` offers, and how to widen the `status` list. `docs/source/how-to/migrate-existing-docs.md`: a `generated` block in its frontmatter example. `docs/source/reference/validation-codes.md`: W22 names `okf-schema new` as a usual cause |
| Agent skills | `skills/okf-schema/SKILL.md`: the quickstart, "Create a Bundle" (fill `by` before `--strict`), and the `init` and `new` rows of the command table |
| Scaffold guidance | `src/okf_schema/data/`: no change expected. The text of `init` is in `cli.py`, and the `okfkb` schemas are out of scope |
| Own requirements | `requirements/tiers/swrs/core/SwRS-OKFSCHEMA-CORE-002.md`: one scenario for the fields of the scaffold schema, one for the provenance written by `new` and its warning. The ID and UUID are kept. An entry in `requirements/tiers/log.md`; generated fields are refreshed by `okfreq`, not by hand |
| Examples | no change expected: the bundles in `examples/` carry their own schemas and are not made by `init`. The CR confirms it by refreshing them with no diff |
| Feature map | `docs/source/explanation/project-feature-coverage.md`: a row for `init` and `new`, which has none today |

`README.md` shows only `init` and does not show the schema, so it stays as it is. `CHANGELOG` is
generated from the commits.

## Neighbours

- **108, public specifications.** Its list of known gaps has the row "A new bundle teaches
  `generated`, not `timestamp`", which points at this CR. This CR closes the gap. If 108 lands
  first, this CR removes the row from the specification 108 added, and any example marker tied to
  it. If this CR lands first, 108 leaves the row out, as its own text asks.
- **`generated-required-by`** (inbox). It is about what the validator says of a `generated` block
  without `by`. This CR uses W22 as it is and changes no validation rule.

## Out of scope

- Any change to W3, W8, W22 or another validation code.
- Migrating bundles or schemas that already exist.
- The `okfkb` schemas (`src/okf_schema/data/kb/_schema/`), which keep a deprecated `timestamp` and
  have no `sources`, and the `okfreq` schemas.
- `superseded_by`, and `usage_window` beside `sources`, in the scaffold schema: OKF 0.3 defines
  them, the answer does not list them. Concepts may still carry them, since unknown keys are
  accepted.
- A check of `status` in the validator, for types without the base schema.
- An option of `new` that sets `by`, or a default author read from Git or the environment.

## Evidence

The tests run the commands and read the files they write. None compares with a copy of the schema.

1. **Scaffold schema.** After `okf-schema init`, the test loads the `_base.schema.yaml` it wrote.
   `timestamp` is not a property; `generated` (with `by` and `at`), `verified`, `status`,
   `stale_after` and `sources` are, each with a description. `test_init_creates_base_schema` in
   `tests/test_cli_core.py`, which asserts `timestamp:` today, is changed to this.
2. **What the schema accepts and refuses.** In the bundle made by `init`, a type schema refers to
   `_base.schema.yaml`. `validate` gives no E4 for: a full set of the five fields; each of
   `draft`, `stable` and `deprecated`; a date without a time, quoted or not, in `generated.at` and
   `stale_after`; one mapping for `verified` and for `sources`; `by` missing and `by: ""`. It gives
   E4 for `status: active` and for a number in `generated.by`. The same `status: active` in a type
   whose schema does not refer to the base schema gives no E4.
3. **`new` writes the block.** The `generated.at` of the new file is a string in the form above,
   between the UTC times taken just before and just after the command, to the second. `by` is
   present and is the empty string.
4. **No W3 on a fresh concept.** `init`, then `new`, then `validate`: the new file has W22 and not
   W3, and exit code 0. The same holds when the type of the concept has a schema that refers to
   `_base.schema.yaml`, with no E4.
5. **The warning.** `new` exits 0 and prints the warning once on stderr, with the path, and not on
   stdout. It also does so in a bundle that declares `"0.2"`, where `validate` gives no W22. With
   `--quiet`, stdout is empty and the warning is still on stderr. On an existing file, `new` exits
   1 without the warning. In the 0.3 bundle, `lint` gives W22 for the new file, as `validate` does.
6. **Filling `by` ends it.** With `by: "human:example"` and a description written in the file, and
   the indexes and type schema in place, `validate --strict` passes.
7. **Formatting.** `okf-schema format` leaves the file written by `new` unchanged, as the workflow
   in `tests/test_integration.py` checks today.
8. **Installed package.** `tests/test_acceptance_core.py`, which runs `init` then `new` from the
   installed wheel, also checks points 1 and 3.
9. **Documentation.** The commands of `getting-started.md` are run in order on an empty folder, and
   the output shown on the page, times apart, is what they print.
10. `just preflight` passes, its generated diffs are reviewed, and `just refresh-all-examples`
    leaves `examples/` without a diff from this change.

The tests of points 1 to 5 carry the `@tests_req` markers of the new scenarios. Nothing here
depends on the operating system, so no test matrix is added.

## Questions for the Chief of Staff

None.
