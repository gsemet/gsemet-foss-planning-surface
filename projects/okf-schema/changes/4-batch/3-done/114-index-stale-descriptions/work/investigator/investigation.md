# CR-114 investigation

Base checked: worktree at f9dc3e6 (CR-113 is coded: `291e09f`). The spec's "Names are those of ced5465" is outdated; names below are the real ones.

## Files and entry points (all `src/okf_schema/api.py`)

- `index_bundle` (l.614): drop the `descriptions = _zone_descriptions(...)` line (l.732) and the argument passed to `_zone_text`. Docstring: remove source 2 of the subdirectory order (l.658-660) and the "A written summary is recomputed..." paragraph (l.667-669); renumber; add `.. versionchanged:: 0.20.0` note (label already used by the zone note at l.617; keep it, as the unreleased label).
- `_zone_text` (l.1606): drop the `descriptions` parameter.
  - Concept: `desc = _one_line(info.description)` (new helper: `re.sub(r"\s*[\r\n]+\s*", " ", text).strip()`), NOT in `get_concept_info` (`_internal/utils.py:493`, other callers keep the stored text). Empty gives no ` — ` part (already coded: `if desc`).
  - Subdirectory: replace the whole schema/else block (l.1632-1659) by `desc = _get_subdir_description(subdir, schema_info)`. That function already does schema `x-okf-summary`, then schema `description` cut at 120, then intro, then generic. It also fixes the "schema with neither field gives empty summary" bug (the inline block in `_zone_text` is what produces `— ` today).
- Delete: `_zone_descriptions` (l.1692), `_subdir_entry_key` (l.1410), `_is_damaged_summary` (l.1327, with its doctest) and `_generic_subdir_description` stays (used by `_get_subdir_description`). Check imports left unused afterwards (`is_broken_link`, maybe others) with ruff.
- Zone-end hazard: one-line collapse also covers a description line equal to `<!-- okf:index:end -->` (collapsed into the entry line, so `_scan_zone` no longer sees it alone on a line).
- `_get_subdir_description` intro path is unchanged; `_extract_introduction` already stops at the zone start.

## Other surfaces (per spec "Where")

- CLI help: `src/okf_schema/cli.py` (`index`), `src/okf_schema/okfkb/cli.py` (`update`).
- Docs: `docs/source/reference/cli.md` (l.499-500 point 2 "already written" and the closing Limit paragraph), `reference/kb-commands.md`, `how-to/migrate-existing-docs.md` step 6.
- Skills: `skills/okf-schema/SKILL.md` index row (l.149), `skills/okfkb/references/navigation-and-maintenance.md`.
- Requirements: `requirements/tiers/swrs/core/SwRS-OKFSCHEMA-CORE-004.md` (S1 at l.60 and S3, new scenario), `okfreq lint requirements`, entry in `requirements/tiers/log.md`.
- Feature map `docs/source/explanation/project-feature-coverage.md`; examples via `just refresh-all-examples`.
- CR-108 is in the base: `docs/spec/okf-schema.md` gap 3 (l.920-925, marker `index-old-descriptions`) and renumber later gaps; `tests/test_public_specs.py` `_gap_index_old_descriptions` (l.403) and table line (l.446); `docs/spec/okf-kb.md` "Known gaps" mention of index entries.
- Commit: subject `feat(index)!: ...` with `BREAKING CHANGE:` section (migration steps 1-3); do not touch the version in `pyproject.toml`; changelog is generated.

## Tests to change

In `tests/test_api.py`: the spec's seven (`test_index_bundle_preserves_existing_descriptions` l.1074 and the six "keeps..." ones; names should be confirmed by grep, CR-113 may have renamed some), plus helper tests that import removed functions: `_zone_descriptions` (imported l.29; tests at l.1142, 1152, the parametrized one at l.1831-1866) and `_zone_text(bundle, bundle, {}, {})` call at l.1135 (drop the last argument). Remove `_is_damaged_summary` and `_subdir_entry_key` tests/doctests. Add the 15 evidence cases.

## Risks

- Removing the `descriptions` parameter breaks every caller/test that passes it; search found only the lines above.
- Search for the old values: "already written", "kept as written", "kept exactly" also in `README.md`/docs (grep found only cli.md l.499-500, api.py, spec gap, SwRS l.60, SKILL.md l.149); recheck after edits with the same grep.
- Idempotence: the one-line collapse must be stable (second run `unchanged`); descriptions with trailing `[x]` are written whole.
- Description from YAML may be non-str (number): `str()` already applied in `get_concept_info`.
- Examples: spec says no index changes; confirm with `just refresh-all-examples`.

## Questions for the user

None.

## Evidence plan

Kind: CLI behaviour change with generated-file output. Before/after: run `okf-schema index` on a temp bundle (concept `description: first`, subdir intro), change both, run again; capture the command output and the `index.md` text at the base (stale lines, `unchanged`) and at the head (new text, `updated`, then `unchanged`), through the unit tests and acceptance test (`tests/test_acceptance_core.py`). Whole-line assertions per the spec's list. No screenshot (nothing visual). Cannot be shown: the effect on a real user's hand-edited bundle beyond the disposable ones; the version-label decision on release. I read only; I ran no tests or commands other than reads.
