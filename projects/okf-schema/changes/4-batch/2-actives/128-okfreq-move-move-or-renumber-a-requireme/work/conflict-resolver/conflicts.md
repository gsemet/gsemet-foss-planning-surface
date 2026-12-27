# CR-128 restack onto CR-130
result: done, tree clean, head e1d8c5d on f43781d (CR-130); was f797121 on dbe32e4 (CR-131). Not pushed.
fast gate: the rules name none. Run instead, Python 3.12: `just style-check lint requirements-lint typecheck refresh-requirements-guideline release-notes-check`, `okfreq validate requirements`, `pytest -n auto`, `sphinx-build -W`.
gate result: pass. 2873 passed, 17 skipped, coverage 96%; 45 requirements, 0 errors, 0 warnings. Logs: `work/gates/rebase3-*.log`.
not run: `just changelog`, `refresh-all-examples`, `requirements-report`, so not the long gate. C13 (rounds blocker) is untouched.
open: none (every conflict keeps both intents)

## Commit 1 (b1c66fc -> bf715bc), 3 files

### examples/okfreq-examples/showcase.py, one hunk at the end of `run_showcase`
Both new blocks kept whole: CR-130's `wording_rules` (with its closing parenthesis), then CR-128's `move_requirement`. Each works in its own project folder (`worded/`, `moving/`).

### requirements/config.yml, `test_dirs` of scope `okfreq`
Both files listed: `tests/test_okfreq_wording.py` (CR-130), then `tests/test_okfreq_move.py` (CR-128).

### tests/test_examples.py
Each side added one showcase outcome and wrote 18. Count set to 19, both assertions kept. The showcase test passed with it.

## Commit 2 (f797121 -> e1d8c5d)
No conflict; range-diff says unchanged.
