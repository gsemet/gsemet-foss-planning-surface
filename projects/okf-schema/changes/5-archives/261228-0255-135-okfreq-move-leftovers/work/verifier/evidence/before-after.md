# CR-135: before and after (command-line text, no screen change, no screenshot)

Before: base `6b640df` (`origin/main`, `src` extracted with `git archive` into the scratch folder, run with `PYTHONPATH`).
After: head `083969f` (the worktree's installed `okfreq`). `<v>` stands for the scratch folder.
Reproduce: run the scripts of `work/verifier/` with the worktree's `.venv` Python (`c123.py`, `c45.py`, `c6.py`, `c7.py`, `c89.py`).

| Case | Before (6b640df) | After (083969f) |
|---|---|---|
| `validate`, marker without fragment under `Web/tests/` | exit 0, `0 errors, 2 warnings` | exit 1, `Error: Web/tests/test_x.py:3: ...`, `1 errors, 1 warnings` |
| `status`, finding starting with `W:\` (injected) | `"errors": 0` | `"errors": 1` |
| `validate` and 12 other commands, no `config.yml` | exit 1, traceback `FileNotFoundError` | exit 1, `Error: no config.yml in <v>\c4, nor in its requirements, .agents/requirements or .github/requirements folder` |
| `move`, empty `scopes:` | `TypeError: 'NoneType' object is not iterable` | `Error: unknown scope: export; config.yml has: none` |
| `scope`, empty `scopes:` | `null` | `{}` |
| `move`/`purge`, copies folder held open | result kept, folder left, nothing said | result kept, `Warning: the folder of copies could not be removed: <v>\c7t\okfreq-move-...` |
| `config-merge`, `missing_markers: loud` | exit 0, written; next `validate` refuses the config | exit 1, `Error: <v>\src.yml: unsupported missing_markers: loud; ...`, file unchanged |
