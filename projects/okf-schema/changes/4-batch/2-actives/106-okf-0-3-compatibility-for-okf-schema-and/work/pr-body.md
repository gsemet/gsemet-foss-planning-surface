## Description

OKF, the Open Knowledge Format, is now at version 0.3 upstream. `okf-schema`, `okfkb` and `okfreq` targeted 0.2. This change moves the three tools to 0.3 and keeps reading bundles that declare 0.2, 0.1 or no version: a declared version never causes an error, and an unknown one gives a single warning (W24).

## Type of Change

- [ ] Bug fix
- [x] New feature
- [x] Breaking change: validation codes E2, E5, E6, E7 and E9 are retired and W19 to W24 added; `superseded_by` is one path with `replaced_by` beside it; the okfreq JSON report is `format_version` 3; a link that leaves a bundle exits 2 instead of 1.
- [x] Documentation update
- [ ] Refactoring

## Checklist

- [x] I have run `just preflight` and all checks pass (at `69ac145`)
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [x] My changes generate no new warnings

## Deliverables

- New bundles from `okf-schema init`, `okfkb init` and `okfreq init` declare `okf_version: "0.3"`.
- Validation follows the 0.3 rules in one shared rule set used by `validate` and `validate-md`: a file with no frontmatter or no `type` is a note (W19), not an error; nested lists and a nested `log.md` are accepted; a duplicate source id is an error (E8); missing `resource`, `by` or `at` are warnings (W20 to W22).
- A `.md` file that is not a concept, such as an annex, may live in a bundle. `okfkb validate` prints W19 and does not fail on it.
- A bundle is self-contained: commands that walk it refuse a link on disk that leaves it, with exit code 2 (`_schema/` included). Names that start with `.` are left out of the walk.
- One path resolver for every path field, with `/` bundle-root paths, percent-decoding and fragments; a missing file is a W13 warning in bundles that declare 0.3.
- The trust tier counts only current `verified` events. Dates accept a date alone as the start of the day in UTC. An unreadable `stale_after` shows as `stale: malformed` / `[STALE?]` / `stale_malformed`.
- Supersession: `superseded_by` is one path with `status: deprecated`; `replaced_by` lists the other replacements. W23 explains the split with what the agent needs to choose the main replacement. `okfreq supersede OLD NEW [NEW...]` writes both fields (first `NEW` is the main one); the okfreq JSON report is `format_version` 3.
- `okf-schema lint` and `okfkb update` print every error and every warning they did not fix, with the change to make.
- Formatting rewrites only the keys that change, and nested lists keep their structure.
- Documentation, the standalone skills (new `okf-v0.3.md` and `migrate-to-okf-0.3.md` references), scaffold schemas and guidelines, examples and this repository's requirements follow.

## Blast radius

Grade: 3. The change touches validation codes (E2, E5, E6, E7, E9 retired; W19 to W24 added), exit codes for links leaving a bundle (1 to 2), the supersession fields and the okfreq report format. Rollback is a revert of the PR; bundles written after it that use `replaced_by` would need their field removed by hand.

## Autonomous decisions

- Where the specification left the choice, a new subclass of `FileNotFoundError` carries the refusal for links leaving the bundle, so other unreadable-bundle cases keep their exit code.
- Writers touched by the formatter keep the line endings of the file, and the example schemas were synchronised with the shipped ones (only `Base` was behind at the base; this change rewrote four more shipped schemas, so the examples follow).

## Known gaps

- The Attested Computation rules, path fields as graph edges, a conversion command and the reader of the new report in `studio-import` are left out on purpose.
- Left open on purpose: whether W7 should exempt `sources` and `verified` written as block lists, W13 on a scope descriptor with a `/`, and three wording gaps in `okf-schema-vs-spec.md`.
- A `.md` annex under `tiers/` of a requirements bundle stays an error on purpose.

<details>
<summary>Details</summary>

## Changes

- `src/okf_schema/validator.py`, `_internal/` (version reader, path resolver, walk with the boundary check, shared YAML helper), `api.py`, `cli.py`, `formatter.py`, `projection.py`, `okfkb/`, `okfreq/`.
- Schemas and guidelines under `src/okf_schema/data/`.
- `docs/source/`, `skills/`, `examples/`, `requirements/`, `tests/`.

## Human decisions

- Target 0.3 and keep reading 0.2; okf-schema, okfkb and okfreq in one change; softened errors; `superseded_by` as one path plus `replaced_by`; links leaving a bundle are refused with exit code 2; the JSON report moves to version 3; no backward compatibility is kept where it costs complexity.

## Impacts

- The okfreq JSON report is `format_version` 3, and `okf-schema validate`, `lint` and the okfkb commands exit 2 instead of 1 when a link leaves the bundle; `okfreq validate` and `okfreq lint` exit 2 for a link that leaves `tiers/`.
- Users of 0.2 bundles keep working and may see new warnings or a lower trust tier.
- Projects that copied the `superseded_by` list schema get an error that names the file and the properties to write.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `69ac145`: `just preflight` pass; `okfreq validate`, `okfreq lint`, `okfreq trace` pass (run on the reviewed tree)
- [x] Evidence: the installed-package scenario and before/after logs, run at `69ac145`
- [x] Review: approved on the working tree over `867ad5b`, committed as `69ac145`
- [x] Verified at `69ac145`
- [x] CI green at `69ac145` (preflight 3.10 to 3.13, Windows and macOS pass; the release job is skipped by design)

</details>

## Internal references

CR-106, batch-02.
