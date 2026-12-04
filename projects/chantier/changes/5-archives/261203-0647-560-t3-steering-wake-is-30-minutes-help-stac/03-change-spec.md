# T3 steering wake is 30 minutes; help stack explains a stack of one

Base: `main` with CR-553 (`stack-kept-up-to-date`), CR-554 (`wake-the-chief-of-staff-when-a-stack-is`)
and the waits CR (`t3-code-no-turn-ends-on-a-background-wai`) merged: this CR is the second half of
that last one and comes after all three (`02-answers.md` Q3; the waits CR's Q10). Names below are the
files, functions and messages of the code at `main` `55ae4bba`; line numbers are left out on purpose.
Where a decision cites `Qn`, it is this CR's `02-answers.md`.

## 1. Goal (the owner's terms)

T3 Code costs the Foreman too many wakes. In eval run 6 (T3 Code, 2026-12-02) the Foreman had 50 wakes
against 7 in run 4, 9 of them heartbeats on a 15-minute period, about 18 % of its cache-read tokens.
The owner's order is a "nickel" support of T3 Code (owner order, 2026-12-02: « Corriges et refait un run. Il faut
un support nickel de t3code »). Two changes:

1. On T3 Code the steering wake (the heartbeat) is every 30 minutes by default, not 15.
2. `help stack` stops leaving a stack of one PR unexplained: it says a stack is rebuilt only while two
   PRs remain, and which hand-back follows when one PR remains.

## 2. What changes, area by area

### 2.1 The T3 Code steering wake is 30 minutes (Q1, Q2)

Only T3 Code changes. Claude Code (55m), Copilot (4m) and every other value stay as they are. A
project's own `chantier.yaml` value (`hosts.t3code.timing.steering_wake`, or under the `session`
column) still ranks above the shipped default: the layering of `playbook/timing_check.py` and
`playbook/lines.py` is not touched, and no CLI code changes. Five files say `15m`/15 minutes for T3
Code today; each is edited to 30:

- `config/chantier.defaults.yml`, `hosts.t3code.timing.steering_wake`: `15m` becomes `30m`. The file's
  header comment explains Claude Code's 55m (under the session's 1-hour cache); add one sentence for
  T3 Code's 30m: the wake is the Foreman's heartbeat, and eval run 6 measured 9 of 50 Foreman wakes as
  15-minute heartbeats. The T3 `cache_ttl` (5m) and `ci_reruns` (1) stay.
- `skills/chantier/references/hosts/t3code.json`, the row `steering-wake-bound`: its second means line,
  "The shipped `steering_wake` default for `t3code` is `15m`.", becomes `30m`. The first line (no
  60-minute cap enforced by the CLI) and the row's mark (`untested`) stay. `$CHANTIER host
  steering-wake-bound` prints the row, so the text reaches the sessions with no other edit.
- `skills/chantier/references/topics/host-heartbeat-t3code.md` (the card `help host-heartbeat` serves
  on T3 Code): "`15m` by default" becomes "`30m` by default". Nothing else in the card changes.
- `docs/proofs/t3code.md`, section `## steering-wake-bound`: "Shipped default is `15m`." becomes
  `30m`. It stays "Untested".
- `docs/hosts.md` (the T3 Code row of the table: "15 minutes by default") and
  `docs/agents-and-models.md` (the list of shipped defaults: "T3 Code `steering_wake` 15m") say 30
  minutes / `30m`.

Docs that quote 15 minutes are updated: before the PR, the Driver searches the repository (the
plugin's `skills/`, `docs/`, `config/`, `evals/` runbooks, `README.md`, `scenario/`, the web client's
texts) for any other place that quotes 15 minutes as the T3 Code wake, and edits it. Recorded results
(`evals/results/`, `scenario/results/`, `docs/proofs/` trial records of what was seen) are history and
are not rewritten. The CLI's own warning that a wake is above the cache TTL (`timing_warnings`: T3
Code's 30m is above its 5m `cache_ttl`, as 15m already was: "each wake starts cold") is unchanged and
stays printed; it is what the owner already sees.

The measure of idle wakes (what a wake costs, whether 30 minutes is the right figure) stays with the
inbox item `foreman-idle-wakes` (Q2); this CR sets the default and measures nothing.

### 2.2 `help stack` explains a stack of one PR (Q3, Q4)

`skills/chantier/references/topics/stack.md` (the topic `stack`, in `topics.json`, read by the Foreman
and the Chief of Staff) gets two lines and nothing else (Q3), written against the final wording of CR-553
and CR-554, which edit the same card (CR-553 rewrites what the card says about the shape line's
reminder and the due rule): the Driver reads `stack.md` at its head after both merged and places the
two lines where they read best, usually after the bullet that says a CR may ask alone ("A CR truly
alone, a fix and a held CR may still ask alone"). They say:

1. A stack is rebuilt (`forge-stack rebuild`, and the stack driver's `create`) only while two PRs or
   more remain: the forge refuses a stack of one PR (HTTP 422). When the merges leave one PR, there is
   no stack to rebuild or to make.
2. The hand-back that follows when one PR remains: the ordinary `ready-to-merge` ask on the default
   branch, **as far as the CLI allows it** (Q4).

Line 2 is stated only as far as the CLI does it. The Driver rereads, at its head, `judge`
(`commands/judge.py`, `status/judge_words.py`), the `stacked` flag and `stack_shape.shape_blockers`
(`stack_shape.py`), `rails_release.check_shape`, and `forge-stack` (`commands/forge_stack.py`), and
runs them on a prepared stack batch (the tests' `stack_world.py` world) with one CR left, then writes
what they print, in their own words where they speak. Two outcomes, and the Driver does not choose
between them by wishing:

- the CLI accepts the ask for the one remaining CR (`asks "ready-to-merge <cr>"` records it, `judge`
  words it, the shape line says `alone asks: allowed…`): line 2 says that, the ordinary ask;
- the CLI refuses it: line 2 says what the CLI does (its `no ask:` / `refused:` text and the route it
  names), and the gap (the CLI refusing the ask a lone CR needs) is filed as a separate CR in the
  inbox (the Driver names it to the steering session with `msg steering`, which files it); it is not
  fixed here (Q4).

What the writer of this specification found at `55ae4bba`, to be reread at the head, not copied:

- `stacked` is set by `stack <crs>` (`commands/delivery.py`) and cleared only by a mode change
  (`order mode`), a hold, a park or a CR coming back (`commands/came_back.py`); a merge clears nothing.
  So the CR left after the others merged keeps `stacked: true`.
- `shape_blockers(d, cr)` lists "every CR of the chain with `stacked` set (`cr` included)": a lone
  stacked CR is its own blocker (`tests/test_stack_shape.py`: `[cr(1, stacked=True)]`, asking `CR-1`,
  gives `["CR-1"]`). So `asks "ready-to-merge <cr>"` is refused (`check_shape`: "… is not alone (open:
  CR-1 (stacked)) …"), `judge` prints `no ask:` with the `stack-ready-to-merge` route, and the shape
  line reads `alone asks: refused`. Only `--outside-stack "O-<k>: <why>"` on an open order that
  carries the user's word lets the plain ask through.
- No code in `forge_stack*.py` names a stack of one or the 422: the forge's own refusal reaches the
  Driver as `forge-stack`'s exact text (`stack … is dissolved and no stack replaces it yet` after a
  `rebuild` that unstacked first).

If the head reads like that, outcome two applies: line 2 says that a CR left alone in a stack asks
through the route the refusal names, and the separate CR is "a stack down to one PR may ask `ready-to-merge`
alone" (the lone CR's `stacked` flag, or the guard, is what to change). The Driver states what it
measured at the head, not this paragraph.

Not edited (Q3): every other `help` card, among them `stack-make.md` ("Once two CRs are handed back
ready…"), `stack-merge.md`, `stack-restack.md`, `stack-checks.md`, `stack-asks.md`, and
`foreman.md`/`stack-driver.md`; `topics.json` (the topic and its trigger are unchanged).

## 3. Decisions of `02-answers.md`

- Q1 Scope: points 1 and 2 of the intent; the waits are the other CR's (`t3-code-no-turn-ends-on-a-background-wai`). This CR touches no wait.
- Q2 The T3 Code steering wake is 30 minutes; other hosts unchanged; a project's `chantier.yaml` value ranks above. The measure of idle wakes stays with `1-inbox/foreman-idle-wakes` (2.1).
- Q3 `help stack` gets the two lines and nothing else; it edits `topics/stack.md` against the final wording of CR-553 and CR-554, so it comes after them in the stack (Base; 2.2).
- Q4 The stack-of-one hand-back is stated only as far as the CLI does it: the Driver rereads `judge`, the `stacked` flag (`stack_shape.py`) and `forge-stack` first; if the CLI refuses the ask for a CR alone while a stack is open, the line says what the CLI does and the gap is filed as a separate CR, not fixed here (2.2).
- Q5 Tests: a structure test on the t3code row, the heartbeat card and the config default agreeing at 30 minutes; a `help stack` case (4).
- Standing (owner order, 2026-12-02): no questions; every open point decided with the cautious default, taken for the owner. Nothing in this specification overrides it; its open points are the questions in section 6.
- Second half of `t3-code-no-turn-ends-on-a-background-wai` (its Q3 and Q4 moved here by its Q10, and its Q14: the same reread of `judge`, `stacked` and `forge-stack`, the same separate CR).

## 4. Tests and evidence

Few, parametrized, fast (`AGENTS.md`: `just test` at most 30 s above its baseline). Every check reads
the shipped file at the head under test, not a copy.

1. A structure test (in `tests/test_t3code_host.py`, or `tests/test_host_rows.py` beside the row tests):
   the T3 Code row `steering-wake-bound` (`load_rows("t3code")`, its means), the card
   `topics/host-heartbeat-t3code.md` and the shipped `config/chantier.defaults.yml` agree at 30
   minutes: the row and the card name `30m`, and the config value, read through the loader that the
   playbook uses (not a regex on the file), resolves to 1800 seconds for `hosts.t3code.timing`, with no
   project file. The same test asserts the other hosts' shipped wakes are still 55m (Claude Code) and 4m
   (Copilot) so a mistaken edit shows. `tests/test_playbook_timing.py` (`SHIPPED_WAKE`, other hosts) is
   unchanged; no existing test pins T3 Code's 15m (searched: none under `tests/`), so none is rewritten.
2. A `help stack` case (in `tests/test_help_topics.py`): the printed topic (`chantier help stack`, the
   shipped `stack.md` through `topics.json`) holds the two facts: the rebuild is only while two PRs
   remain with the forge's HTTP 422, and the hand-back for one remaining PR names `ready-to-merge`; the
   test checks these tokens and the ordering relative to the stack's other lines only as far as the
   Driver's wording fixes them. It does not pin the hand-back's route past what the CLI prints (the
   Driver's reread), and it reads the topic through `help`, not `stack.md` by path alone.
3. Evidence in the PR: the repository search of 2.1 (no remaining quote of 15 minutes as T3 Code's
   wake outside recorded results), the Driver's prepared-batch run of `judge` / `asks` / `shape_line`
   for a stack down to one CR (the lines they printed, which line 2 of `help stack` quotes or
   paraphrases), and `just check` (Linux, macOS, Windows). The long gate `scenario` is owed by the
   `AGENTS.md` rule for a change to the cards (the CLI's `help` output changes; run per its rule).
   The card gate `just mod` is not owed (no change to `hooks/` or `types/`). No pane drawing changes:
   no screenshot is owed.

## 5. Out of scope

- The waits and the bounded in-turn poll (the other CR, `t3-code-no-turn-ends-on-a-background-wai`).
- Any other host's wake (Claude Code 55m, Copilot 4m), `cache_ttl`, `ci_reruns`, and the 60-minute
  bound on Claude Code (`timing_check.MAX_STEERING_WAKE_CLAUDE`).
- Measuring idle wakes, or choosing a wake from cost: `foreman-idle-wakes`.
- Any change to the CLI's code: the timing layering, the `stack` / `asks` / `judge` rails, the
  `stacked` flag, `forge-stack`. If the CLI refuses the ask for a lone CR, that is a separate CR
  (Q4), not a code change here.
- Any other topic card than `stack.md`; any change to the Foreman's or the Chief of Staff's cards.
- The row's mark: `steering-wake-bound` stays `untested` on T3 Code; no trial is claimed.
- `AGENTS.md` and its rules.

## 6. Questions for the Chief of Staff

1. The gap of 2.2, if the head confirms what `55ae4bba` shows (the CLI refuses `asks "ready-to-merge"`
   for the one CR left in a stack, because it keeps `stacked: true`): who files the separate CR and
   when, so that it can come before or beside this one? The sibling's Q7 says the hand-back "is the
   ordinary ready-to-merge ask"; if the CLI cannot give it, line 2 of `help stack` will describe the
   refusal route instead, which is weaker than the owner's expectation. Is that line acceptable
   meanwhile, or does the owner want the gap's CR to go first in the batch?
2. Should the repository search of 2.1 also cover the owner's own sibling records (the planning
   surface's `projects/chantier/` files that quote the 15-minute figure, `foreman-idle-wakes`
   among them)? This specification assumes not: the CR edits the repository only, never the planning
   folder.
