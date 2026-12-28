# CR-139 verification

Result: VERIFIED
Head: 90df3d5ce42f055be3d1d7a5f62fd5ae5f31b524
open: none (claims 1 to 6 and the specification's points proved below)
Not covered, already listed as known gaps: interactive Windows console, macOS output of a surrogate name.

## Claims

All claims judged at 90df3d5ce42f055be3d1d7a5f62fd5ae5f31b524 (90df3d5). Base of the comparisons: c75e4a6 (main), and 43f2217 for the new tests. Scripts in `work/verifier/`, raw output in `work/verifier/evidence/`. No image: the change has no new screen.

### 1. Studio copy: only the six use cases move (spec "Evidence at the end")

`git archive origin/main` of Studio (commit c83b8613, newer than the c055fb2f of the investigation; not fetched, its checkout not used) into a new folder under `scratch/`; `okfreq generate-report` with `--output-json`, `--output-summary-md`, `--html-single`, once from c75e4a6 sources and once from the head (`run_cli.py` checks which `okf_schema` is imported). `studio_diff.py`, `studio_more.py` -> `studio-diff.txt`, `studio-more.txt`. The copy and its reports were then deleted; the evidence holds no owner address.

- 108 use cases: base 102 covered / 6 missing, head 108 / 0.
- State changes, JSON and Markdown alike, exactly: `StRS-MDOKFSTUDIO-DELIV-002`, `GFM-001`, `PREVIEW-001`, `TRUST-005`, `TRUST-006`, `WORK-001`, all missing -> covered. Causes at base: two had a superseded SwRS with 0 tests, four an exempt SwRS with 1 test.
- Totals: requirements 754 -> 752, targets 642 -> 640, tested 640 -> 640, 99.69 % -> 100 %. Two retired SwRS keep their record with `coverage_target: false`.
- Other differences, all accounted for: `tests.status` of those six StRS records; the two retired IDs leave the missing lists of `marker_coverage` and `legacy.marker_coverage`.
- HTML against JSON: base disagrees on 2 use cases, head on 0 of 108.

### 2. Bundles in the three modes (spec "What changes" 1 to 6, "Tests to have")

Built through `okfreq init`, `new`, `supersede`, `update-coverage` (`make_bundles.py`; `deprecated`, `archived` and exemption set in frontmatter), reports checked by `check_modes.py` -> `modes-head.txt`, `modes-base.txt`. Use cases: A live covered + retired untested (superseded, deprecated, archived) and a retired exempt one; B all SwRS retired; C StRS deprecated; D exempt with a test; E exempt without; F live untested.

- Head, after retiring, JSON = Markdown = HTML single for each use case in force, in every mode: A covered, B missing, D covered; E missing in the two old modes and covered (SwRS `exempt`) in `linked-swrs-and-acceptance-paths`; F missing. `linked_swrs`: A lists the live SwRS only, B none; D and E read `covered` / `missing` in old modes, `exempt` in the third.
- C: record kept in JSON, no Markdown row, no HTML row, not in the use-case total (6 -> 5) nor in the `paths` sums (6 -> 5). Manifest use-case figures equal the JSON ones (linked and validation 2/5, acceptance 3/5).
- Before -> after: requirements 18 -> 10, targets 9 -> 3, missing implementation and tests `a2 a3 a4 b1 f1` -> `f1`, exemptions `a5 d1 e1` -> `d1 e1`, the all-retired scope `legacy` leaves `scopes`. The 8 retired records stay with lifecycle, links, files and `coverage_target: false`.
- Superseding alone (`supersede_only.py` -> `supersede-only.txt`), each mode: requirements 18 -> 17, targets 9 -> 8, 44.44 % -> 50 %, scope `default` 8 -> 7, the superseded ID leaves the missing list and `linked_swrs`.
- `format_version` 3 and every head report validates against the JSON Schema written beside it. `coverage_definition.population` says retired requirements are left out.
- Base, same bundles: A missing, D missing (old modes), HTML differs from JSON after retiring, figures count retired: the defects reproduce and are gone at the head.

### 3. New defect tests fail on the old sources, pass at the head

The one case where I run tests: the change adds them. Only the new or altered ones, head `tests/` over old `src/`.

- On 43f2217: 12 failed, 2 passed (`tests-on-43f2217.log`). Failed: 3 modes of the report test, 3 of before/after, the lifecycle-field test, 3 modes of the HTML test, "every lifecycle change no figure", the example test. The 2 passing are the surrogate cases, expected.
- Surrogate test on c75e4a6: 2 failed (`stderr`, `stdout`) with `UnicodeEncodeError ... surrogates not allowed` (`surrogate-test-on-c75e4a6.log`).
- Same 14 cases at the head: `14 passed` (`tests-at-90df3d5.log`).

### 4. Surrogate file name, redirected output (spec "A leftover of CR-138")

`surrogate.py`: 80 runs of `okfkb` and `okf-schema` on `bad\udc80.md`, four contents, stdout and stderr redirected to files -> `surrogate-head.txt`, `surrogate-base.txt`.

- Head: `validate` (`okfkb`, `okf-schema`, `okf-schema kb`) and `okfkb update --check` have no traceback and print `bad\udc80.md`; exit codes 0 or 1 as the content calls for. Base c75e4a6: 47 tracebacks.
- Only tracebacks left: `okfkb update` and `okf-schema index`, at `index_path.write_bytes` (`api.py` 825) while writing `index.md`, not while printing; the same failure at 43f2217 (0.23.0). Known gap, not a failure of this change.

### 5. Example reports (spec "Documentation, skills and requirements")

`git archive` of `examples/okfreq-examples` at the head, `generate-report` as in `justfile`, its own normalisation line applied (`example-regen.txt`): `requirements-report.json`, `.md`, `.schema.json` equal to the committed files; the manifest equal but for date and version. Changed figures (4/3 -> 3/2 targets, 2/3 -> 2/2, use case 0/1 -> 1/1) come from the superseded `SwRS-CORE-003` and are explained in the example's README, "A retired behaviour", and its `tiers/log.md`.

### 6. Commands that must not change

`same_commands.py` on each mode's retired bundle, fresh copy each time: `validate`, `lint`, `lint --check`, `trace`, `status`, `graph`, `update-coverage` (`--check`, `--diff`, write), `purge` preview, from c75e4a6 and from the head: output, exit code and resulting tree identical (`commands-base.txt` = `commands-head.txt`, 246 lines). `move` not run: `report(` is called only by `write_json_report`, `write_markdown_report` (`core.py` 4586, 4994) and `html_model.py` 827.

### Documentation and requirements (read from the diff c75e4a6..90df3d5)

The "can read tested here and missing" sentence is gone from `okfreq-cli.md`, `html_single.py` and the skill; `generate-report` row, acceptance-paths table, configuration coverage modes, `skills/okfreq`, SwRS-OKFREQ-004 S6 and S7, -016 S10, -OKFKB-004 S7, `tiers/log.md`, feature-coverage map and `CHANGELOG.md` `### Fix` are updated. The shared guideline states none of these rules and is unchanged; no release notes written.

### Gate and CI at the head

- Gate log `work/gates/20261228-222315.log`, first line `gate CR-139 ... head 90df3d5ce42f055be3d1d7a5f62fd5ae5f31b524`, 3522 passed, 20 skipped, `result: pass at 90df3d5...`.
- `gh pr checks 125` at 90df3d5: preflight (3.12), preflight (3.13), cross-platform (windows-latest), macos pass; publish-requirements-site and tag-release skipped. The suite was not re-run.

## Not covered

- Interactive Windows console and macOS output of such a name: not run (the surrogate test skips where the file system refuses the name).
- `marker_coverage.implemented`, `.tested`, `.validation_tests` still count retired requirements' markers (stated in S6, listed as a known gap).
