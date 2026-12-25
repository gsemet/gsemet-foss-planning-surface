# CR-683 investigation
Smallest change: a parser for the `environments` key; a new `core/environment_slots.py` (count, check, lock,
lines, wait); `take --why/--later`; a `chantier environments` command; the wait in `takeable`; cards and docs.
Questions for the user: none. Risks:
R1 Modules at the 400-line limit
R2 `--why` when nothing is described
R3 Which `take` checks an environment's slot
R4 Every environment full: due, alarm, surface reservation
R5 Where the wait is recorded
R6 Main-machine name and CRs on an environment no longer described
R7 Older builds refuse the new key
R8 `machine:` line read as a backlog summary
R9 Values derived from card text and sizes

## Files and entry points

`SRC` = `skills/chantier/scripts/cli/src/chantier`; base is CR-681 (819fd0aa, ca369bf9).

Description (spec 1)
- New `SRC/playbook/environments_check.py`, on the pattern of `surface_check.py` (`surface_key`, `misplaced`).
- `SRC/playbook/config.py`: `_KEYED` and the unknown-key message (about line 322).
- `SRC/playbook/layers.py` `read_user`: refuse the key outside the surface file when `repo.external`; the
  in-repo project's root file is allowed.
- Loader on the model of `limits.load_surface` / `plugin_files.read_surface_limits`. `yaml_subset` already
  reads a block list of mappings with `tags: [a, b]`; `main: yes` arrives as the text "yes".

Limits (spec 2)
- New `SRC/core/environment_slots.py`. Count `rails.held(d)` (working CRs and open QA orders) over
  `surface_projects` + `surface_batches.open_record`; `environment` None counts on the main entry; names
  casefolded. In-repo project: its own batch only (no `surface_root`), `changes_lock` already serialises.
- Lock: `surface_slots.locked` returns early when `cap(repo) is None`; it must also lock when environments
  are described. No import cycle between the two modules (`test_code_targets.py` refuses one).
- `commands/driver.py` `take` (the only writer of `status="working"`, line 174), `commands/orders.py`
  `_qa_folder`, `commands/take_environment.plan` (main name -> `Move(None)`; undescribed name refused).

Command, flags, views (spec 3 and 4)
- `declare/driver.py` `take`: `--why`, `--later`. New declare + commands module for `environments`;
  `commands/registry.py` GROUPS; `cli.py` FULL_OUTPUT (else the output is cut); `roles.yaml` `commands:` of
  foreman and chief-of-staff (help and brief read it).
- `commands/next_advice.py` (`_due_lines`: environment lines, `machine:`, waits); `status/due.py`
  (`_takes`, `_take_item` sentence); `commands/batch_status_rows._cr_row` and `_status_cr` (the wait).
- `machine:` reader: same shape as `summaries/origin.issue_url` on `03-change-spec.md`.

Cards and docs (spec 5)
- `references/`: foreman.md, topics/remote-driver.md (line 11), griller.md, griller-skill.md,
  spec-writer.md, topics/config.md, concepts.md "Words".
- AGENTS.md "no setup" bullet, CONSTITUTION.md (new section; re-read the CR-681 text near lines 316 and 522),
  docs/configuring-a-project.md, docs/protective-rules.md, scenario/README.md, scenario/run_scenario.py
  `remote_driver` (line 3834). docs/agents-and-models.md has no environment text.

## Risks

### R1 Modules at the 400-line limit
`orders.py` 400, `driver.py` 399, `layers.py` 397, `rails.py` 395, `plugin_files.py` 394, `config.py` 383.
`tests/test_code_targets.py` fails past 400. The new logic goes in the new modules, and even the call sites
need lines freed or moved out first.

### R2 `--why` when nothing is described
Spec section 4 says a `take` elsewhere without `--why` is a usage error; "With nothing described, chantier
works as before this CR" (Goal, and C2). Recommended reading, which satisfies both and matches
`remote-driver.md` line 11: require `--why` only once environments are described. CR-681's tests and the
scenario's `take --environment` calls then stay valid; any C10 step added with a description needs `--why`.

### R3 Which `take` checks an environment's slot
- Batch and surface checks are skipped when the CR is already `working`. A `take` that moves a working CR
  from one environment to another must still check the target; a restart on the same one must pass.
- `commands/access.py:128` calls `check_take_all` with no target: an environment check placed inside it
  would report the main machine as the only one. Check in `take` with the resolved target instead.
- `take stack` holds no slot.

### R4 Every environment full: due, alarm, surface reservation
- `due` prints a `take` and `stack_upkeep.idle` alarms after `IDLE_MIN` (20) minutes whenever a CR is
  takeable and a batch slot is free. When no described environment has a free slot, both must be held back,
  as `surface_words.take_held_back` does (`stack_upkeep.stopped` already reads it).
- `surface_slots._load` would still count such a project `ready` for a freed surface slot. The spec excludes
  only waiting CRs; excluding the all-full case too is consistent with C8's purpose.
- The "check <machine>" item of a wait is due at every heartbeat: it also raises the `due` count on
  `status`'s `state:` line.

### R5 Where the wait is recorded
- Not a `take` event: `slot_series.steps` counts `take` as holding a slot.
- Not `CrEntry.waits`: typed waits block the CR, and `words.waits` flows into STATUS files (never publish).
- A new `CrEntry` field plus a new event kind. `status/steps.py` and `board/state.EVENT_KINDS` ignore
  unknown kinds, so neither publishes it. `take` clears it.
- Readers: `status/words.takeable` (covers due, next, board, surface reservation), and
  `status/takeable.Track` + `idle_slots.takeable_now` (the replay behind the alarm and the retro).
  `stack_final.moving` uses `can_start`, not `takeable`, so a waiting CR keeps the batch moving.
- "Named when a slot frees" against "check the machine": the CLI cannot know the reason, so record whether
  the environment was full at `--later` time.
- `_why_not` / `idle_text` in `surface_words` need "waits for <environment>".

### R6 Main-machine name and CRs on an environment no longer described
- `take_environment.plan` requires a login for every name: the main entry's name must map to the main
  machine first, with no reason and no line.
- A working CR whose environment was removed from the file (or taken before any was described) counts
  nowhere.
- `due._take_command` prints no `--environment`: following it for a CR held elsewhere moves it to the main
  machine (CR-681 behaviour, now also against the main machine's slots).

### R7 Older builds refuse the new key
Unknown keys are refused. A process still on an older build (a running Board, a plugin copy, the main
checkout before the merge) errors on a surface file that carries `environments`. Say so in the PR and in
docs/configuring-a-project.md: restart them before writing the key. Do not add it to the real surface file
during this batch.

### R8 `machine:` line read as a backlog summary
`board/backlog.py:41` skips only `issue:` and `kind:` lines under a title; add `machine:`.

### R9 Values derived from card text and sizes
- `tests/test_brief_bytes.py` BRIEF_BYTES: chief-of-staff 12_900, griller 9_100, board-griller 3_579,
  foreman 8_300, spec-writer 3_600. Raise those exceeded, with a docstring line naming CR-683.
- `tests/test_cards_free_slots.py` pins foreman.md phrases ("never your doubt, ...", "the user's priority
  note ...", and others): keep them or update with the card.
- `tests/test_card_homes.py` ties each rule of docs/protective-rules.md to a card.
- Copies of the replaced rule: `foreman.md:13`, `topics/remote-driver.md:11`, `status/due.py:88` ("a hold or
  a park keeps a CR back").

## Questions for the user

None.

## Evidence plan

- Kind: CLI behaviour, one configuration key, card and document text.
- Before and after: new `tests/test_environments.py`, C1 to C9 in-process on prepared states (patterns:
  `test_surface_slots.py` for two projects, `remote_world.py` for a second machine). "Before" is C2's
  nothing-described rows: output and record unchanged. C11 by card phrase checks and brief byte figures.
- Scenario: C10 in the `remote_driver` unit, listed in scenario/README.md.
- Gates: workers `just check-changed <base>`; PR `check` and `eval-dry-run` jobs, `just scenario
  (ubuntu-latest)`, Windows `scenario` by the batch's shape; `just mod` not owed.
- Visible output is plain command text (no Board page, diagram or coloured output): no screenshot; the PR
  may quote `environments`, one refusal and one `next` from a fixture with invented names.
- Cannot be shown: a real second machine or one switched off (the Foreman reads that by the host's means),
  and two surfaces sharing a machine, which are not counted together.

No test or gate was run for this map: it is a reading of the code at the worktree's head.
