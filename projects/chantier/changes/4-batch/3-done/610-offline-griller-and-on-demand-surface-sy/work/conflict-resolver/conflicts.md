# CR-610 rebase conflicts

Rebase of `chantier/batch-35/cr-610-a-griller-with-no-writer-files-and-grill` (`08e76b9e`) on
`origin/main` (`232d91e5`), merge base `bd9f403a`. New head `76f91c22`. One commit, one conflict.

## skills/chantier/scripts/cli/tests/test_brief_bytes.py, `BRIEF_BYTES`

One hunk, two adjacent lines, each changed by one side only:

| key | base | origin/main | CR-610 | chosen | measured on the merged files |
|---|---|---|---|---|---|
| `chief-of-staff` | 10_100 | 10_400 | 10_100 | 10_400 (main) | 10384 |
| `griller` | 5_800 | 5_800 | 6_300 | 6_300 (CR) | 6251 |

Each figure is the measure rounded up to the next 100. The file has no BOM, as before.

## Fast gate

`just check-changed origin/main`: passed (ruff format and check, mypy, `uv lock --check`, biome,
56 of 225 test files: 1004 passed, 38 skipped; release notes check ok).

Also run: `uv run --locked --group dev pytest skills/chantier/scripts/cli/tests/test_brief_bytes.py
-k "chief-of-staff or griller" -s -q`: 3 passed, which printed the measures above.
