# CR-518 verification

Head: f3b6652feeb7d63e4e97c3ddfc90c41d32993eca

Setup: head = the CR worktree `chantier.worktrees/batch-33-CR-518` at f3b6652 (clean); base =
a detached worktree `chantier.worktrees/batch-33-CR-518-vbase` at f0af4792 (the PR's base,
`chantier/batch-32/cr-517-…`), removed after. The CLI's `src/` is identical at both
(`git diff --quiet f0af4792 HEAD -- skills/chantier/scripts/cli/src` → `src identical`), so the
base is read with the head's CLI and `--skill <base>/skills/chantier`.
`C = uv run --no-sync --project <head worktree> chantier`. NO_COLOR unset for pytest.

## Claim 0: the diff holds only what the spec allows (f3b6652)

`git diff --stat f0af4792 HEAD`: cr-driver.md, foreman.md, release-driver.md, stack-driver.md,
topics.json (184 +-), topics/ci-beside-gate.md, topics/ci.md, topics/cr-prompt.md,
topics/release-ship.md, topics/stack-deliver.md, tests/test_help_topics.py (+37). 11 files, no file
deleted, nothing under `src/`. `docs/protective-rules.md` unchanged (the PR says why; claim 5).

## Claim 1: topic count 202 → 192 (f3b6652, base f0af4792)

```text
$ C --skill <base>/skills/chantier help | head -1
topics: 202; help <topic> prints one, help --for <role> lists a role's
$ C help | head -1
topics: 192; help <topic> prints one, help --for <role> lists a role's
```

## Claim 2: each of the ten names answers `no topic` (f3b6652)

`C help <name>`, each exit 1:

```text
error: no topic trouble; did you mean help trouble-git or help trouble-gate or help trouble-worker?; help lists them all
error: no topic release; did you mean help lease or help release-tag or help release-end?; help lists them all
error: no topic stack-run; did you mean help stack-ends or help stack-drop or help stack?; help lists them all
error: no topic grill; help lists them all
error: no topic batch-start; did you mean help board-restart or help batch-plan or help batch-plan-cut?; help lists them all
error: no topic steering; did you mean help steering-reports or help steering-messages?; help lists them all
error: no topic ready-to-merge; did you mean help release-merged?; help lists them all
error: no topic batch-end; did you mean help batch-plan or help batch-pause or help batch-close?; help lists them all
error: no topic direct; did you mean help direct-mode?; help lists them all
error: no topic release-procedure; did you mean help release-end or help release-merged or help release-notes?; help lists them all
```

Control at the base: `help direct` printed `--- references/topics/direct-mode-p2.md ---` etc.

## Claim 3: `refused-push` and `stack` print only their own pages (f3b6652)

```text
$ C help refused-push | grep '^--- '
--- references/topics/refused-push.md ---
--- references/topics/refused-push-steering.md ---
$ C help stack | grep '^--- '
--- references/topics/stack.md ---
```

Base, same commands: refused-push printed refused-push, -answer, -steering, -judgement, -gate,
-route, -run (7 sections); stack printed stack.md and stack-outside.md. The dropped pages stay
named by the kept ones: `help stack-outside` in topics/stack.md (1), `help refused-push-answer` in
topics/refused-push.md (1), `help refused-push-judgement|route` in refused-push-steering.md (1 line).

## Claim 4: `help --for` lists (f3b6652)

`C help --for <role>`, exit 0 each; names (first field) matched against the ten:

```text
cr-driver:      trouble-worker trouble-remote trouble-gate trouble-git; removed hits: 0
release-driver: trouble-worker trouble-remote trouble-gate trouble-git; removed hits: 0
stack-driver:   trouble-worker trouble-remote trouble-gate trouble-git; removed hits: 0
chief-of-staff: removed hits: 0
foreman:        removed hits: 0
griller:        removed hits: 0
```

Control at the base: `--for cr-driver` listed `trouble: a worker fails, an escalation, …`;
`--for chief-of-staff` listed 9 of the ten.

## Claim 5: no pointer to a removed name remains (f3b6652)

`git grep -nE "help <n>([^-a-z]|$)" -- . ':!docs/proofs' ':!evals/results'` for each of the ten:
no output for any.

`git grep -nE "\`<n>\`"` (same exclusions): `trouble`, `stack-run`, `batch-start`, `batch-end`,
`release-procedure`: 0 hits. `release` (11): the CR kind, the `release` command/record field, a
lock method, a JS event kind. `grill` (6): the `board@1` action and the record field. `steering`
(7): a record field and eval table text. `direct` (19): the mode word `foreman`/`direct`.
`ready-to-merge` (14): the ask word only (asks, the ready line, triggers, rails), no topic pointer.

Pointer edits at the head (grep -no): cr-driver.md:23 `(\`help trouble-gate\`)`; cr-driver.md:33,
release-driver.md:31, stack-driver.md:33 the four `trouble-worker` (a worker fails, an escalation);
`trouble-remote` (a remote command fails); `trouble-gate` (a gate to stop); `trouble-git` (a git
command in the wrong place) entries; foreman.md:3 `help direct-mode`; topics/ci.md:6,
ci-beside-gate.md:6, release-ship.md:9 `help trouble-remote`; cr-prompt.md:6 `help trouble-worker`;
stack-deliver.md:4 `help stack-asks`.

docs/protective-rules.md (unchanged by the CR): a scan for each removed name after a backtick,
`topic ` or `help ` finds only the ask word in P1/D1 ("only after the `ready-to-merge` line") and
the command `release go`; no line names a removed topic. No edited card sentence is quoted there
(no `help trouble`/`help direct`/`help stack-run` anywhere in the repository, above).

## Claim 6: the tests (f3b6652; base f0af4792)

Head:

```text
$ .venv/Scripts/python -m pytest test_help_topics.py test_card_homes.py test_brief_bytes.py -q
57 passed in 13.09s
$ ... test_help_topics.py -rA -k "holds_a_text or every_help_pointer or a_line_names_exists or only_prints"
PASSED test_every_topic_a_line_names_exists
PASSED test_every_topic_holds_a_text_of_its_own
PASSED test_a_topic_that_only_prints_other_topics_pages_is_named_with_them
PASSED test_every_help_pointer_of_the_cards_names_a_topic
```

Head's test_help_topics.py copied into the base worktree, run with the base's src and cards
(`chantier.__file__` = …-vbase\skills\chantier\scripts\cli\src\chantier\__init__.py):

```text
FAILED test_help_topics_headprobe.py::test_every_topic_holds_a_text_of_its_own
E  Left contains 10 more items: {'batch-end': [...], 'batch-start': [...], 'direct': ['direct-mode',
   'direct-mode-switch', 'direct-mode-epoch', 'direct-mode-accept'], 'grill': [...], 'ready-to-merge': [...],
   'release': ['release-take', 'release-tag', 'release-stale'], 'release-procedure': [...],
   'stack-run': ['stack-drop', 'stack-asks', 'stack-ends'], 'steering': [...],
   'trouble': ['trouble-worker', 'trouble-remote', 'trouble-gate', 'trouble-git']}
1 failed, 1 passed
```

(The pointer test passes on the base as a whole because the base's topics still hold `trouble`,
`direct` and `stack-run`.) The base's cards read with the head's pointer test against the head's
topics (`verifier/pointer_probe.py <base> <head>`):

```text
base cards vs head topics: 10 dead
  skills/chantier/references/cr-driver.md:23: help trouble
  skills/chantier/references/cr-driver.md:33: help trouble
  skills/chantier/references/foreman.md:3: help direct
  skills/chantier/references/release-driver.md:31: help trouble
  skills/chantier/references/stack-driver.md:33: help trouble
  skills/chantier/references/topics/ci-beside-gate.md:6: help trouble
  skills/chantier/references/topics/ci.md:6: help trouble
  skills/chantier/references/topics/cr-prompt.md:6: help trouble
  skills/chantier/references/topics/release-ship.md:9: help trouble
  skills/chantier/references/topics/stack-deliver.md:4: help stack-run
head cards vs head topics: 0 dead
```

The same probe with the base's pointer test (`verifier/pointer_probe_basetest.py`) finds 7: the
three "Rare cases" lines (cr-driver.md:33, release-driver.md:31, stack-driver.md:33) are what the
extension adds.

## Claim 7: brief bytes at or under the unchanged ceilings (f3b6652)

`test_brief_bytes.py` unchanged by the CR (`git diff --quiet` → unchanged); `pytest -s`:

```text
head: brief-bytes role=cr-driver bytes=11170       (ceiling 11200)
head: brief-bytes role=release-driver bytes=10571  (ceiling 10600)
head: brief-bytes role=stack-driver bytes=10385    (ceiling 10400)
head: brief-bytes role=foreman bytes=23839         (ceiling 23900)
head: 18 passed in 14.70s
base: 11106, 10512, 10326, 23834; 18 passed
```

These match the PR's quoted before/after figures.

## Claim 8: the PR description (f3b6652)

`gh pr view 504`: headRefOid f3b6652feeb7d63e4e97c3ddfc90c41d32993eca, draft, base the CR-517
branch. Its table, the refused-push/stack before/after, the 202 → 192 count, the protective-rules
statement and the brief-bytes figures match claims 1 to 7. Gate: long gate waived (O-11, stack,
validated by CR-546); `just check` pass at f3b6652 is the Driver's (not re-run, per the order).

VERIFIED
