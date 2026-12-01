# CR-518 verification (third pass, same head)

Head: 0830cbb3dbacf3e8637998576202221e46d559df

Third pass: `git rev-parse HEAD` in the worktree, the remote branch and the PR's headRefOid all give
0830cbb3dbacf3e8637998576202221e46d559df, worktree clean (`git status --short` empty). Claims 0 to 7
below keep their SHA: carried from 0830cbb: same head, nothing changed since the second pass. Only
claim 8 (the PR description) is judged again.

Setup: head = the CR worktree `chantier.worktrees/batch-33-CR-518` at 0830cbb (clean); base = a
detached worktree `chantier.worktrees/batch-33-CR-518-vbase` at 2f1b7e84 (CR-517's new head, the
PR's base), removed after. `C = uv run --no-sync --project <head worktree> chantier`; the base is
read with the head's CLI and `--skill <base>/skills/chantier` (`git diff --quiet 2f1b7e84 HEAD --
skills/chantier/scripts/cli/src` → `src identical`). NO_COLOR unset for pytest.

The restack, measured (every claim below was re-run at 0830cbb all the same):

```text
$ git merge-base HEAD 2f1b7e84          → 2f1b7e84f034cbe281cdc363d75cf37c7737225f
$ git range-diff f0af4792..f3b6652 2f1b7e84..HEAD
1:  f3b6652f = 1:  0830cbb3 docs(cards): delete the ten help topics that only print other topics' pages
$ git rev-parse f0af4792^{tree} 2f1b7e84^{tree} f3b6652^{tree} HEAD^{tree}
ad06364a…  ad06364a…  33ed7ea8…  33ed7ea8…
```

Old and new base have the same tree, and so do old and new head: the patch is identical.

## Claim 0: the diff holds only what the spec allows (0830cbb)

`git diff --stat 2f1b7e84 HEAD`: cr-driver.md (4), foreman.md, release-driver.md, stack-driver.md,
topics.json (184 +-), topics/ci-beside-gate.md, topics/ci.md, topics/cr-prompt.md,
topics/release-ship.md, topics/stack-deliver.md, tests/test_help_topics.py (+37). 11 files, 49+,
192-; no file deleted; `src` identical; `git diff --stat 2f1b7e84 HEAD -- docs` empty.

## Claim 1: topic count 202 → 192 (0830cbb, base 2f1b7e84)

```text
$ C --skill <base>/skills/chantier help | head -1
topics: 202; help <topic> prints one, help --for <role> lists a role's
$ C help | head -1
topics: 192; help <topic> prints one, help --for <role> lists a role's
```

## Claim 2: each of the ten names answers `no topic` (0830cbb)

`C help <name>`, exit 1 each:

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

Control at the base: `help direct` printed nine sections (`direct-mode-p2.md`, `direct-mode-epoch-p1.md`,
`direct-mode-accept-p1/p2.md`, `direct-mode-switch-p1..p4.md`, `direct-mode-back.md`).

## Claim 3: `refused-push` and `stack` print only their own pages (0830cbb)

```text
$ C help refused-push | grep '^--- '
--- references/topics/refused-push.md ---
--- references/topics/refused-push-steering.md ---
$ C help stack | grep '^--- '
--- references/topics/stack.md ---
```

Base: refused-push printed refused-push, -answer, -steering, -judgement, -gate, -route, -run;
stack printed stack.md and stack-outside.md.

## Claim 4: `help --for` lists (0830cbb)

```text
cr-driver exit 0 trouble-*: trouble-worker trouble-remote trouble-gate trouble-git  removed hits: 0
release-driver exit 0 trouble-*: trouble-worker trouble-remote trouble-gate trouble-git  removed hits: 0
stack-driver exit 0 trouble-*: trouble-worker trouble-remote trouble-gate trouble-git  removed hits: 0
chief-of-staff exit 0 trouble-*:  removed hits: 0
foreman exit 0 trouble-*:  removed hits: 0
griller exit 0 trouble-*:  removed hits: 0
```

Base: `--for cr-driver` listed `trouble: a worker fails, an escalation, a remote command fails, a
gate to stop, a git command in the wrong place`; `--for chief-of-staff` held 9 of the ten.

## Claim 5: no pointer to a removed name remains (0830cbb)

`git grep -nE "help <n>([^-a-z]|$)" -- . ':!docs/proofs' ':!evals/results'`: 0 lines for each of
the ten.

`git grep -nE "\`<n>\`"` (same exclusions): trouble 0, stack-run 0, batch-start 0, batch-end 0,
release-procedure 0; release 11 (the CR kind, the `release` command/record field, a lock method, a
JS event kind); grill 6 (the `board@1` action, the record field, a JS module); steering 7 (a record
field, eval text); direct 19 (the mode word); ready-to-merge 14 (the ask word only). Each hit read:
none is a topic pointer.

Pointer edits (`git grep -noE "help (trouble-gate|direct-mode|trouble-remote|trouble-worker|stack-asks)\`"`):
cr-driver.md:23 trouble-gate; foreman.md:3 direct-mode; ci-beside-gate.md:6, ci.md:6,
release-ship.md:9 trouble-remote; cr-prompt.md:6 trouble-worker; stack-deliver.md:4 stack-asks. The
four-entry "Rare cases" text found once in each of cr-driver.md, release-driver.md, stack-driver.md
(`git grep -c`: 1, 1, 1).

docs/protective-rules.md (unchanged): `grep -nE "(topic |help |\`)(<ten>)([^-a-z]|$)"` hits only
P1/D1 (the ask word), P5 and A25 (`release go`), P6 (prose); no line names a removed topic.

## Claim 6: the tests (0830cbb; base 2f1b7e84)

Head (`chantier.__file__` = head worktree's src):

```text
$ python -m pytest test_help_topics.py test_card_homes.py test_brief_bytes.py -q
57 passed in 11.26s
$ ... test_help_topics.py -rA -k "holds_a_text or every_help_pointer or a_line_names_exists or only_prints"
PASSED test_help_topics.py::test_every_topic_a_line_names_exists
PASSED test_help_topics.py::test_every_topic_holds_a_text_of_its_own
PASSED test_help_topics.py::test_a_topic_that_only_prints_other_topics_pages_is_named_with_them
PASSED test_help_topics.py::test_every_help_pointer_of_the_cards_names_a_topic
4 passed, 17 deselected
```

Head's test_help_topics.py copied into the base worktree (removed after), run with the base's src
(`chantier.__file__` = …-vbase\skills\chantier\scripts\cli\src\chantier\__init__.py):

```text
E         Left contains 10 more items:
FAILED test_help_topics_headprobe.py::test_every_topic_holds_a_text_of_its_own
1 failed, 1 passed, 19 deselected
```

`verifier/pointer_probe.py <base> <head>` (the head's pointer test, base cards vs head topics):

```text
base cards vs head topics: 10 dead
  cr-driver.md:23, cr-driver.md:33, foreman.md:3 (help direct), release-driver.md:31,
  stack-driver.md:33, topics/ci-beside-gate.md:6, topics/ci.md:6, topics/cr-prompt.md:6,
  topics/release-ship.md:9 (help trouble), topics/stack-deliver.md:4 (help stack-run)
head cards vs head topics: 0 dead
```

`verifier/pointer_probe_basetest.py` (the base's pointer test): `base cards vs head topics: 7 dead`;
the three "Rare cases" lines are what the extension adds.

## Claim 7: brief bytes at or under the unchanged ceilings (0830cbb)

`test_brief_bytes.py` and `test_card_homes.py` unchanged (`git diff --quiet 2f1b7e84 HEAD -- …` →
unchanged); ceilings in the file: cr-driver 11_200, release-driver 10_600, stack-driver 10_400,
foreman 23_900. `pytest -s`:

```text
head: cr-driver 11170, release-driver 10571, stack-driver 10385, foreman 23839; 18 passed
base: cr-driver 11106, release-driver 10512, stack-driver 10326, foreman 23834; 18 passed
```

## Claim 8: the PR description (0830cbb) — re-judged, passes

Second pass failed on Test plan lines 63..66 naming `f3b6652` with no carry. Now:

```text
$ gh pr view 504 --repo gsemet/chantier --json body -q .body | grep -nE '`[0-9a-f]{7,40}`'
63:- [x] Local gates at `0830cbb` (carried from `f3b6652`: clean rebase, identical patch): `just check`: pass (2995 passed, 19 skipped); after the rebase `test_help_topics.py`, `test_card_homes.py`, `test_brief_bytes.py`: 57 passed
64:- [x] Evidence at `0830cbb` (verified): `chantier help` first line `topics: 202` before, `topics: 192` after; ...
65:- [x] Review: approved at `0830cbb` (carried from `f3b6652`)
$ gh pr view 504 --json headRefOid,isDraft,state,baseRefName
0830cbb3dbacf3e8637998576202221e46d559df  true  OPEN  chantier/batch-32/cr-517-delete-the-dead-help-pages-of-the-forema
```

Every SHA names the head or says `carried from f3b6652` with its reason; the reason holds (restack
above: range-diff `=`, identical trees 33ed7ea8; log `carry ... verdict_from=f3b6652`, `r1 approved at
f0af4792…, committed as f3b6652`). Evidence line 64 matches claims 1 to 3, judged at 0830cbb. The
Verified and CI boxes are unchecked (`<sha7>`), left for this verdict and CI. The rest of the
description (table, 202 → 192, the refused-push/stack pages, protective-rules, brief bytes) matches
claims 1 to 7 (carried from 0830cbb: same body sections, unchanged).

`ship`'s `off:` list, latest call (`chantier log CR-518`):

```text
2026-12-01T22:11:30Z driver ship pr=…/pull/504 … head=0830cbb3dbacf3e8637998576202221e46d559df draft=True off=['no long gate passed at 0830cbb (`chantier gate`)']
```

The one remaining `off:` is the long gate, waived for this CR (gate: waived (O-11, stack), validated by
CR-546): not run, as the waiver says.

Gate: long gate waived (O-11); `just check` carried from f3b6652 (the Driver's pass, `before first
push at f3b6652: just check: pass`; CI at f3b6652 all 5 jobs pass) for the identical tree.

VERIFIED
