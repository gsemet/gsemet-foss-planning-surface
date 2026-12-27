# CR-128 restack onto CR-131
result: done, tree clean, head 2efe1b3 on a08b629 (CR-131); was 079ca0d on 8a57c23 (CR-125). Not pushed.
fast gate: the rules name none. Run instead, Python 3.12: `just style-check lint requirements-lint typecheck refresh-requirements-guideline`, `pytest -n auto`, `sphinx-build -W`, `release_notes.py --check`, `okfreq validate requirements`.
gate result: pass. 2788 passed, 17 skipped, coverage 96.23%; 44 requirements, 0 errors, 0 warnings.
not run: `just changelog`, `refresh-all-examples`, `requirements-report`.
open: none (every conflict keeps both intents)

## Commit 1 (b718a71 -> 7d11364), 8 files

### docs/source/how-to/okfreq-build-requirement-base.md, one paragraph
Kept both: CR-131's clause on `follows` and `known_deviation`, then CR-128's sentence on `okfreq move`.

### docs/source/reference/okfreq-configuration.md, two table rows
`retired_ids` row from CR-128 (retire and move), `scopes` row from CR-131 (names the standard it follows).

### requirements guideline, 3 copies (shipped, installed, example), "approved" bullet
CR-131's longer bullet (`known_deviation`), then CR-128's new bullet on `okfreq move`.
`okfreq init requirements --force` reports the installed copy up to date.

### requirements/tiers/strs/okfreq/StRS-OKFSCHEMA-OKFREQ-001.md (`derived_by`, Links) and swrs/okfreq/index.md
Both entries kept, OKFREQ-022 (CR-128) before OKFREQ-023 (CR-131). Requirements lint and coverage check: 0 changes.

### tests/test_examples.py
Each side added one showcase outcome and wrote 17. Count set to 18, both assertions kept.

## Commit 2 (079ca0d -> 2efe1b3)
No conflict; range-diff says unchanged.
