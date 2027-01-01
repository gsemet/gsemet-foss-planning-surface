## Summary

A frontmatter schema can use one definition of another schema file with `$ref: base.yaml#/$defs/x`, but the field got nothing and the whole schema stopped validating. Separately, a linked file's field named `__proto__`, listed in `tooltip_shows_fields` or `preview_shows_fields`, was missing from the link's tooltip and excerpt. Both are fixed.

## Deliverables

For `extra: { $ref: "base.yaml#/$defs/x" }`, where `x` is an integer described "A count.", and the document value `hello`:

| On `extra` | Before | After |
| --- | --- | --- |
| Type | unknown | number |
| Description | none | A count. |
| Issue | none | must be integer |
| Red row | "Schema validation failed to run: schema is invalid: ..." | none |

Several references to definitions of one file now work, beside a reference to the whole file too. A `#/...` reference written inside another file is read in that file.

## Changes

- `src/core/frontmatter/okfFrontmatter.ts` (`resolveSchemaRefs`, `lookupJsonPointer`): a `#/...` fragment is read as a JSON pointer, each file is read once and each definition is inlined at every use, and a missing definition gives the usual "failed to run" row.
- `src/core/frontmatter/fileLinks.ts`: the listed fields are collected so that `__proto__` is an ordinary key.
- Requirements `FM-007` and `FM-016` state the new behaviour.
- One existing test asserted the first bug (a JSON pointer reference leaves the field without a schema); it now asserts the fixed result.

## Impacts

No visual change in layout or style: fields that were empty now show their type, description, checks and values. A schema that did not validate before can now report problems. A `#/...` reference written inside another file now reads that file, not the main schema.

Known gaps:

- No limit on definitions that multiply (`src/core/frontmatter/okfFrontmatter.ts`, `resolveSchemaRefs`).
- In a schema that is only a `$ref` to a whole file, and in a file with its own `$id` used whole, the `#/...` references of that file stay as written: values are checked, but the table does not show those definitions, as before.
- A copied definition that holds an `$id` or an `$anchor` does not compile when that declares one identifier twice, including a form that compiled before.
- A definition that refers to itself can still show the "failed to run" row.
- A second use of a whole file, and a keyword beside a `$ref`, behave as before.

## Autonomous decisions

- The `#/...` references of a whole file that is the whole schema, or that has its own `$id`, are left as written rather than replaced: replacing them broke schemas that compile today.

## Blast radius

Grade: 2. It changes how schema references are resolved for every frontmatter schema that uses more than one file; a plain `git revert` restores the previous behaviour.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line per fix under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at 4014151, before the rebase onto the dependency updates; CI covers the rebased head
- [x] Review: approved, committed as 4014151; the rebased head fe1e83b approved too
- [ ] CI green

🤖 Generated with [Claude Code](https://claude.com/claude-code)
