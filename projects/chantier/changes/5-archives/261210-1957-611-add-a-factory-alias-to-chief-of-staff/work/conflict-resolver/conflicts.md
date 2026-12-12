# CR-611: rebase onto CR-610's branch

Onto a235fc78 (`chantier/batch-35/cr-610-a-griller-with-no-writer-files-and-grill`), old base ad127fd.
One commit replayed: 0a5c3907 is now 259f7f64.

## Hunk 1: skills/chantier/scripts/cli/tests/test_brief_bytes.py, `BRIEF_BYTES`

| role | CR-610 | CR-611 before | chosen | measured on the resolved tree |
|---|---|---|---|---|
| chief-of-staff | 10_400 (unchanged) | 10_500 | 10_500 | 10463 |
| griller | 6_300 | 5_800 (unchanged) | 6_300 | 6251 |
| foreman | 7_300 (unchanged) | 7_500 | 7_500 | 7446 |

Each side's raise is kept; each figure is its measure rounded up to the next 100.

## Auto-merged: test_help_topics.py, `TOPIC_BYTES`

All 199 topics measured (`help <topic> --host claude`): none is past its figure. Five are below it
(lease, sync, orders, merge-gaps, host-turn-end); none of those figures is changed by either side of this
rebase, so they are left as they are. No edit.

## Checks

- brief, brief_bytes, help_topics and plugin_files test files, before `rebase --continue`: 144 passed.
- Fast gate, after the rebase: `just check-changed chantier/batch-35/cr-610-a-griller-with-no-writer-files-and-grill`: passed (exit 0; lint, lock and release notes ok, 327 tests passed in 23 of 225 test files).
