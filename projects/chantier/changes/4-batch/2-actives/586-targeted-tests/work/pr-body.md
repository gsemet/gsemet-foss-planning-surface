## Summary

Every step of a change ran the whole test suite, which made each change slow to get ready. Agents that work on one part of a change (writing, reviewing, proving) now run only the tests the change selects. The whole suite still runs before the first push and in CI.

## Deliverables

`just check-changed [base]` is `just check` with only the test step narrowed; `just test-changed --list` shows the selection without running it.

| Changed since the merge base | Test files selected |
| --- | --- |
| a `test_*.py` file | that file |
| a Python module of the CLI (deleted or renamed too) | the files that import it, directly or through a test helper |
| anything else, a card or the web client included | nothing more |
| `pyproject.toml`, `uv.lock`, or a tests file that is not `test_*.py` | the whole suite |

In every case, the test files that import no `chantier` module (they read the cards, docs and manifests) are selected too.

| Who | Fast gate |
| --- | --- |
| an agent working on one step of a change | `just check-changed <base>` (new) |
| the agent that drives the change, a session outside a batch | `just check` (as before) |

## Blast radius

Developer tooling and project rules only; nothing shipped to users changes. A plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

- A push after the first one is covered by CI, with no new whole local run: settled by the coordinating agent and reported to the user, who may change it.
- `just test-changed` passes its arguments through, so both a base and `--list` work.
- The `origin/main` default lives in the script only, not in the recipes, so it is written once.
- A tests-folder file that is not a `test_*.py` file selects the whole suite, a data file or a file in a subfolder included: the specification words it that way.
- pytest runs as `python -P -m pytest`, which keeps the repository root off the import path, as with `just test`.

## Known gaps

- The selection reads Python imports only: a change to the web client, a JSON or YAML file or a card selects no test beyond the ones that always run. The whole run before the first push and CI see the rest.
- A test that reaches a changed module only through another source module is not selected.
- A change to the package's own `__init__.py` selects none of its importers, as in the rule that was measured.
- No test covers how the changed files are read from git (committed, staged, unstaged, untracked, renamed); it was checked by hand on a scratch clone.
- A push after the first one has no whole local run before it; CI runs the whole suite on it.

<details>
<summary>Details</summary>

## Changes

- `scripts/changed_tests.py` (new): the changed files (committed, staged, unstaged, untracked) since the merge base, the selection, then pytest with the options of `just test`. A failing git command is an error with git's text; an empty selection never calls pytest.
- `justfile`: `test-changed` and `check-changed`; `check`, `test` and `lint` unchanged.
- `AGENTS.md`: the first rule says who runs which gate.
- `CONTRIBUTING.md`: one line in "Daily work".
- `skills/chantier/scripts/cli/tests/test_changed_tests.py` (new).

## Human decisions

- A red test may be found after the pull request exists instead of before it.
- The change belongs to a validated program to shorten the time a change takes to be ready.

## Impacts

Developers get two recipes; agents working on one step of a change wait less for tests. No visual change.

## Test plan

- [x] New tests `test_changed_tests.py` at `58c3cb4` (the script they call is new)
- [x] Local gates at `58c3cb4`: `just check` passes (3865 passed, 39 skipped, Windows)
- [ ] Evidence: selection lists compared, a red test and an unknown base exit non-zero, recipes under Windows PowerShell
- [x] Review: approved at `58c3cb4`
- [ ] Verified
- [ ] CI green

## Internal references

CR-586 targeted-tests

🤖 Generated with [Claude Code](https://claude.com/claude-code)

</details>
