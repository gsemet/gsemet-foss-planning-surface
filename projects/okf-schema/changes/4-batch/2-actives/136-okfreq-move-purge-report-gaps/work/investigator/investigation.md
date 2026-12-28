# CR-136 investigation (base 083969f, before round 1)

Smallest change: edits in okfreq/move.py and purge.py, one private helper in core.py; docs, SwRS-022/-025, log.md and tests per spec section 7.
(1) keep the outside-project scan warnings; (2) casefold match under a global `(?i)` only; (3) W008 before/after per moved requirement;
(4) hand-written reference-definition pass (recompute or list); (5) one condition or two in `_flow_item_cuts`; (6) one shared `_FileLinkContext`.
Questions for the user: none.
Risks: R1 false rollback of a case-insensitive move; R2 both readers of `_destinations`; R3 new definition pass turns text into links;
R4 comma-only line with a comma on both sides; R5 C1 "path in no written file" versus config.yml; R6 W008 path on Windows;
R7 order of IDs differing only by case; R8 speed gain is about half, not all.

## Smallest change, per spec section

1. **Outside folders.** `_scan_markers` (move.py l.949) and `_marked` (purge.py l.238) drop the warnings of `_scanned_directories` (core.py l.2625). Return the "outside the project is not scanned" ones, deduplicated, and print `Warning: ...` in the two `_report`s. `missing directory` stays out. A purge with nothing selected scans nothing, so prints no warning.
2. **Other case.** Test: `_id_pattern(config).flags & re.IGNORECASE` (core.py l.1164; a scoped `(?i:...)` does not set it).
   - `_scan_markers`: casefold map of the moved IDs; an exact ID of another requirement wins. Use `.get`, never `mapping[found]`.
   - A requirement file that is also scanned gets these edits merged with its own (`body_edits` is exact-case).
   - `_cited` (move.py l.805, also used by purge): pass a pattern with a scoped `(?i:choices)`, skip exact IDs of other requirements. `_marked` blocks on exact case as today.
   - Trace check: see R1.
3. **W008.** In `plan_move`: `followed` from `_read_standards` (core.py l.1459), then `_deviation_findings` (l.1540) on the old data and on `{**data, "scope": new}`; print the W008 lines only when the old side had none. Placement is free in the spec: after `Markers:`/warnings, before `Cited elsewhere`.
4. **Definitions.** `markdown-it-py` is a dev dependency only, so no parser at run time. In the same document-order pass as the usual definitions (the "previous line is a definition" rule, move.py l.351-370):
   - recompute: destination on the next line, quote, list-marker line, after a multi-line comment;
   - list only when block context is unsure (4+ indented in an item, after indented code): C6 allows either;
   - a broad definition shape after container prefixes feeds the list, under the same exists / `_PATH_LIKE` test, outside fences and code, never on a paragraph continuation line.
5. **Commas.** In `_flow_item_cuts` (purge.py l.302): if the text before the item is only `,` and `_ITEM_LINE_END` matches with no trailing comma, cut the whole line. See R4 for the second condition.
6. **Speed.** `_Requirements` (move.py l.510) holds one `_FileLinkContext` and passes `_context=` to `inspect_file_links` (already accepted, file_links.py l.609). Today each of 664 calls globs the whole tiers tree again.

## Files and entry points

All under `C:/Users/gaeta/Projets/okf-schema.worktrees/batch-04-CR-136`.

- `src/okf_schema/okfreq/move.py`: `plan_move` l.1063, `_report` l.1008, `_check` l.1395, `apply_move` l.1451, `MovePlan` l.218.
- `src/okf_schema/okfreq/purge.py`: `plan_purge` l.479, `_report` l.448, `apply_purge`.
- `src/okf_schema/okfreq/core.py`: `marker_scan` l.2670 (helper behind it), `natural_key` l.1314.
- `cli.py` needs no change: it prints `plan.report` and the closing lines.
- Tests: `tests/test_okfreq_move.py`, `test_okfreq_purge.py`, `test_okfreq_cli.py`, `test_okfreq.py`.
- Docs: `docs/source/reference/okfreq-cli.md` (move l.501-694, purge l.698+), `okfreq-configuration.md` l.106-108, `skills/okfreq/references/operations.md` (l.537-600, "Check by hand" l.581, purge l.654), `docs/source/explanation/project-feature-coverage.md`.
- Requirements: SwRS-OKFSCHEMA-OKFREQ-022 and -025, `requirements/tiers/log.md`.

## Risks, and values that others derive from

- **R1 false rollback of a case-insensitive move.** `_check` compares `marker_counts` before and after. `before` (`apply_move` l.1490) must count the rewritten other-case spellings as the old ID, or the move fails on a "gained" marker. The alias must be per real file and spelling: a spelling-only alias also counts spellings left in log.md, config.yml or mappings, then reports a lost file and rolls back a move that works today. Keep the counting rules in core.py (a helper of `marker_scan`, fed from a new `MovePlan` field), not copied into move.py. Other users of `marker_scan` (core, cli, html_model, purge l.738) keep the exact behaviour.
- **R2 both readers of `_destinations`.** It feeds `body_edits` (l.683) and the two log link counts (move.py l.1219, purge.py l.663). More definitions found changes the log link line and what purge reports, not only move. No overlapping edits between the inline and definition passes.
- **R3 new definition pass turns text into links.** The prose test (test_okfreq_move.py l.1558) asserts bytes only, so `[See]: docs/later.md` on a continuation line could be listed and still pass. Add an assertion that no `Link definitions` line appears.
- **R4 comma-only line with a comma on both sides.** `, B-2,` on its own line leaves `  ,` today, and still does with the first condition (checked). Decision 6 says no such line is left. Removing the line would join A and C. Second condition, tried: with no comment on the line, cut from the item to the next content, giving `, C-3`, or `, ]` when last. With a comment, the comma and comment stay.
- **R5 C1 versus config.yml.** A run rewrites config.yml (`retired_ids`), which holds the absolute path by construction. The test compares that file apart: only `retired_ids` differs.
- **R6 W008 path on Windows.** A `Path` prints backslashes; pass the `/` form of the project-relative new file (`PurePosixPath`, widen the annotation for ty/mypy).
- **R7 order of IDs differing only by case.** `natural_key` lowercases, so `_cited` (a sorted set) orders such ties at random: add the raw ID as last sort key. C3 needs two IDs differing only by case; on Windows their files must be in different folders.
- **R8 speed gain is about half, not all.** The rest is ruamel parsing in `load_requirements`, not a contained fix.
- Report line order: exact-output tests (`PREVIEW`, `SAMPLE_REPORT`) stay equal only if every new block is omitted when empty.
- The base holds CR-135's changes in the same files: rebase this branch only after it.

## Checks run

- List removal (`work/investigator/try_list.py`): all `_LISTS` cases pass on base and patched in LF/CRLF/CR; 168 leading-comma cases give 60 bad on base, 0 with the first condition.
- Times on `_large(672)`, Windows, Python 3.12, no git, two or three runs: preview 17.7-23.0 s base, 8.9-10.4 s with the shared index; `--yes` 24.2-26.7 s base, 13.2-20.9 s with it (noisy). Reports and all files identical to base (`try_fixes.py`).
- cProfile (inflated): preview `frontmatter_edits` 17.0 s of 35 s, of which `candidates` 12.8 s, `load_requirements` 14.5 s; `--yes` `load_requirements` 4 calls, 35.5 s of 61 s.
- Optional second speed fix: `_check` (move.py l.1395) takes the IDs from the `after` keys instead of loading again. Same output; gain unclear from the timings.
- No test suite and no preflight run. The worktree is unchanged (`git status` clean).

## Questions for the user

None. The spec is final; R4 is covered by its decision 6.

## Evidence plan

- Kind of change: CLI text output, rewritten bytes and run time. No UI, so no screenshot.
- Before and after: terminal transcripts of `okfreq move` and `okfreq purge`, preview and `--yes`, on disposable projects, base against branch: an outside folder, a `(?i)` pattern, a `follows` with `known_deviation`, the unusual definitions, the leading-comma diff. No username or home folder shown.
- Tests: C1-C8 and C12 in the four test files, with requirement markers.
- C9: short profile and times before and after, same machine, `try_fixes.py`/`profile_purge.py` as the method.
- C10, C13: `just preflight` locally on Windows; Linux and `cross-platform` jobs in CI.
- Cannot be shown locally: Linux behaviour.
