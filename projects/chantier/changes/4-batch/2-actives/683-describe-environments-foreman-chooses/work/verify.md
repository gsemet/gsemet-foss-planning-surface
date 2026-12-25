# CR-683 verification

Result: NOT VERIFIED
Head: 42f232a06c4773bb58460a7126a87c97673770d5
Failed:
- C1, "With environments described, `models`, `models set` and the Configuration page crash"
C2 to C12: verified at this head. UNVERIFIED: none.

## C1 With environments described, `models`, `models set` and the Configuration page crash

C1 FAILED at 42f232a. The key itself is read and refused as specified, but once any environment is described, three readers of the same files crash. A regression of the CR: they work with nothing described.

Command: `flow.py config <tree>` (output in `verifier/evidence/models-with-environments.txt`), over a scratch surface whose root `chantier.yaml` holds the specification's example, then over a repository that plans for itself.

| Command | Nothing described | Example described |
|---|---|---|
| `models coder --host claude` | exit 0 | exit 1, `TypeError: sequence item 0: expected str instance, dict found` |
| `models set coder claude-sonnet-5 --host claude` | exit 0 | the same traceback, exit 1, after the project's file was written |
| `models set ... --surface --host claude` | exit 0 | the same traceback, exit 1, after the surface's file was written (the block is kept) |
| `models` in a repository that plans for itself | exit 0 | the same traceback |

The board's Configuration page (`config.get` on a scratch board, `verifier/evidence/config-page-500.txt`): 500 `Internal Server Error` with PC and Mac described; 200 (74309 bytes) with the file removed; 500 again once restored.

Cause: `_flat` in `skills/chantier/scripts/cli/src/chantier/playbook/edit.py:311` joins every list of the merged configuration as texts; `environments` is a list of maps. The same view also feeds `config.put` and the board's Griller (`board/griller_host.py:216`): read in the code, not run.

C1's other points, all at 42f232a (`flow.py cases`, 16 checks, the one failure being the row above):
- The example: `environments` -> `Battle Station [windows]: 0 of 2 held, 2 free; the main machine` and `Mac [mac, gpu]: 0 of 1 held, 1 free; logged in; my laptop, often closed in the evening, no CUDA`.
- Refused with `chantier.yaml:<line>:`: no name (2), names equal but for case (4), no slots (2), slots not a number (3), negative (3), two `main` (6), unknown key (4), tags not a list (4), `main: maybe` (4). A `take` under a malformed key is refused and records nothing.
- A project's file on a surface: `chantier.yaml:1: environments: set in the planning surface's root ...`. A repository planning for itself: `environments` lists both. `playbook` accepts the key beside `surface`.

## Claims verified

C2 VERIFIED at 42f232a (`flow.py cases`, real `take` on scratch records).
- None described, `surface.slots` unset and 4: exits, outputs and record equal to base 819fd0a, but for the take line of `next`, which gains "or a wait for an environment" (section 5 of the specification): `verifier/evidence/nothing-described-*`.
- 2+2+1: `no slot on PC for CR-103: 2 of 2 (demo 2); other environments: Box 2 of 2 free, Mac 1 of 1 free [mac, gpu]`; Box takes two and Mac one; full Mac and Box refuse, recording nothing.
- 2+2+1 with limit 4: the fifth is refused `no surface slot for ...` though the Mac is free. A machine at 0 slots: `0 of 0`, the CR stays queued.

C3 VERIFIED at 42f232a: 10 rounds of two concurrent `take ... --environment Mac`, one per project: exactly one exit 0 each time (demo 4, other 6), the other `no slot on Mac for CR-101: 1 of 1`. Another project's open QA order fills PC: `no slot on PC for CR-101: 1 of 1 (other 1)`; `order qa` on a full PC is refused; the QA order holds no slot elsewhere.

C4 VERIFIED at 42f232a: `Old is not described: add it under environments in <file> (name, slots)`; described and never logged in: `Ghost has not logged in for demo (...)`, the base's text; `--later` refuses an undescribed name; record unchanged.

C5 VERIFIED at 42f232a: `environments` and the end of `next --epoch` show tags, sentence, held and free slots, the login and `CR-102 machine: gpu`; a quoted or later-section `machine:` is not a need; with tag `gpu` removed, `next` differs by the tag alone; no line matches recommend, suggest, prefer, best or should.

C6 VERIFIED at 42f232a: elsewhere with no or a blank `--why`, exit 1 with the form; on the main machine, by default or by name, no line; elsewhere `started CR-103 -> Mac: needs the GPU`; `take stack --environment` refused; `--later` without `--why` or `--environment`, exit 1.

C7 VERIFIED at 42f232a: `--later` prints `CR-102 waits for Mac: needs Xcode`, holds no slot and leaves the CR queued; `next` names the following CRs, asks at each call to check the machine that was not full, and names a waiting CR `(a slot freed on PC)` once its machine frees; `status` shows the wait; a later `take` ends it; `--later` on a working CR, or with nothing described, is refused.

C8 VERIFIED at 42f232a, limit 1: after a hand-back, the waiting CR gets no reservation, `other` is told and takes the slot. Control without `--later`, same order: the slot stays reserved for `demo` and `other` is refused `reserved for demo`.

C9 VERIFIED at 42f232a: PC lowered to 1 with two working: the next `take` is refused `2 of 1 (demo 2)`, both stay working, `next` shows no due take and `no environment has a free slot (PC 0 of 1 free)`; a reclaim of a working CR passes.

C10 VERIFIED at 42f232a, own run through a scratch board (`flow.py remote`, 7 of 7): Mac at one slot; first taken there, second refused, then `--later`, `next` names the third, taken on PC; the first handed back from the Mac's clone; the second named `(a slot freed on Mac)` and taken. The gate's unit `remote-driver`: 12/12.

C11 VERIFIED at 42f232a: `git diff 819fd0a HEAD` on `foreman.md`, `griller.md`, `griller-skill.md`, `spec-writer.md` and `concepts.md` adds the rules (choice by need, tags, sentence and slots; one-line reason; `--later`; the need in plain words; the `machine:` line); the stack rule is in `topics/remote-driver.md`. Agent bodies of the two hosts: 17 pairs, 17 identical. `test_brief_bytes.py`: spec-writer 3800, board-griller 3700, griller 9200, foreman 8700, run by CI's `just check`.

C12 VERIFIED at 42f232a. `gh pr checks 735` (`headRefOid` 42f232a): `just check` ubuntu, windows 1/2 and 2/2, `eval-dry-run` ubuntu and windows, `just scenario (ubuntu-latest)`: all pass. Windows long gate, `work/gates/20261225-104155.log`: `gate CR-683 branch chantier/batch-37/cr-683-describe-the-environments-the-foreman-ch head 42f232a06c4773bb58460a7126a87c97673770d5`, `result: pass` (`handoff CR-683`: long gate passed; two budget warnings, `stack` and `surface-board`). `just mod` is not owed.

## Before and after, and limits

- `verifier/evidence/before-after.md`. At base: no `environments` command, `take --why` and `--later` are unrecognized, `tests/test_environments.py` fails to import `environment_slots`.
- `tests/test_environments.py` run alone because the CR adds it: `python -m pytest -p no:cacheprovider .../tests/test_environments.py -q` -> `33 passed`. No test of it reaches the crash of C1.
- The C1 to C9 cases run on copies of one scratch surface with a stand-in `plansync` entry in `board.json` (as `scenario/run_scenario.py` does), since no board serves them; C10 and `config.get` used a real scratch board, stopped and confirmed ended.
- A real second machine was not shown: "another machine" is a second clone. The PR's description is not judged.
