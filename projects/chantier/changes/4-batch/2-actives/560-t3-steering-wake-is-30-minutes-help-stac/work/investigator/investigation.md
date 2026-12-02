# CR-560 investigation (worktree head 55215b48, base CR-559's branch)

Read only on the worktree: no worktree file written. The measurement is a pytest scratch file under
`work/scratch/test_stack_of_one_probe.py`, run in-process with `work/run_probe.sh`
(`PYTHONPATH=<worktree>/tests;<worktree>/src`, the main checkout's venv, bytecode and cache off, so
it runs the worktree's code and tests' `conftest.py`, `stack_world.py`, `test_stack_chain.build`).

## 1. Section 2.2: a stack down to one CR (measured at the head)

World: `stack_world.stack_of` through `test_stack_chain.build` (3 CRs taken, each in its worktree),
`ship` x3, `stack` (all three `stacked`), then the real `order merged CR-101` and `CR-102`. State
printed after: `CR-101 merged stacked`, `CR-102 merged stacked`, `CR-103 working stacked`
(`pr_base` still `chantier/batch-01/cr-102-cr-b`). A merge clears no flag: CR-103 keeps `stacked: true`.
To hand it back I set `pr_base=main` in the record (what the stack driver's restack leaves), wrote
`work/verify.md`, then ran the real `verdict CR-103 VERIFIED` and `handback CR-103 ready <pr> --no-gate
"docs only"` (both exit 0; `CR-103 ready to merge`; the flag is still set).

Exact outputs for the one CR left, ready:

- Shape line (`status --refresh`, both while working and ready):
  `shape stack: next take stack at the next ready CR or merge; stack driver: none; native stack: present (CR-103); alone asks: refused`
- `asks "ready-to-merge CR-103 https://github.com/acme/demo/pull/3"`: REFUSED, exit 2, nothing recorded:
  `error: refused: batch-01 is a stack and CR-103 is not alone (open: CR-103 (stacked)): its readiness goes up with the stack's (next: take stack at the next ready CR or merge; then the stack driver's hand-back and `asks "stack-ready-to-merge …"`); a CR not in the stack's chain asks alone; `--outside-stack "O-<k>: <why>"` records this ask on an open order on CR-103 that carries the user's word`
- `judge CR-103 --epoch 1` (exit 0, no ask worded):
  `no ask: CR-103 is in batch-01's stack and not alone (open: CR-103); its readiness goes up with the stack's: `forge-stack show`, then `asks "stack-ready-to-merge …"``
  `for the stack's ask: CR-103=https://github.com/acme/demo/pull/3`
- `next --epoch 1`: `due: CR-103 handed back stack-ready-to-merge, no ask yet (`asks "stack-ready-to-merge …"`)`, and,
  as the merges left it, `due: restack owed: CR-103 stood on CR-102's branch; … one `take stack --epoch 1` …`
- `asks "stack-ready-to-merge CR-103 <pr>"`: ACCEPTED, exit 0: `[foreman→chief-of-staff] ask A-1: stack-ready-to-merge CR-103 https://github.com/acme/demo/pull/3`
  (no check that a forge stack exists or has two PRs).
- `asks "ready-to-merge CR-103 <pr>" --outside-stack "O-3: the user's word"` after `order note CR-103 --note "the user's word"`:
  ACCEPTED, exit 0: `... ask A-1: ready-to-merge CR-103 <pr> outside the stack: O-3: the user's word`.
  With a wrong order id: `--outside-stack needs a reason "O-<k>: <why>" naming an open order on CR-103 that carries the user's word` (exit 1).
- `forge-stack show` (fake forge `FakeForge` from `test_stack_hold`, a stack of the one PR): exit 0,
  `stack #7 ready to merge: open, 1 PRs in order, stack complete, mergeable below 5afb775 (#3)`; with
  the forge holding no stack: exit 2, `check 1: no stack on the forge holds the batch's PRs #3`
  (so the first step `judge` names fails on a forge that holds no stack of one).
- `forge-stack rebuild` / `create`: the CLI does not stop at one PR (it unstacks, retargets, then POSTs
  `stacks` with the one PR; no code names a stack of one). With a fake forge that refuses a POST of
  fewer than two PRs (my stand-in text, NOT the real forge's 422, which I could not observe offline):
  `rebuild` exit 4: `unstacked #7` / `gh api -X POST repos/acme/demo/stacks -F pull_requests[]=3: <forge text>` /
  `stack #7 is dissolved and no stack replaces it yet: run `forge-stack create``; `create` exit 4:
  `gh api ... <forge text> (`forge-stack rebuild` replaces a stack)`. The two read as a loop to the
  Driver: `rebuild` says run `create`, `create` says `rebuild`.

Verdict: outcome two of the spec applies. The CLI REFUSES the plain `ready-to-merge` for the lone
stacked CR and routes to `asks "stack-ready-to-merge …"` (accepted) or `--outside-stack "O-<k>: <why>"`
(accepted only on an open order that carries the user's word). The true single wording of line 2:
"when one PR remains the CLI does not give the plain `ready-to-merge` ask: the CR keeps `stacked`, so
`asks "ready-to-merge"` is refused (`not alone (open: <cr> (stacked))`) and `judge` prints `no ask:`;
the hand-back goes through `asks "stack-ready-to-merge …"`, which the CLI accepts for the one CR, or the
plain ask with `--outside-stack "O-<k>: <why>"` on an open order that carries the user's word". Do not
say "the ordinary ready-to-merge ask". Gap to file as a separate CR (Q4, `msg steering`): a stack down
to one PR may ask `ready-to-merge` alone (clear or ignore the lone CR's `stacked` flag after merges, in
`stack_shape.shape_blockers` or at `order merged`); also the `restack owed ... take stack` due and the
`rebuild`/`create` ping-pong on a stack of one.

Where the line goes: `skills/chantier/references/topics/stack.md` here has four lines (intro, bullet
"While another CR…", bullet "The heartbeat's `shape stack: …`", bullet "The stack as it stands", then
`The other asks: help stack-outside`). CR-553/554 (not in this base) change only the third bullet, so
put the two new lines after the "The stack as it stands" bullet, before `The other asks:` (no rebase
conflict). `topics.json` is untouched.

## 2. Section 2.1: every quote of 15 minutes as T3 Code's wake (head, outside recorded results)

Searched `skills/`, `docs/`, `config/`, `evals/`, `README.md`, `scenario/`, `hooks/`, the web client, the
CLI source and `tests/` for `15m`, `15 min`, `fifteen`, `900`, `quarter hour`, and `steering wake` within
80 characters of `15` or `T3`; `evals/` and `scenario/` have no hit outside `results/`. Exactly the five
files of the spec, six lines, and no other:

1. `config/chantier.defaults.yml:103`  `      steering_wake: 15m` (under `hosts.t3code.timing`); the header
   comment (lines 12-19) explains Claude Code's 55m only: add the T3 sentence there.
2. `skills/chantier/references/hosts/t3code.json:503`  `"The shipped `steering_wake` default for `t3code` is `15m`."`
3. `skills/chantier/references/topics/host-heartbeat-t3code.md:5`  `(`15m` by default, read from `timing: T3 Code session:`)`
4. `docs/proofs/t3code.md:214`  `Untested. Shipped default is `15m`.` (section `## steering-wake-bound`, line 212)
5. `docs/hosts.md:11`  `the configured steering wake (15 minutes by default, `schedule_task`)`
6. `docs/agents-and-models.md:101`  `T3 Code `steering_wake` 15m, `cache_ttl` 5m,` (line 100-102 list)

Not quotes of the T3 wake (checked, leave): `docs/boards.md:27` and `hooks/register.test.tsx:504`
(`every 15 s`, the pane's poll), `docs/boards.md:110` (15 columns), the web client's
`en-board.js`/`fr-board.js` (`config.timing_steering_wake`: no figure), `docs/use-cases-foreman.md:206` (four
minutes, Copilot), `README.md:12` (no figure), `docs/tutorial-claude-code.md:33` (fifteen skills' count),
`scenario/run_scenario.py:12124,12139` (a 20m Claude Code case). Hosts' other wakes (55m, 4m) are quoted in
`docs/hosts.md:9-10`, `docs/agents-and-models.md:100-101`, `use-cases-foreman.md:206`: unchanged.
`$CHANTIER host steering-wake-bound` and `help host-heartbeat` read lines 2 and 3 directly; the brief's
`timing: T3 Code session: steering wake 15 min` line is computed from the config (line 1), so it follows.
No test under `tests/` pins T3's 15m (`test_playbook_timing.py` pins only Claude's 55/12/20/10).
Derived values: 15m = 900 s appears nowhere else; no `900` for T3; the board's late-heartbeat margin
(`BEAT_LATE_MARGIN` = 5 min, `board/state.py` `steering_wake_min`) reads the batch's recorded timing, so
it follows with no edit; a batch already open keeps its recorded 15m (docs/agents-and-models.md "a running
batch keeps the timing it opened with"; true by design, mention in the PR).

## 3. Tests (smallest)

- Structure test (spec 4.1): `skills/chantier/scripts/cli/tests/test_t3code_host.py` (already imports
  `load_rows`, `PLUGIN_ROOT`, `pytest`, `Path`; beside its T3 row tests) or `tests/test_host_rows.py`. Rows:
  `load_rows("t3code")` -> the row with `capability == "steering-wake-bound"`, `.means`. Card:
  `SKILL/"references"/"topics"/"host-heartbeat-t3code.md"`. Config through the playbook's loader, like
  `tests/test_playbook_timing.py::_timing([])`: `layers.read_defaults(PLUGIN_ROOT/"config"/"chantier.defaults.yml",
  {h: plugin_roles(h) for h in HOSTS})` then `timing.timing_from([], defaults)`; assert
  `["t3code"]["general"]["steering_wake"]["value"] == 1800` and the `session` column's, claude 3300 (55m) and
  copilot 240 (4m). Either `from test_playbook_timing import _timing` (tests import each other's helpers,
  e.g. `from test_stack_hold import FakeForge`) or five lines inline. `test_host_rows.py` forbids history
  words, dates and `CR-n` in a row's means (HISTORY regex) and lines over 160: the new `30m` line is fine.
- `help stack` case (spec 4.2): `tests/test_help_topics.py`, beside `test_help_prints_the_topic_whole_with_no_project`
  (uses `_run(capsys, "help", topic)`, topic `stack` resolves for every host). Assert tokens in the printed
  topic: `two PRs`, `422`, `forge-stack rebuild`, `stack-ready-to-merge`, `--outside-stack` (as the wording
  fixes them), and order after "The stack as it stands" if kept.
- Cost: both under the 30 s budget. `test_stack_shape.py`'s tokens (`load_topics`, `alone asks`) are
  unaffected.

## 4. Risks and questions

- CR-553/554 merge before this CR in the stack: re-read `stack.md` at the head after them; the Driver must
  not copy the line numbers/wording above.
- Line 2 must not say "ordinary ready-to-merge" (false at this head, see 1). The stack-down-to-one gap is a
  separate CR: the Driver names it with `msg steering`; the specification's question 6.1 (who files it, and
  does the owner want it first) stays with the Chief of Staff. `help stack-merge` still says `take stack`
  after the merges that leave one PR: not edited (Q3).
- The forge's 422 for a stack of one is the spec's statement, not observed by me; line 1 of `help stack`
  quotes it as the spec words it. The stand-in text above is mine, not the forge's.
- Spec question 6.2 (planning-surface records quoting 15 minutes, e.g. `foreman-idle-wakes`): out of the
  repository, not searched; nothing in the repository needs it.

## 5. Evidence plan

Kind of change: docs, a shipped config default, host row text and a topic card; no visible UI (no
screenshot owed; `just mod` not owed).

- Before/after: `git grep -n` of the six lines above (before: 15m at six lines; after: 30m, and a re-run of
  the same search showing no remaining 15-minute T3 quote outside `evals/results/`, `scenario/results/`);
  the output of `chantier playbook` (the `timing: T3 Code session: steering wake 30 min` line, plus the
  existing `above the cache TTL` warning, unchanged) and `chantier host steering-wake-bound` on T3 Code
  (prints the new row text) and `chantier help host-heartbeat` / `help stack` printed whole.
- The Driver's prepared-batch run of section 1 (the lines quoted above, re-run at the final head after CR-553
  and 554 merged: `asks`, `judge`, shape line, `forge-stack`), as text in the PR's evidence; the probe file
  `work/scratch/test_stack_of_one_probe.py` is the starting point.
- Tests: the two new tests, `just check` (Linux, macOS, Windows), `just eval-dry-run` not owed (no CLI `src/`
  or eval kit change), the long gate `scenario` (a card changes: `gate CR-560 scenario`, per the spec 4.3 and
  the Windows rule of AGENTS.md for the stack's top).
- Cannot be shown: the real forge's 422 on a stack of one (needs a forge call; not made); a real T3 Code
  Foreman waking at 30 minutes (the row stays `untested`, no trial claimed); the cost gain (left to
  `foreman-idle-wakes`).
