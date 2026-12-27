# CR-133 rebase onto origin/main (72b6d18)
result: rebased with no conflict (da447ec -> 01bf9f3), then commit 32ee883 (override bound and lock); not pushed
gate (at 32ee883, UV_PYTHON=3.12): `just style-check`; `just lint`; `just typecheck`; `uv run pytest tests/test_demo_clips.py -q --no-cov`; `uv lock --check`; `just docs`
gate result: all exit 0; 44 tests passed; docs "build succeeded", no warning
tree: clean (`git status --porcelain` empty), after removing the two CHANGELOG.md lines `just docs` wrote
open: none

## Conflicted hunks
None. git merged `pyproject.toml` and `uv.lock` without a conflict.

## Choices
- `uv.lock`: regenerated with `uv lock`, not edited by hand. Against origin/main it differs only by the pillow entries and the override specifier.
- `pyproject.toml`: main's `[tool.uv]` override and index kept, pillow kept in the dev group; override bounded to `docutils>=0.23.1,<0.24` with a one-line comment. PyPI declares `<0.24` for sphinx 9.2.0 and myst-parser 5.2.1.
- `uv.toml`: stays removed, as on main.
- Commit 32ee883: made on the steering session's order, although the role card says not to commit.

## CHANGELOG.md
The two lines a `just preflight` run had left were removed before the rebase. The same two lines came back with the gate's `just docs` (it runs `cz changelog`); they were removed again on the coordinator's order. Any later `just docs` or `just preflight` writes them back.
