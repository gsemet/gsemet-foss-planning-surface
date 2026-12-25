# CR-683 verification

Result: VERIFIED
Head: 3c30038e8a060078a1e2f6ab2e45a90f9cadf861
open: none
Note: `just check (ubuntu-latest)` is red at this head by one test inherited from the base (C12); it has to turn green before a merge (CR-682's fix).

C1 to C12: judged at this head, against base `baff6199171024b5be6161cdb53a865aa29731ba`; nothing carried, nothing `UNVERIFIED`.

## Claims

C1 VERIFIED at 3c30038. The key is read and refused as specified, and the three readers that crashed at 42f232a now work with the specification's example described. Output: `verifier/evidence/environments-described-r4.txt`.
- `r4.py cli`, 26 of 26, scratch surface: `models coder` and `models` exit 0 and say what they say with nothing described. `models set coder claude-sonnet-5` -> `wrote projects/demo/chantier.yaml`, root untouched. `models set inspector claude-opus-5-6 --surface`, then `verifier ... --surface` -> `wrote chantier.yaml`, the `environments` block kept byte for byte, `hosts` appended. `models <role>` reads each back. `environments` lists both machines.
- The same run, repository that plans for itself: `models`, `models coder` and three `models set` exit 0 (`wrote chantier.yaml`), block kept; with `hosts` before the block and a comment after it, the write lands in `hosts` and the list stays whole.
- `r4.py api surface`, 13 of 13, scratch board: `config.get` 200 for both projects, no `environments` row; `project.state` 200; `griller.get` (the board's Griller's model read) 200, available, with a model; `config.put` of a model and of `surface.slots`, dry run and real, 200, the block kept; `config.get` and `griller.get` after the saves 200.
- `r4.py api solo`, 8 of 8, repository that plans for itself: `config.get`, `project.state`, `griller.get` 200; `config.put` answers 409 "the configuration is read-only with no planning surface: edit chantier.yaml by hand", file unchanged (the board writes a surface's file only).
- A wrong form through `models`: `chantier.yaml:8: environments: "slots" is a whole number, 0 or more`, exit 2, no traceback.
- `flow.py cases`, the 16 C1 lines all PASS: the example read as written; nine wrong forms refused with `chantier.yaml:<line>:` (no name, names equal but for case, no slots, slots not a number, negative, two `main`, unknown key, tags not a list, `main: maybe`); a `take` under a malformed key records nothing; a project's file on a surface refuses the key; `playbook` accepts it beside `surface`; with nothing described `environments` says so and names the key.

C2 VERIFIED at 3c30038 (`flow.py cases` and `r4_c2.py`, real `take` on scratch records).
- None described, `surface.slots` unset and 4: exits, outputs and record equal to the base, but for the take line of `next`, which gains "or a wait for an environment" (section 5): `verifier/evidence/nothing-described-*`.
- 2+2+1: the full main machine refuses naming the others; Box takes two and Mac one; full Mac and Box refuse, recording nothing; `environments` counts 2, 2, 1. With limit 4 the fifth is refused by the surface though the Mac is free. A machine at 0 slots takes no one.
- The first `flow.py cases` run had 3 failures of the probe: its base export had no `agents/` folder ("no agent file for the cr-driver on the claude host"). With the export completed, `r4_c2.py` passes 19 of 19.

C3 VERIFIED at 3c30038 (`flow.py cases`): 10 rounds of two concurrent `take ... --environment Mac`, one per project, exactly one got the slot each time (demo 8, other 2). Another project's open QA order counts on the main machine; `order qa` on a full one is refused; the QA order holds no slot elsewhere.

C4 VERIFIED at 3c30038 (`flow.py cases`): a logged-in name not described is refused with the key to add; a described name that never logged in keeps the first CR's refusal; `--later` refuses an undescribed name; nothing recorded.

C5 VERIFIED at 3c30038 (`flow.py cases`): `environments` shows tags, sentence, held and free slots and the login; `next --epoch` ends with the `machine:` line; a quoted or later-section `machine:` is not a need; a tag and a need of one word change neither order nor result; no line recommends a machine.

C6 VERIFIED at 3c30038 (`flow.py cases`): elsewhere with no or a blank `--why`, a usage error with the form; on the main machine, by default or by name, no line; elsewhere the ask line with the reason; `take stack --environment` refused; `--later` without `--why` or `--environment` refused.
- `r4_restart.py`, 4 of 4: a CR already working on the full Mac, taken there again without `--why` -> usage error giving the form; with `--why --reclaim` -> taken, its own slot not counted; a second CR -> `no slot on Mac`.

C7 VERIFIED at 3c30038 (`flow.py cases`): `--later` prints the ask, takes no slot and keeps the status; `next` goes on with the following CRs, asks at each call to check the machine that was not full, and names the CR again when a slot frees; `status` shows the wait; a later `take` ends it; refused on a working CR and with nothing described.

C8 VERIFIED at 3c30038 (`flow.py cases`): a waiting CR gets no reservation of the freed slot, which the other project takes. Control without `--later`: the slot stays demo's and the other project is refused.

C9 VERIFIED at 3c30038 (`flow.py cases`): slots lowered under the running number refuse the next `take`; both Drivers keep working; no `take` is due and `next` says why; a new Driver for a CR already working there passes.

C10 VERIFIED at 3c30038: own run through a scratch board (`flow.py login` 4 of 4, `flow.py remote` 7 of 7, `flow-remote.log`), stopped and confirmed ended. CI's `just scenario (ubuntu-latest)`: unit `remote-driver` 14/14, 40.6 s of a 110 s budget.

C11 VERIFIED at 3c30038: `git diff baff619 3c30038` on `foreman.md`, `griller.md`, `griller-skill.md`, `spec-writer.md`, `concepts.md` and `topics/remote-driver.md` adds the rules (choice by need, tags, sentence and slots; one-line reason; `--later`; the need in plain words; the `machine:` line; the stack rule). Agent bodies of the two hosts: 17 of 17 identical; the CR touches no agent file. `test_brief_bytes.py` raises spec-writer to 3800, board-griller 3700, griller 9200, foreman 8700, run by CI's tests.

C12 VERIFIED at 3c30038 for what is the CR's. `gh pr checks 735` (`headRefOid` 3c30038):
- pass: `just check (windows-latest, 1/2)` (lint and release notes) and `2/2`, `just eval-dry-run` ubuntu and windows, `just scenario (ubuntu-latest)`.
- fail: `just check (ubuntu-latest)`, `1 failed, 5241 passed, 71 skipped`: `test_remote_steps.py::test_gate_and_push_run_on_the_machine_and_are_recorded` (`assert 0 == 4`, line 107). The base's PR 736 at baff619 fails the same single test (`1 failed, 5205 passed, 71 skipped`): inherited, not this CR's.
- Windows run of `scenario`: not run at this head and not owed by this CR. It is a stack batch, where only the top owes it (AGENTS.md): CR-688 and CR-689 sit on this branch, and `status` reads `long gate owed: CR-689`. `handoff CR-683` shows the long gate unticked, its last pass (`work/gates/20261225-104155.log`) at 42f232a.
- `just mod` is not owed.

## Before and after, and limits

- `verifier/evidence/before-after.md`. At the base: no `environments` command, `take --why` and `--later` unrecognized, a machine at 0 slots not limited. C1's crash at 42f232a against the same calls now.
- The C1 to C9 cases run on copies of one scratch surface with a stand-in `plansync` entry in `board.json` (as `scenario/run_scenario.py` does); C10 and the `config.*` and `griller.get` calls used real scratch boards, all stopped and confirmed ended.
- A real second machine was not shown: "another machine" is a second clone. The PR's description is not judged.
- Outside the claims: `topics/remote-driver.md` says a lost Driver is taken again with `--environment <name>` and does not name `--why`, which that `take` needs; the usage error gives the form.
