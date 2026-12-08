# Workers test what they changed; the whole suite runs before the push

Short name: `targeted-tests`. Batch batch-34.

## Goal

A CR is ready sooner because its workers no longer run the whole test suite at each step. They run the tests selected by what the CR changed. The whole suite still runs before the push (the Driver's run) and in CI.

This is entry 3 of the program of the study CR-580 (`cr-dev-speed`, `experiments/04-program.md`, figures in `experiments/02-gates.md`, candidate (b)), validated by the user on 2026-12-08. The study's estimate: 8 min off the median go-to-ready of batch-33. On 235 archived CRs, the selection ran a median 15 % of the test time (mean 36 %) and would have run 18 of 27 past red test files. The 9 missed ones are seen one step later, by the Driver's run or CI.

## What changes

### 1. The selection: a new script, `scripts/changed_tests.py`

It is the study's `imports` rule (the function `selected(..., "imports")` of `02-analyse.py`), applied to the test files of `skills/chantier/scripts/cli/tests/` at the head under test.

**What changed** is the CR's whole diff, not the last round's: the files that differ between the merge base of `<base>` and `HEAD`, and the working tree, committed, staged, unstaged and untracked alike. A renamed file counts under both names. `<base>` is an argument, `origin/main` when none is given.

**Selected:**

1. every changed `test_*.py` file that still exists;
2. every test file that imports a changed module of `skills/chantier/scripts/cli/src/chantier/`, directly or through a helper module of the tests folder (`conftest.py`'s imports are not followed). A deleted or renamed module still counts as changed;
3. every test file that imports no `chantier` module, always (they read the cards, docs and manifests).

**The whole suite is selected** when `pyproject.toml` or `uv.lock` changed, or any file of the tests folder that is not a `test_*.py` file (`conftest.py`, a helper, a data file).

The rule reads Python imports only. A change to a non-Python file under `src/` (the web client's JavaScript, a JSON or YAML file) or to a card selects no test beyond points 1 and 3. This is the rule the study measured; the whole run stays later.

**Running.** The script prints one line with the base and the count (`<n> of <m> test files selected`, and why when it is the whole suite), then runs pytest on those files with the options of `just test` (`-q -n auto --dist worksteal`) and returns pytest's exit code. `--list` prints the selected files and runs nothing. With nothing selected it says so and exits 0; it never calls pytest with an empty file list, which would run everything. A base git cannot resolve, or any failing git command, is an error with git's text and a non-zero exit: no test run, no other base tried.

### 2. The recipes: `justfile`

- `just test-changed [base]`: the script above.
- `just check-changed [base]`: `lint`, then the selected tests, then `release-notes`. It is `just check` with only the test step narrowed.

`just check`, `just test` and `just lint` keep their behaviour.

### 3. The project's rule: `AGENTS.md`

The first bullet ("Run `just check` before you hand back; it must pass on Linux, macOS and Windows.") is amended to say:

- a chantier worker (a subagent a Driver starts: Coder, Inspector, Verifier, Conflict resolver, Debugger) runs `just check-changed <base>` as its fast gate in place of `just check`, with the base named on the `worktree:` line of its brief (in a stack, the branch below), and does not run the whole suite;
- everyone else, the CR's Driver and a session outside a batch included, still runs `just check`;
- `just check` must still pass on Linux, macOS and Windows.

The bullet "Before a CR's first push, its Driver runs `just check` in the worktree…" keeps its `just check` requirement. A worker can still run a named test (`just test <file>`), for instance to reproduce a red that the selection does not include.

Keep the added text short: the rule names the recipe and who runs it; the selection rule is described in the script's docstring, not in `AGENTS.md`.

### 4. `CONTRIBUTING.md`, "Daily work"

The command list gains `just check-changed` with one line: the lint and the tests the change selects, a worker's gate; `just check` stays the run before any PR.

### 5. No shipped card changes

The study names the Coder and Inspector cards. The shipped cards serve every project, and already defer to "the fast gates named in the project's rules" (`coder.md`, `conflict-resolver.md`, `debugger.md`, `cr-driver.md`). A recipe of chantier's own repository does not go into them, and `AGENTS.md` ranks above them. So the wording lands in `AGENTS.md` only, and `skills/chantier/references/` is untouched.

### 6. A test: `skills/chantier/scripts/cli/tests/test_changed_tests.py`

Few, parametrized and fast cases, calling the script's selection in-process:

- a changed source module selects the test files that import it, also through a helper, and not an unrelated one;
- a deleted module still selects its importers;
- a changed test file is selected;
- a file importing no `chantier` module is always selected;
- `pyproject.toml`, `uv.lock`, `conftest.py` or a helper changed: the whole suite;
- an empty selection runs no pytest.

At least one case reads the real tests folder and source tree at the head under test, not a copy, and shows that a change to a real module selects a real test file that imports it.

## Decisions carried from the answers

1. The user validates CR-580's program and wants its changes in batch-34 (2026-12-08).
2. CR-580, entry 4, answered yes (2026-12-08): a red may be found after the PR exists instead of before. That change belongs to the CR `ci-is-the-gate`, not here.

Spec critic: no. Destination: the running batch batch-34.

## Out of scope

- The eval dry run left to the Driver and CI (`worker-dry-run`, entry 1).
- CI shards (`ci-shards`, entry 2). CI keeps running the whole suite.
- Moving the Driver's pre-push gate to CI (`ci-is-the-gate`, entry 4). It touches the same `AGENTS.md` area: whichever of these CRs lands later keeps the other's wording. Once `ci-is-the-gate` is in, the whole run before a push that this CR relies on is replaced as that CR says.
- The workers' long-gate runs (entry 5), the parallel dry run (entry 6), the long gate in CI (entry 7).
- Applying the selection to the Driver's pre-push run or to CI.
- Any selection rule wider than `imports` (such as the study's `package` rule), and any change to the CLI, the cards or the hooks.

## Evidence

- The new tests pass, and `just check` passes in the worktree at the pushed head.
- In the worktree, `just check-changed <base>` is green and its count line is shown (this CR changes no file that forces the whole suite, unless it touches `pyproject.toml` or a tests helper).
- `just test-changed --list` or the script's `--list`, shown for three change sets made in a scratch copy of the repository: one source module, one tests helper (the whole suite), one card only. For each, the list equals what `selected(..., "imports")` of CR-580's `02-analyse.py` gives at the same head; a deleted module is the one intended difference.
- A failing selected test makes `just check-changed` exit non-zero, and an unknown base does too, with git's text.
- On Linux, macOS and Windows: the CI `just check` jobs green at the PR's head. The recipes are shown to run under Windows PowerShell on the user's machine.
- After the batch, the study's guard (not a gate of this PR): inspection rounds per CR, NOT VERIFIED verdicts per CR and red `main`, against the baseline of `04-program.md`.

## Question for the Chief of Staff

1. Pushes after a CR's first one. Today the project's rule asks the Driver for the whole `just check` before the first push only; before a later push (a fix round after a red or a NOT VERIFIED), the whole suite ran only because the Coder ran it. With this CR, no whole local run precedes such a push; CI runs the whole suite on it.
   - A: leave it to CI. The specification above does this: the Driver's rule is unchanged. It agrees with the user's yes on entry 4.
   - B: the Driver also runs `just check` before every later push. It adds one whole run per such push, which the study's estimate does not count.
