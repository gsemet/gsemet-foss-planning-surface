# CR-605 verification

Head: b3585fac4d4c92f2d6750447751e9f58429a9e48

Base: origin/main 912219faa1b1d3f202347547d788a0c6d45a7c0e (the head's parent). The worktree was clean and the PR's `headRefOid` equal to the head, before and after.

Every claim below is judged at b3585fa. Files are in `verifier/evidence/`.

## How

- `verifier/probe.py <scratch> <cli src>` runs the real CLI as a subprocess on a scratch repository: `file` x2, `open`, `foreman set --epoch 1`, `take CR-101 --epoch 1`. For each call it prints the exit code, the notes and asks counts, and whether a hash of the planning folder changed. The batch is parallel; its Foreman number is 1.
- Head source: the worktree's. Base source: `git archive origin/main` extracted under the worktree's ignored `.pytest_cache/` (no git worktree made). The extract and the scratch projects are removed.
- Outputs: `after-head-cli.txt`, `before-base-cli.txt`.

## Claim 1: the four accept the right number, and none needs it

`probe.py` at the head, sections "right number", "before the command name", "no number":

```
note CR-101 a note --epoch 1    exit 0; notes,asks (0,0)->(1,0)
log CR-101 --epoch 1            exit 0; planning folder unchanged
handoff CR-101 --epoch 1        exit 0; planning folder unchanged
asks --epoch 1                  exit 0; planning folder unchanged
asks an ask --epoch 1           exit 0; (1,0)->(1,1)   ask A-1
--epoch 1 note|log|handoff|asks|asks <text>   all exit 0, same effects
note|log|handoff|asks|asks <text>, no --epoch all exit 0, same effects
```

On the base, the same calls with `--epoch` exit 2 (`unrecognized arguments: --epoch 1`, or `invalid choice` before the name), and without it exit 0.

## Claim 2: a stale number exits 3 and records nothing

Head, numbers 9 and 0, after and before the command name; each of `note`, `log`, `handoff`, `asks`, `asks <text>`, `handoff --log`, `note --draft`, `asks --read A-1`:

```
exit 3; planning folder unchanged
error: stale Foreman: Foreman n°9 of batch-01, which is now at Foreman n°1; stop now
```

With a live `--lease 1` and `--epoch 9`, `note`, `log` and `handoff` also exit 3 with the planning folder unchanged: the lease is not renewed. With `--lease 7 --epoch 1` each of the three exits 3 `claim lost`, nothing written: each flag is checked as before.

## Claim 3: `handoff <cr> --log --epoch N` prints the events

Head: `handoff CR-101 --log --epoch 1` and `--epoch 1 handoff CR-101 --log` exit 0 and print the events (`add`, `take lease=1`, `driver note`, `driver lease`). Base: exit 2.

## Claim 4: with the right number or none, behaviour is unchanged

- Head, with against without `--epoch 1`: `log`, `handoff`, `asks` identical stdout, stderr and exit code (`after-head-cli.txt`, "same output").
- Base against head, no `--epoch`, same scratch project (`verifier/compare.py`): `log`, `asks`, `handoff --log` identical. `handoff` differs in one line only, its `cli:` line, which names the build's own folder (checked with `diff`).
- `note` without `--epoch` records one note and prints `ok` on both builds.

## Claim 5: `--help` of the four names both forms

Head: `note|log|handoff|asks --help` exit 0, each shows `--epoch EPOCH ... stale exits 3` and ``--epoch N` before the command name`.

## Claim 6: the new and changed tests fail on the previous code and pass at the head

`pytest -n 4 test_steering_epoch.py test_near_misses.py test_help_topics.py test_near_misses_help.py`, the head's test files on the base source (`before-base-tests.txt`):

```
8 failed, 58 passed
```

Failed: the five `test_an_epoch_is_optional_and_a_stale_one_is_refused` cases, `test_normalize_rewrites_only_the_near_misses`, `test_an_epoch_before_the_command_is_read_before_handoff_too`, `test_every_topic_stays_within_its_figure`. At the head (`after-head-tests.txt`): `66 passed`. `test_the_epoch_commands_are_the_parsers` and the `--help` test are unchanged files that read the list, so they pass on both; claims 1 and 5 cover them.

## Claim 7: `just check` green on the three systems; the long gate in CI

`gh pr checks 619`, run 48547304736, PR head b3585fa, all `pass`:

```
just check (ubuntu-latest)  (windows-latest 1/2, 2/2)  (macos-latest 1/2, 2/2)
just eval-dry-run (ubuntu-latest)  (windows-latest)
just scenario (ubuntu-latest)
```

macOS 2/2 was pending at the start and passed during this verification (`gh run view`: `conclusion: success`).

No local `gate` log exists at this head and I ran none: the project's long gate is the pipeline's `just scenario (ubuntu-latest)` job, passed above (`handoff CR-605` shows no local gate line; `log CR-605` ship event: `no long gate passed at b3585fa`). A local Windows `scenario`, owed by the top of a stack before it is called ready to merge, is not proved here.

## Claim 8: the PR description

- Four refused with exit 2 before: claim 2's base run. Deliverables: claims 1 to 5.
- Cards: `git diff origin/main...HEAD` shows the two sentences about `note` and nothing else; `git grep` finds no other "`note` takes no `--epoch`".
- Blast radius: the diff adds the option to four parsers and four list entries; claim 4.
- `log` moved, file at the limit: base `commands/driver.py` has 400 lines, `MAX_FILE_LINES = 400` (`test_code_targets.py`); head 380 and `facts.py` 381. The diff shows the body unchanged but for `stale_epoch`.
- Known gap: `direct-mode-epoch.md` at the head still says "Any other command or `order` kind (...) refuses `--epoch` (exit 2), except `access`"; false for the four. `next`, `judge`, `inbox` are in the base's `EPOCH_COMMANDS`, which the passing parser test ties to the parsers. Disclosed in the PR; the specification limits card edits.
- Review: `log CR-605`: `r1 approved at 67b6676..., committed as 8b9da162`. Carried to b3585fa: `git range-diff` shows `8b9da162 = b3585fac`, same `git patch-id --stable`.
- No `.agents/changes/` path in the diff (13 files); no issue line; no image.

Wording: Test plan: "- [ ] New or changed tests (they fail on the previous code)" -> "- [x] New or changed tests (they fail on the previous code), at `b3585fa`"
Wording: Test plan: "- [ ] CI green at `<sha7>` (pending)" -> "- [x] CI green at `b3585fa`"

## Not failures, for the record

- The shared `--epoch` help says "missing on a steering command exits 2"; on these four a missing number is accepted, as the specification asks.
- The request's sentence "every command a steering session runs accepts `--epoch`" is met for the four it names. Other commands, `rules` for one (asserted in `test_near_misses.py`), still refuse it; the specification puts them out of scope.

## Description pass (posted body, b3585fa)

`gh pr view 619 --json body,title,headRefOid,baseRefName`: head b3585fac4d4c92f2d6750447751e9f58429a9e48, base main. `git diff --stat origin/main...HEAD`: 13 files, as claim 8.

- Renders: sections and the details fold are well formed; no image, no empty section.
- The two test-plan Wording lines above are applied: both boxes are checked, at `b3585fa`.
- CI box: `gh pr checks 619`, all eight jobs `pass`, macOS 1/2 and 2/2 included.
- Review box: `log CR-605`: `r1 approved at 67b6676..., committed as 8b9da162`; carried to b3585fa (claim 8, `git range-diff`).
- Verified box: `log CR-605`: `verdict result=VERIFIED head=b3585fa...`.
- Decisions: `02-answers.md`: steering-epoch-Q1 (human); the stale exit 3 on all four was settled by the recommended option, rightly under Autonomous decisions.
- Deliverables and Known gaps: claims 1 to 5 and 8. Internal reference only under Internal references; no issue line.
- Wording: none left.

VERIFIED
