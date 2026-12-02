# CR-530 round 1, Coder B (documentation, guidelines, requirements, workflow comments)

Worktree: C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-11-CR-530 (nothing committed).

## Checklist

1. SwRS-MDOKFSTUDIO-CORE-076: done. S2 (leg `integration (2)` fails, parts `e2e-integration-1-attempt-<n>` and `e2e-integration-2-attempt-<n>`, only the failed part is re-run); S3 table (`integration` outputs a pattern); S6 rows (four legs, a run made before the parts still qualifies, stage artifacts `e2e-integration-1`, `e2e-integration-2` or the bare `e2e-integration`); S12 retitled "Parts of the visual, integration and stress jobs" with 7 new rows (integration legs, `ci-integration` with no part, refusals, merge, newest attempt per part, stress shards, bad shard); verification notes name runnerArgs, stressPlan, mergeIntegrationParts, test_ci_parts.py, test_workflows.py, test_select_e2e_run.py. No new scenario ID. Generated `implemented_in_files` and `tested_in_files` were refreshed by `just requirements-update` from Coder A's markers (merge-integration-parts.mjs, mergeIntegrationParts.test.ts, stressPlan.test.ts, test_ci_parts.py). Dated entry 2026-12-02 in requirements/tiers/log.md.
2. .agents/guidelines/ci.guidelines.md: done. Rule 11 (30 for each leg; step of 20 for each integration part), rule 12 (stress in two shards sharing the scenarios, never the rounds; neighbours flake rule), rule 13 (leg names, fail-fast off, a red leg fails the job and so `report`; read each leg by name), recovery item 4 (pattern output, failed part re-run only, `scripts/merge-integration-parts.mjs` keeps the newest attempt of each part). Rule 14 unchanged.
3. AGENTS.md: done. `just ci-integration [PART]` (jobs `integration (1)` and `integration (2)`), `just ci-stress [REPEAT] [SHARD]` (jobs `stress (1)` and `stress (2)`); CR-529's wording kept.
4. CONTRIBUTING.md: done. Target list paragraph (parts, stress, merge in `ci-report`), the heavy-jobs sentence, the release-tag sentence, the "one by one" sentence, the stress-plan paragraph (shards), release step 1 (text and `--jq` listing the legs), the locked-screen note, recovery item 4.
5. docs/how-we-test.md: done. Table rows Real VS Code integration (`just ci-integration [PART]`) and Stress (`just ci-stress [REPEAT] [SHARD]`), integration section, stress section. Job names `integration` and `stress` stay as spans.
6. .agents/guidelines/release-process.guidelines.md: done. Step 4 text and `--jq`, stack variant (step 3 of the stack section), locked-screen note.
7. .github/workflows/pages.yml: done, comment only (the merged reports artifact names `e2e-integration-1` with `e2e-integration-2`).
8. Gates: done (below).

## Commands and results

- `just requirements-update`: exit 0 (warnings are the existing W2/W002 ones). It picked up Coder A's markers (CORE-076 coverage fields). Run again at the end after the last wording edit: exit 0.
- `just requirements-lint`: exit 0 (1231 requirements, 0 errors, 26 existing warnings; `update-coverage --check` 0 files would change; main paths and diagrams pass).
- `fnm exec -- npm run compile`: exit 0.
- `fnm exec -- node --test out/test/site/howWeTest.test.js`: 13 pass, 0 fail.
- `just check` (whole tree, with Coder A's files in place at that time): exit 0.

## Notes for the next round and for Coder A

- okfreq on Windows rewrites the SwRS file with CRLF when it updates it; I normalized it back to LF (the repository is `eol=lf`). After any new `just requirements-update` run, check `git ls-files --eol` on SwRS-MDOKFSTUDIO-CORE-076.md and convert to LF if it shows `w/crlf`.
- My verification notes name `test/build/test_ci_parts.py` (matrices, step commands, artifact names, target refusals) and `test/build/test_workflows.py` (the `report` download). If Coder A renames or moves those tests, the notes in SwRS-MDOKFSTUDIO-CORE-076 follow.
- The S12 rows describe the behaviour as the spec fixes it (part 1 and part 2 contents, stress positions 0, 2, 4 for shard 1). Coder A's final behaviour must match; a row that differs is a defect of the code or of the row.
- The CONTRIBUTING `--jq` now selects `startswith("integration (")`, `startswith("stress (")` and `startswith("acceptance (")`; a run made before the split would list no integration or stress line.
