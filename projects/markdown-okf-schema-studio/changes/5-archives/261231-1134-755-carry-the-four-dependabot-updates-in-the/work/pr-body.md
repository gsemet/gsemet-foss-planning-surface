## Summary

This carries the four open dependency updates (#915, #916, #917 and #918) in one pull request, on top of the js-yaml update. The update of the npm group failed the unit tests: its newer schema validator, used as the reference for the frontmatter check, showed that fields named like a built-in member of an object (`constructor`, `toString`, `__proto__`) were judged wrongly. That is fixed here.

## Deliverables

| Update | Versions |
|---|---|
| Embedded sample (#915) | vite 8.4.5 to 8.4.6 |
| Release workflow (#916) | softprops/action-gh-release 3.1.0 to 3.1.1 |
| npm group (#917, partly) | katex 0.19.4, vega 6.4.5, vega-interpreter 2.3.5, @stryker-mutator/core 10.3.0, ajv 8.21.0 |
| Python group (#918) | commitizen 4.21.2, plugin-scanner 3.63.0 |

The frontmatter check now behaves like this:

| Schema and document | Before | After |
|---|---|---|
| `unevaluatedProperties`, undeclared field `constructor` | accepted | judged like any other field |
| `const` or `enum`, value with a field `toString` | the check stopped with an error | compared field by field |
| `uniqueItems`, `__proto__` twice | accepted | duplicate reported |
| `not` with a `$dynamicRef` and a `const` | the `const` was ignored | the `const` applies |
| `required: [constructor]`, field not written | accepted | reported as missing |
| `properties.constructor: {type: string}`, field not written | type error | nothing |
| `$ref` to a definition named `constructor` that does not exist | accepted anything | unresolved, like any missing definition |
| a written `__proto__` field named by `properties` or a dependency | ignored, or the schema refused as invalid | checked like any other field |
| a schema key named `__proto__` | the schema could be refused as invalid | kept as an ordinary key |

## Changes

- The lock files come from npm and uv. They differ from the four update branches only by js-yaml 4.3.3 (kept from the base) and the wording of one equivalent platform marker.
- `src/core/frontmatter/jsonSchema/`: sets of property names have no prototype, `required`, `properties`, dependencies and lookups by name see only what the document or the schema really writes, deep equality calls only real `valueOf` and `toString` functions, and `$dynamicRef` no longer skips its sibling keywords.
- The parity test runs the reference validator with its `ownProperties` option, so that it too reads only written fields. No case is dropped and no assertion changed.
- `THIRD-PARTY-NOTICES.md` follows the fast-deep-equal version.

## Impacts

This PR is on top of the js-yaml update and is to be merged after it; #915 to #918 are then superseded. Math and Vega charts render with newer patch versions. The frontmatter check can now report a problem on a document that passed before. No other visual change.

## Blast radius

The dependency updates touch rendering, the release workflow and the security scan; each can be reverted with a plain `git revert`, and the fix must be reverted together with the npm update.

Grade: 2

## Known gaps

- #917 was updated after this work started and now proposes vega 6.4.6 and vega-interpreter 2.3.6; this pull request still carries 6.4.5 and 2.3.5. Do not close #917 as superseded until they are carried.
- A reference from one schema file to a definition in another, such as `base.yaml#/$defs/x`, resolves to nothing; this is older than this change.
- A field named `__proto__` listed in `tooltip_shows_fields` or `preview_shows_fields` is not shown; this is older than this change.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed before the rebase onto `main`; after it, compile, the frontmatter, workflow and requirements tests passed at 8da72d7, and CI covers the rest
- [x] Review: approved at 8da72d7
- [ ] CI green

🤖 Generated with [Claude Code](https://claude.com/claude-code)
