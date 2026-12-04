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

## Description pass (1fbcdeb)

Posted description read with `gh --repo gsemet/chantier pr view 540 --json body,title,headRefOid`: `headRefOid` `1fbcdebb8f1e6bf789d6f35d3fcc4428738f0997` (equals `git rev-parse HEAD`). Checked against `git diff --stat ee292cad..1fbcdebb` (29 files, 75 insertions, 39 deletions), `git diff ee292cad..1fbcdebb`, and claims 1-9 above (which stand). Rule: `help verifier-description`.

Holds:
- Starter table: each of the 14 cards it names is in the diff with the rule (claims 3-4; `chief-of-staff.md`, `topics/{retro-critic,retro-route,grill-specify,grill-critic-steps,demo,config}.md`, `concepts.md`, `foreman.md`, `topics/cr-workers.md`, `stack-driver.md`, `topics/{stack-restack,stack-record,conflicts}.md`).
- Facts sample: `folder:`, `work:`, `scratch:` in that order, `work:` = `<CR folder>/work` (claim 1); from `crs.work(repo, c)` (`crs.py:41`, "The CR's work folder"; claim 8); none for the stack driver (claim 2) or the QA driver (`test_driver_prompt.py`: `any(work:) == (which in {"change","release"})`).
- Five worker cards (investigator, verifier, coder, debugger, conflict-resolver) gain the `<work folder>` sentence: in the diff.
- Autonomous decisions: `roles.yaml` gains `brief` in the stack driver's `commands` (diff); the test that requires it is `test_roles_data.py:173-203` (`spelled in role.commands`); `test_brief.py` is 400 lines (`wc -l`); copilot `start-generic-agent` means reworded (diff).
- Known gaps: real T3 Code run marked **UNVERIFIED** with its bullet; the out-of-scope `roles.yaml` touch disclosed.
- Changes and Test plan: nine starter cards parametrized (`STARTERS`, 9 entries); 7 of 9 fail at the base and 3 `work:` assertions fail (claim 6); `check-prepush.log`: `3507 passed, 39 skipped in 253.50s`; eval dry run 31 of 31; scenario log first line names `1fbcdebb…` (claim 9); CI 5 jobs SUCCESS (claim 9); SHAs `ee292ca` base, `1fbcdeb` head are right. Review box: the record's note "r1 approved at ee292cad…, committed as 1fbcdebb" (the reviewed tree is the head's commit). Renders: sections and the `<details>` fold close; no images.

Fails:
- A delivered change unmentioned: `cr-driver.md`, `release-driver.md` and `pr-template.md` each gain the gloss "`<work folder>`: the `work:` line of (your|the CR's) facts" (diff hunks at `cr-driver.md:5`, `release-driver.md:3`, `pr-template.md:7`); neither Deliverables (it names only the five worker cards) nor Changes mentions them.
- Blast radius says "three host rows of means text": the diff edits seven rows' means, three in `claude-code.json` (`start-spec-writer`, `start-spec-critic`, `start-retro-critic`) and four in `copilot.json` (the same three plus `start-generic-agent`).
- Blast radius "The brief grows by about 100 to 350 bytes per role": not true per role. `test_brief_bytes.py`'s pinned (rounded) figures do not move for spec-writer, spec-critic, board-griller, retro-critic, demo-explorer, griller and qa-driver; the card deltas measured (`git show <sha>:<card> | wc -c`) include foreman.md +59 and cr-driver.md +50, below 100 for a brief with no `work:` line (the Foreman's). Narrow it to the roles whose card or facts changed, or state the measured range.

NOT VERIFIED

## Description pass 2 (1fbcdeb)

Posted description re-read with `gh --repo gsemet/chantier pr view 540 --json body,title,headRefOid`: `headRefOid` `1fbcdebb8f1e6bf789d6f35d3fcc4428738f0997` (equals `git rev-parse HEAD` in the worktree). Diff: `git diff --stat ee292cad..1fbcdebb` (29 files, 75 insertions, 39 deletions). The code proof (claims 1-9) and the holds of pass 1 are carried from 1fbcdeb: same head, unchanged sections.

Brief bytes measured with `python -m pytest -p no:cacheprovider -q -s tests/test_brief_bytes.py -k each_roles` (the `brief-bytes role=… bytes=…` line it prints), at the base in the CR-553 worktree (`ee292cad`) and at the head here (`1fbcdebb`), both 18 passed:

| role | base | head | delta |
| --- | --- | --- | --- |
| cr-driver | 8189 | 8239 | +50 |
| release-driver | 7559 | 7608 | +49 |
| stack-driver | 7373 | 7720 | +347 |
| coder, conflict-resolver, debugger, investigator, verifier | 4042, 3974, 3720, 3925, 5521 | 4131, 4063, 3809, 4014, 5610 | +89 each |
| inspector | 4469 | 4469 | 0 |
| chief-of-staff | 9272 | 9380 | +108 |
| foreman | 6848 | 6907 | +59 |
| qa-driver, spec-writer, spec-critic, board-griller, retro-critic, demo-explorer, griller | — | — | 0 |

Each delta equals the card's own (`git show <sha>:skills/chantier/references/<card> | wc -c`: coder 1682→1771, cr-driver 5178→5228, stack-driver 4990→5337, foreman 4925→4984, chief-of-staff 7125→7233), so in this world the `work:` line adds no counted byte; in a real run it adds `work: <CR folder>/work`, whose length is the path's.

The three fixes:
- Changes now names `cr-driver.md`, `release-driver.md` and the PR template (bullet 4), and Deliverables says the same: holds (diff hunks `cr-driver.md:5`, `release-driver.md:3`, `pr-template.md:7`).
- Blast radius "seven host rows of means text (three in the Claude Code host, four in the Copilot host)": holds (`claude-code.json`: `start-spec-writer`, `start-spec-critic`, `start-retro-critic`, +3 lines; `copilot.json`: those three +3 lines and `start-generic-agent` reworded).
- Blast radius byte growth: fails. "The briefs of the roles that have a CR folder grow by about 100 to 350 bytes": the 350 is the stack driver's +347, and the stack driver has no CR folder (the description says so itself under Deliverables); the CR-folder roles' card part grows 0 to 89 bytes (inspector 0, release-driver +49, cr-driver +50, five workers +89), plus the `work:` line, whose size is the path's. "the other roles' briefs do not change in size": false for the stack driver (+347). "the Foreman's and the Chief of Staff's grow by under 150": holds (+59, +108).

Other claims re-checked against the diff: the starter table (14 cards, all in the diff), the `work:` sample and its source `crs.work`, the five worker cards, Autonomous decisions (`roles.yaml` `brief`, `test_brief.py` at 400 lines, copilot `start-generic-agent`), Known gaps, the Test plan (9 `STARTERS`, `test_brief_bytes.py` figures raised to the next 100 above each measured head value: all 18 head values are under their pins): hold.

Failed: Blast radius byte growth (stack driver's +347 put on the CR-folder roles, and "the other roles' briefs do not change in size" false for it).

NOT VERIFIED

## Description pass 3 (1fbcdeb)

Posted description read with `gh --repo gsemet/chantier pr view 540 --json body,title,headRefOid`: `headRefOid` `1fbcdebb8f1e6bf789d6f35d3fcc4428738f0997` (equals `git rev-parse HEAD`). Only the Blast radius byte sentence changed since pass 2; the other sections are carried from 1fbcdeb: same head, same text, held in passes 1-2 (re-read: the starter table, the facts sample, Autonomous decisions, Known gaps, Changes and Test plan agree with the diff).

Brief bytes re-measured, each worktree with its own code (`chantier.__file__` printed under each worktree's `src/`), from `skills/chantier/scripts/cli`: `uv run --no-sync --project <worktree> python -m pytest -p no:cacheprovider -q -s tests/test_brief_bytes.py -k each_roles`, base in the CR-553 worktree (`git rev-parse HEAD` = `ee292cad514415157529887a7c42a2b5d3b5027b`, clean), head here; both `18 passed, 2 deselected`. Re-run at the head on cr-driver, coder, inspector: same figures.

| role | base | head | delta |
| --- | --- | --- | --- |
| stack-driver | 7373 | 7720 | +347 |
| cr-driver | 8189 | 8299 | +110 |
| release-driver | 7559 | 7668 | +109 |
| coder, conflict-resolver, debugger, investigator, verifier | 4042, 3974, 3720, 3925, 5521 | 4191, 4123, 3869, 4074, 5670 | +149 each |
| inspector | 4469 | 4529 | +60 |
| chief-of-staff | 9272 | 9380 | +108 |
| foreman | 6848 | 6907 | +59 |
| qa-driver, spec-writer, spec-critic, board-griller, retro-critic, demo-explorer, griller | 3424, 3050, 2862, 2861, 2762, 2888, 5638 | same | 0 |

Card deltas (`git show <sha>:skills/chantier/references/<card> | wc -c`): cr-driver 5178→5228 (+50), release-driver 4850→4899 (+49), coder 1682→1771 (+89), inspector 2109→2109 (0), foreman +59, chief-of-staff +108, stack-driver +347. The remaining +60 on every CR-folder brief is the `work:` line (the inspector's +60 is that line alone). Pass 2's head figures (cr-driver 8239, workers +89, inspector 0) left that line out; they were wrong, and the rewritten sentence was built on them.

Blast radius byte sentence:
- "The stack driver's brief grows by about 350 bytes": holds (+347).
- "the CR Driver's, the release Driver's and the workers' ... by under 100": fails (+110, +109, +149).
- "(except the inspector's, which is unchanged)": fails (+60, its `work:` line).
- "the Foreman's and the Chief of Staff's by under 110": holds (+59, +108).
- "the other roles' briefs do not change in size": holds (qa-driver and the six others, 0).

Test plan "pinned figures raised ... rounded up to the next 100": holds, every head figure is at or under its pin (cr-driver 8299 ≤ 8300, verifier 5670 ≤ 5700, coder 4191 ≤ 4200, inspector 4529 ≤ 4600, ...).

Failed: Blast radius byte growth (CR Driver +110, release Driver +109, workers +149, not under 100; the inspector +60, not unchanged). A right wording: stack driver about 350, the workers about 150, the CR and release Drivers and the Chief of Staff about 110, the inspector and the Foreman about 60, the others unchanged.

NOT VERIFIED

## Description pass 4 (1fbcdeb)

Posted description read with `gh --repo gsemet/chantier pr view 540 --json body,title,headRefOid` (saved: `work/verifier/pr-body-pass4.json`, body as `work/verifier/pr-body-pass4.md`): `headRefOid` `1fbcdebb8f1e6bf789d6f35d3fcc4428738f0997`, equal to `git rev-parse HEAD` in the worktree. `diff` of the posted body against `work/pr-body.md` (CR removed): no difference.

Brief bytes re-measured at the head: `uv run --no-sync --project <worktree> python -m pytest -p no:cacheprovider -q -s tests/test_brief_bytes.py -k each_roles` from `skills/chantier/scripts/cli`: `18 passed, 2 deselected`, the same 18 head figures as pass 3 (cr-driver 8299, release-driver 7668, stack-driver 7720, coder 4191, conflict-resolver 4123, debugger 3869, investigator 4074, verifier 5670, inspector 4529, chief-of-staff 9380, foreman 6907, the seven others unchanged). Base figures carried from pass 3 (ee292ca: same base commit, not re-run).

Blast radius byte sentence, against pass 3's deltas:
- "The stack driver's brief grows by about 350 bytes": +347, holds.
- "the workers' (inspector excepted) by about 150": coder, conflict-resolver, debugger, investigator, verifier +149 each, holds.
- "the CR Driver's, the release Driver's and the Chief of Staff's by about 110": +110, +109, +108, holds.
- "the inspector's and the Foreman's by about 60": +60, +59, holds.
- "the other roles' briefs do not change in size": qa-driver, spec-writer, spec-critic, board-griller, retro-critic, demo-explorer, griller 0, holds.

Rest of the description re-checked briefly against the diff and passes 1-3 (Summary, Deliverables and starter table, facts sample, the seven host rows, Autonomous decisions, Known gaps with its UNVERIFIED line, Changes, Human decisions, Test plan, CI and gates at `1fbcdeb`): carried from 1fbcdeb: same head, these sections' text unchanged since pass 3 and held there. No wrong claim found.

VERIFIED
