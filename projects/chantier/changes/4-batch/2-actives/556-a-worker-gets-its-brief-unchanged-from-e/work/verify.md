# Verify CR-556

Head: 1fbcdebb8f1e6bf789d6f35d3fcc4428738f0997

All claims judged at 1fbcdeb, with the worktree's CLI
(`uv run --no-sync --project C:/Users/gaeta/Projets/chantier.worktrees/batch-33-CR-556 chantier --project <surface>/projects/chantier ...`),
worktree clean (`git status --short` empty).

## 1. A worker's brief holds `work:` right after `folder:`, before `scratch:` (1fbcdeb)

Command: `brief inspector CR-556 --batch batch-33`, `brief coder CR-556 --batch batch-33`, `brief verifier CR-556 --batch batch-33` (each exit 0), then
`grep -n -E "^(folder|work|scratch):"` on the brief files they name:

```text
CR-556-inspector.md:46:folder: .../556-a-worker-gets-its-brief-unchanged-from-e (work/, evidence/)
CR-556-inspector.md:47:work: C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/chantier/changes/4-batch/2-actives/556-a-worker-gets-its-brief-unchanged-from-e/work
CR-556-inspector.md:48:scratch: .../556-a-worker-gets-its-brief-unchanged-from-e/work/scratch
CR-556-coder.md:51:folder: ... (work/, evidence/)
CR-556-coder.md:52:work: .../556-a-worker-gets-its-brief-unchanged-from-e/work
CR-556-coder.md:53:scratch: .../work/scratch
CR-556-verifier.md:56:folder: ... (work/, evidence/)
CR-556-verifier.md:57:work: .../556-a-worker-gets-its-brief-unchanged-from-e/work
CR-556-verifier.md:58:scratch: .../work/scratch
```

Absolute, forward slashes. Result: pass.

## 2. A role with no CR folder holds no `work:` line (1fbcdeb)

Command: `brief stack-driver --batch batch-33` (exit 0, brief `none-stack-driver.md`), `brief retro-critic --batch batch-33` (exit 0, brief `none-retro-critic.md`);
`grep -c -E "^(folder|work|scratch):"` on each: `0` and `0`. (`brief stack-driver stack` is refused without a lease: `error: brief: stack-driver stack needs --lease <n>, the Driver's lease on its unit`, exit 2; the QA/stack case with a unit is covered by the test of claim 5: `any(work:) == (which in {"change","release"})`.) Result: pass.

After claims 1-2 the five brief files were rewritten with the main checkout's CLI, so they point again at the CLI their facts name.

## 3. No starter card copies a first line from `playbook` (1fbcdeb)

Command, in `skills/chantier/references`: `grep -n "first line" topics/retro-critic.md topics/retro-route.md chief-of-staff.md topics/grill-specify.md topics/grill-critic-steps.md`:

```text
topics/grill-specify.md:5:- A refused first line ends that agent: replace the line with `<time> <new id> restart: refused first line`, run `brief` again and start one new writer with its output, passed unchanged, and no message to the refused one. ...
```

No "copied from `playbook`". `grep -n -E "copied from|copying the line"` on those five plus `topics/demo.md` and `concepts.md` finds only `concepts.md:103` "... a first line copied from `playbook` is never a prompt." (the new clause). Result: pass.

## 4. The stack driver's card and the three stack topics hold the new sentences (1fbcdeb)

Command: `grep -n unchanged stack-driver.md topics/stack-restack.md topics/stack-record.md topics/conflicts.md`:

```text
stack-driver.md:10:- Start each worker with the agent and model of the `Team:` line, as printed; its prompt is the output of `$CHANTIER brief <role> <cr> --batch <batch>`, passed unchanged, then the `Note:` line of the move ... never cut it with `head`, never rebuild it from the card.
topics/stack-restack.md:5:... A `conflict-resolver` started in the pass gets the output of `$CHANTIER brief conflict-resolver <cr> --batch <batch>`, passed unchanged, then the move's `Note:`; `brief` is run again at each restack, ...
topics/stack-record.md:4:... a `verifier` and an `inspector`, each started with its `brief <role> <cr>`, unchanged, the move going in the `Note:` after it ...
topics/conflicts.md:3:... leaves the CR's patch unchanged ... (pre-existing)
topics/conflicts.md:5:... an `inspector` on that change alone (started with `brief inspector <cr>`, unchanged), ...
topics/conflicts.md:7:- A conflict-resolver's reply (started with `brief conflict-resolver <cr>`, unchanged): ...
```

Also `git diff ee292cad..HEAD -- stack-driver.md`: the line-14 clause "a long text goes to a file in your work folder" becomes "read a long text in parts" (decision Q11). Result: pass.

## 5. The new tests pass at the head (1fbcdeb)

Command, in the worktree: `uv run --locked --group dev pytest -q -p no:cacheprovider skills/chantier/scripts/cli/tests/test_card_homes.py::test_every_starter_passes_the_brief_unchanged skills/chantier/scripts/cli/tests/test_driver_prompt.py skills/chantier/scripts/cli/tests/test_brief_bytes.py`
Output: `44 passed in 18.74s`. Includes `test_brief_bytes.py` (its docstring names CR-556). Result: pass.

## 6. The same tests fail on the base (before at ee292cad)

Detached worktree at ee292cad514415157529887a7c42a2b5d3b5027b under `work/scratch/base` (git-ignored, removed after), the head's two test files copied in with `git show 1fbcdebb:<path>`; same pytest command with `-rfE`:

```text
FAILED test_card_homes.py::test_every_starter_passes_the_brief_unchanged[stack-driver.md]
FAILED ...[topics/retro-critic.md]
FAILED ...[topics/retro-route.md]
FAILED ...[chief-of-staff.md]
FAILED ...[topics/grill-specify.md]
FAILED ...[topics/grill-critic-steps.md]
FAILED ...[topics/demo.md]
FAILED test_driver_prompt.py::test_the_commands_print_each_drivers_brief_line_and_its_brief_holds_the_prompt[change]
FAILED test_driver_prompt.py::test_the_commands_print_each_drivers_brief_line_and_its_brief_holds_the_prompt[release]
FAILED test_driver_prompt.py::test_a_round_prints_the_workers_line_and_the_template_line_holds_no_parenthesis
10 failed, 14 passed in 6.65s
```

The `[change]`/`[release]` failures: `AssertionError: assert False == ('change' in {'change', 'release'})` (no `work:` line). foreman.md and cr-workers.md already passed at the base, as the spec says. Detail: `verifier/evidence/before-after.md`. Result: pass (the tests discriminate).

## 7. Host rows agree on the three hosts; agent files untouched (1fbcdeb)

Command: `grep -n -A8 '"start-(retro-critic|spec-writer|spec-critic)"' claude-code.json copilot.json t3code.json | grep brief`:

```text
claude-code.json-204: "The prompt is the output of `$CHANTIER brief spec-writer`, unchanged."
claude-code.json-218: "The prompt is the output of `$CHANTIER brief spec-critic`, unchanged."
claude-code.json-232: "The prompt is the output of `$CHANTIER brief retro-critic`, unchanged."
copilot.json-202:     "The prompt is the output of `$CHANTIER brief spec-writer`, unchanged."
copilot.json-216:     "The prompt is the output of `$CHANTIER brief spec-critic`, unchanged."
copilot.json-230:     "The prompt is the output of `$CHANTIER brief retro-critic`, unchanged."
t3code.json-202:  ... `task` carrying the brief prompt from `$CHANTIER brief spec-writer`.
t3code.json-215:  ... `task` carrying the brief prompt from `$CHANTIER brief spec-critic`.
t3code.json-228:  ... `task` carrying the brief prompt from `$CHANTIER brief retro-critic`.
```

`git diff --stat ee292cad..HEAD -- agents com.github.copilot`: empty output, exit 0. Result: pass.

## 8. The `work:` line comes from the one work-folder function (1fbcdeb)

`git diff ee292cad..HEAD -- skills/chantier/scripts/cli/src`: `facts.py` imports `work` and adds `f"work: {work(repo, c).as_posix()}"`; no other `src/` change. Result: pass.

## 9. Gates and PR description (1fbcdeb)

- Long gate: `work/gates/20261202-210241.log` first line `gate CR-556 branch chantier/batch-33/cr-556-a-worker-gets-its-brief-unchanged-from-e head 1fbcdebb8f1e6bf789d6f35d3fcc4428738f0997`, last `result: pass at 1fbcdebb8f1e6bf789d6f35d3fcc4428738f0997` (no new gate run needed).
- `just check` pre-push log ends `exit 0`; `eval-dry-run.log` ends `dry run: 31 of 31 cases as expected`.
- `gh pr view 540 --json headRefOid,isDraft,statusCheckRollup`: head `1fbcdebb8f1e6bf789d6f35d3fcc4428738f0997`, draft `true`, `just check (ubuntu-latest/macos-latest/windows-latest)`, `just scenario (ubuntu-latest)`, `just eval-dry-run (ubuntu-latest)`: all SUCCESS.
- PR body: Summary, Deliverables (the three facts lines and the starter table match claims 1-4), Autonomous decisions (the `brief` word added to the stack driver's `commands` in `roles.yaml`, confirmed by diff; the copilot `start-generic-agent` alignment), Known gaps (no real T3 Code run, marked UNVERIFIED; `roles.yaml` touched though out of scope, disclosed). Consistent with the diff. Result: pass.

## Not shown, not claimed

A run of a real T3 Code agent reading its brief (spec "Evidence", and the PR's Known gaps).

VERIFIED
