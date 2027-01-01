# Read a definition of another schema file; show a field named __proto__

## Goal

Two older bugs, listed in the known gaps of PR #921, are fixed:

1. A schema author writes `$ref: base.yaml#/$defs/x` to use one definition of another schema file. The field gets that definition. Today it gets nothing, and the whole schema stops validating.
2. A schema author lists a field named `__proto__` in `tooltip_shows_fields` or `preview_shows_fields`. Its value shows like that of any other field. Today it is missing.

## Decisions

| | Decision | Source |
| --- | --- | --- |
| D1 | Both bugs are fixed in one change, in the running batch-16 | `02-answers.md`, 2027-01-01 |
| D2 | The behaviour follows what the shipped product already does elsewhere | `02-answers.md` |
| D3 | A point that needs a product decision is an open question | `02-answers.md` |

## Today

Read and run on `main` at `e1b587186`.

- **Reference**: `resolveSchemaRefs` in `src/core/frontmatter/okfFrontmatter.ts` passes `/$defs/x` to `lookupJsonPointer`, which splits it into an empty first name, then `$defs`, then `x`. The lookup finds nothing. The table shows the red row "Schema validation failed to run: schema is invalid: ..." and every check is lost.
- **Second reference**: the form without the slash, `base.yaml#$defs/x`, works once. The next reference to the same file, for the same or another definition, fails with "can't resolve reference #$defs/y from id #", because each file is read into a schema only once. Correcting the slash alone would leave this failure for `#/$defs/y`.
- **Field**: `linkedFileDetails` in `src/core/frontmatter/fileLinks.ts` stores each value with `result[name] = ...`. For `__proto__` this assignment stores nothing. `constructor` and `toString` already show.

## What changes

### 1. A reference to a definition of another file

In `resolveSchemaRefs` and `lookupJsonPointer`:

| Schema | Result |
| --- | --- |
| `$ref: base.yaml#/$defs/x` | The node is replaced by the definition. The table shows its type, description and allowed values, the value is checked against it, and its `x-okf-link` works |
| Two or more references to definitions of one file, the same or different ones | Each is replaced by its definition |
| A reference to a definition, with a reference to the whole of the same file before or after it | Both are replaced; using a definition does not count as the one use of the whole file |
| `~1`, `~0` and `%20` in the pointer | Read as `/`, `~` and a space, as in a `#/...` reference within one schema |
| A definition that does not exist, `constructor` included, or a broken `%` escape | As for a missing definition today: the schema is found, its fields are listed, and one red row starts with "Schema validation failed to run: " |
| `$ref: base.yaml#defs` or `base.yaml#$defs/x`, without the slash | Still selects the key as it does today; the rule for several references applies to it too |
| A definition that leads back to itself through the file name | The analysis ends; the inner reference stays a reference to the same pointer in the main schema, as for two files that refer to each other today |

These stay as they are: the schema folder as the only place read, the row for a refused reference, the extension fallback, and the new analysis when a referenced file changes. `preloadedSchemaFiles.ts` needs no change, because it already loads the file named before the `#`.

The comment of `resolveSchemaRefs` says it works as `okf-schema` does. Correct it: `okf-schema` does not read a `#` part.

### 2. A listed field named `__proto__`

In `linkedFileDetails`, build the record so that `__proto__` is an ordinary key, as `resolveSchemaRefs` does with `Object.fromEntries`. Keep a plain object, because existing tests compare its prototype. The tooltip then has the line `__proto__: value`, and the excerpt has the value. An absent field or one that holds a mapping is still left out. `propertiesTable.ts` needs no change.

### Tests

- `test/core/frontmatter/schemaRefBoundary.test.ts`: the test "a standard JSON pointer fragment leaves the property without a schema and the schema does not compile" asserts bug 1. It now asserts the fixed result, and the pull request says why. Add the other rows of the table above. The test "relative references: a cycle, ..." keeps its assertions.
- `test/core/frontmatter/fileLinks.test.ts` and `propertiesTable.test.ts`: the listed field named `__proto__`.

### Requirements and changelog

- `SwRS-MDOKFSTUDIO-FM-007`: scenario S4 states the fixed result instead of a refusal. Remove the known issue on the JSON pointer fragment. Limit the one on a second reference to references to a whole file. Add known issues for forms (c) and (d) of question 1. Update the verification notes.
- `SwRS-MDOKFSTUDIO-FM-016`: scenario S2 gets a row for a listed field named `__proto__`.
- `requirements/tiers/log.md`: a dated entry; then `just requirements-update`. The markers stay with the code and tests.
- `CHANGELOG.md`, `## Unreleased`: one `fix:` line for each bug. The first says that a schema that did not validate before can now report problems.

## Out of scope

- The forms in question 1, unless the answer includes them.
- The other known issues of FM-007: JSON5 support, a missing file, a YAML syntax error.
- The `okf-schema` command line, which is another project.
- The writing skill and the user guide: no rendered syntax or option changes.

## Evidence

Tests for C1 to C3 and C6 fail on the code before the change.

- **C1**: with `extra: { $ref: "base.yaml#/$defs/x" }` and `x` an integer with a description, the document value `hello` gives the type number, the description and the issue "must be integer" on `extra`, and no "Schema validation failed to run" row. The before and after of this table go in the pull request.
- **C2**: one schema refers to two definitions of a file, to one of them twice, and to the whole file. All are replaced and checked, with the whole file first and with it last.
- **C3**: `~1`, `~0` and `%20` select the right definition.
- **C4**: a missing definition, a missing one named `constructor` and a broken `%` escape each give the red row, with the fields listed and no exception. A definition that leads back to itself ends.
- **C5**: the existing tests of the form without the slash, cycles, a whole file used twice, a missing file and refused references pass with their assertions unchanged.
- **C6**: a target file holds `__proto__`, `constructor`, `toString` and an ordinary field, all in both lists. The rendered table shows the four in the tooltip and in the excerpt, in the listed order. With `__proto__` absent or a mapping, it is left out.
- **C7**: `SwRS-MDOKFSTUDIO-FM-007` and `SwRS-MDOKFSTUDIO-FM-016` match the new behaviour, and `just requirements-lint` passes.
- **C8**: `just check` passes on the rebased head, and the pull request CI is green at the same commit.

## Questions for the Site Manager

Neither blocks the work: without an answer, the default applies.

1. Four nearby forms also fail today. Does this change fix any of them?
   - (a) The whole of one file used twice (`$ref: base.yaml`): the second use checks the field against the main schema. Known issue, held by a test.
   - (b) A keyword beside the reference, such as `description`: the reference is not read. Known issue.
   - (c) A `#/$defs/y` inside the other file: it is looked up in the main schema, so it fails, or takes a definition of the same name there. Not documented yet.
   - (d) A definition that refers to itself: the analysis ends, but the red row shows. Not documented yet.

   Default: none; they are known issues. Recommended: add (c), because definitions of one file often refer to each other, and file the others as a separate change.
2. Each file is read into a schema once today, which limits its size. With this change, a chain of definitions that each name the next one twice doubles at every step, so a schema written that way could freeze the analysis. Is a limit wanted, and what does the table say when it is reached? Default and recommendation: no limit, because schemas are read only in a trusted workspace; the pull request names it under "Known gaps".
