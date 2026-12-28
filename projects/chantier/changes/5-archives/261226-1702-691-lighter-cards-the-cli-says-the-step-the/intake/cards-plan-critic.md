# Critic of `cards-plan.md` (2026-12-12, read-only, main `d5da937f`)

Paths: `cli/` = `skills/chantier/scripts/cli/src/chantier/`, `ref/` = `skills/chantier/references/`.
Nothing was run: every figure is read from the files or taken from `cards-review.md` (named when so).

## Verdicts

| Question | Verdict |
| --- | --- |
| 1. Does it reduce the context read? | **Partly.** A small real cut for the CR Driver, close to nothing for the other roles, and part B adds text back. |
| 2. Does it lighten the mental load? | **Partly.** Lighter for the ten steps `next` walks; heavier for the commands `next` does not print. |
| 3. Is the CLI consistent enough to be used directly? | **No, not today.** Part C names the right subject but misses the differences that cost most. |

## 1. Context: the bytes

Removed (the review's own figures, section 6): change 1 about 1,450 b in five cards + 243 b in
`cr-path`; change 2 about 500 b; change 3 about 700 b; change 4 about 320 b; change 5 about 650 b.
Folder total: about 3,860 b of 688,485 (0.6 %).

Per session, which is what an agent pays:

| Role | Start reading today | Cut | Share |
| --- | --- | --- | --- |
| CR Driver | brief cap 8,200 (`tests/test_brief_bytes.py`, `BRIEF_BYTES`) + `cr-path` 10,297 | about 350 (L14, less the "never say `context:` otherwise" sentence that must stay) + 243 + 700 + 120 = about 1,400 | 7.6 % of 18.5 KB; 3 % of the 44 KB AGENTS.md gives as a Driver's measured start |
| Chief of Staff | cap 11,400 | about 300 | 2.6 % |
| Foreman | cap 7,600 | about 350 | 4.6 % |
| Issue Griller | cap 5,700 | about 500 | 8.8 % |
| Study Driver | cap 5,000 | about 400 | 8 % |
| Stack, release, QA Drivers | 8,000 / 7,750 / 3,500 | 170 to 380 each | 3 to 5 % |
| The ten worker and critic cards | | 0 | 0 % |

Added by the plan:

- **CLI lines.** The `context:` line is printed by `round` at every round (`cli/commands/driver.py:252`),
  by every `note` (`cli/commands/driver_notes.py:44`), by `phase --note` and `phase release`
  (`:113`), by `lease` for a QA order (`cli/commands/leases.py:105`) and by `stack` / `next stack`
  (`cli/commands/delivery.py:303`, `cli/commands/next_advice.py:83`). The step can be appended
  inside the existing condition `tokens > most` (`cli/commands/context_size.py:94-95`), so it is
  read once in a Driver's life, not at each call. **This holds only if the plan says so**: the plan
  says "each added line is bounded and counted", not "printed only when the condition is met". A
  step printed on every `context:` line would cost about 150 b x (rounds + notes), more than the
  350 b it saves.
- **Part B's additions** (review section 5): `msg steering` in three cards, `next` in two, the
  Griller's rules line, `log` and `inbox` in `roles.yaml` (which lengthens `help --for`,
  `cli/commands/help.py:155`). About 100 to 200 b each, so about 700 b back in the Driver cards.
  The plan counts none of it against the gain.
- **The guideline file and the tests**: no agent of a batch reads them; zero. The tests count
  against `just test`'s time budget (AGENTS.md, "Tests"), which the plan does not mention.

Net per change:

| Change | Reduction or move? |
| --- | --- |
| 1. Context maximum | **Net reduction**, if the step is printed only under the existing condition. |
| 2. `issues budget` | **Move**: the ask's wording goes to `help issues`; read only at 80 %, so a start reduction of about 500 b. |
| 3. Hand-back forms learnt from the refusal | **Move with a cost**: the Driver meets the form through a refused call (`cli/commands/handback_text.py:53-62`), then retries. One refusal + one extra call per hand-back with gaps or a draft; that is more than the 700 b saved, and it contradicts the plan's own measure "no more refusals". |
| 4. End command from `next` | **Net reduction**, small (about 320 b); "stop your background tasks" must enter the step's words (`cli/core/driver_steps.py:68`, `:85-88`), printed once. |
| 5. Refused-push forms in the topics | **Net reduction** at start (about 650 b); no CLI line needed. The plan's part A lists it among the lines the CLI must print: that is wrong, the review says the topics already hold them. |

So: about 1.4 KB less for a CR Driver, less than 0.5 KB for the others, before part B's 0.7 KB of
additions. The block the review measured as largest, the "Rare cases" lists (4,180 b), is out of
scope. The plan is honest work but it will not show in the cost eval; the ceilings test is the
only place the gain will be visible.

## 2. Mental load

Lighter:
- The ten steps of `DRIVER_STEPS` come with the command and the lease filled in
  (`cli/core/driver_steps.py:28-68`); eight commands end with a `next:` line
  (`cli/commands/next_lines.py:1-3`). For these the agent types nothing from memory.

Heavier, or not helped:
- **No form is printed for the commands outside the walk**: `note`, `phase`, `msg steering`,
  `lease hold`, `wait add`, `release go`. `help --for <role>` prints only the names
  (`commands: take, round, note, ...`, `cli/commands/help.py:155`). Once the card drops the form,
  the agent guesses or runs `--help`. For `msg` the guess fails: it is the only command that takes
  the unit as `--cr` (`cli/declare/msg.py:32`).
- **A refusal prints no `next:` line** (`cli/commands/next_lines.py:3`: "A refusal raises before
  it"). The plan's level 2 says the CLI gives "the next step, refusals"; at a refusal the agent has
  only the refusal's own text, whose shape varies (section 3).
- **Rules split in two places**: change 1 leaves "never say `context:` otherwise" in the card and
  puts the step on the line; change 2 leaves the ask's wording in a topic and the trigger on the
  `next:` line; change 3 leaves `--no-gate` (L67) in `cr-path` and the forms in the refusal. Three
  places to hold one rule where there was one.
- **The lease rule is not one rule**: `--lease` renews on most commands, is "checked, never
  renewed" on `next` (`cli/declare/next.py:14-16`), is ignored on `rules`
  (`cli/commands/registry.py:39`), and under a stack lease "ship, gate and note run with no
  --lease" (`cli/commands/driver.py:88-90`). The plan's goal 3 ("a rule learnt on one holds on the
  next") is not true of the flag every Driver command carries.

## 3. The CLI's consistency: the audit

60 commands are declared (`add_command(` count in `cli/declare/*.py`). Differences that make an
agent guess:

| # | Idea | Difference | Where |
| --- | --- | --- | --- |
| 1 | Which unit | positional `<cr>` everywhere; `msg` wants `--cr` (required); `lease` a positional `unit`; `push` a positional `cr` plus `--unit stack\|O-k` | `declare/msg.py:32`, `declare/driver.py:162`, `declare/delivery.py:81` |
| 2 | Verb and unit order | `release <action> <cr>`, `agents set <cr>`, `order <kind> <cr>` against `wait <cr> <action>`, `lease <unit> <action>` | `declare/release.py:17-18`, `declare/batch_status.py:77-78`, `declare/orders.py:18-31`, `declare/driver.py:68-69`, `:162` |
| 3 | Free text | `note <cr> <text>` positional; `handback <cr> <result> <note>` positional; `msg ... <text>` positional; but `round --note`, `take --note`, `phase --note`, `park --note`, `wait --note`, `release --note` | `declare/driver.py:120`, `:87`, `:51`, `:31`, `:137`, `:73`; `declare/msg.py:31`; `declare/park.py:25`; `declare/release.py:19` |
| 4 | `--note` meaning | on `order` it is a folder, a number, a mode, a priority or the user's words, by kind | `declare/orders.py:33-42` |
| 5 | `--lease` "required" | never enforced by the parser: `required` only changes the help text; the handler refuses later, exit 2 | `commands/registry.py:52-68`, `core/leases.py:300-306` |
| 6 | `--lease` effect | renews; or checked only (`next`); or ignored (`rules`); or not wanted under a stack lease | `declare/next.py:14-16`, `commands/registry.py:35-39`, `commands/driver.py:88-90` |
| 7 | `--epoch` accepted | `take`, `note`, `gate`, `log`, `wait` accept it; `round`, `phase`, `handback`, `ship`, `push`, `verdict`, `stack`, `lease`, `release`, `msg` do not (argparse refuses it) | `declare/driver.py:28`, `:48`, `:65`, `:83`, `:117`, `:129`, `:142`, `:156`; `declare/delivery.py:25`, `:39`, `:61`, `:77`; `declare/gate.py:19`; `declare/release.py:15`; `declare/msg.py:28` |
| 8 | Exit code of a usage error | argparse exits 2 on an unknown or missing argument (`cli.py:278`, a plain `ArgumentParser`), the same number as `EXIT_PRECONDITION`; the CLI's own usage errors exit 1 (`core/errors.py:5`) | `cli.py:278`, `core/errors.py:5` |
| 9 | Same fault, two codes | a missing argument is exit 1 on `note` and `ship`, exit 2 on `phase review`, `next --lease` with no CR, and a missing `--epoch` | `commands/driver_notes.py:28`, `:95`; `commands/delivery.py:257`; `commands/next_advice.py:31`; `core/batch.py:251-256` |
| 10 | Shape of a refusal | 603 `ChantierError(` raises; 35 texts start `refused:`; others start with the command (`push <cr>: ...`), the CR (`<cr> is <status>: ...`) or are a bare usage form (`ship <cr> <pr link>`); argparse's own are `usage: ...` + `error:`. All get the same `error: ` prefix | `cli.py:300`, `commands/handback_text.py:53`, `commands/push.py:99`, `rails.py:318`, `commands/delivery.py:257` |
| 11 | `next:` line | printed by `round`, `push`, `ship`, `verdict`, `gate`, `handback`, three `order` kinds; not by `take`, `note`, `phase`, `lease`, `wait`, `release`, `msg`; never after a refusal; `gate --stop`/`--first` print none | `commands/next_lines.py:27-76`, `:46-47` |
| 12 | Output cut | cut at 10 lines unless the command is in `FULL_OUTPUT`; `note`, `phase`, `ship`, `push`, `verdict`, `gate`, `lease`, `stack`, `msg`, `brief`, `release` are cut | `cli.py:60-97`, `:244-252` |
| 13 | "On the user's word" | `--yes` (`close` only), `--reclaim`, `--stopped`, `--unpriced`, `--over`, and `order ... --note "<the user's words>"` | `declare/closing.py:32`; `declare/driver.py:37`; `declare/seat.py:33`; `declare/orders.py:37` |
| 14 | `--read` | `asks --read A-k\|all`, `inbox --read SEQ\|all`, `msg --read [SEQ\|all]` (runs `inbox`) | `declare/batch_status.py:23`, `declare/msg.py:35`, `:45` |
| 15 | Typed wait | `handback --wait TYPE[=REF]` and `park --wait TYPE[=REF]` against `wait <cr> add <type> --ref --link --note` | `declare/driver.py:103`, `declare/park.py:19`, `declare/driver.py:69-73` |

What part C covers: the flags it lists (`--lease`, `--epoch`, `--batch`, `--note`, `--unit`), the
refusal's shape, the `next:` line, an inventory test.
What it misses: rows 1 (`--cr` is not in its list), 2, 5, 8, 9, 12, 13, 14, 15. It also does not
say that most fixes rename an argument, so each needs an "also accepted" form
(`cli/near_misses.py`, `registry.py:84-91`) or every card, topic and running batch breaks; nor
that `tests/test_usage_forms.py`, `test_near_misses.py` and `test_command_names.py` already hold
part of this inventory and must be the base, not a second one. Rows 8 and 9 are the cheapest and
the ones an agent's retry logic depends on.

## 4. What the plan misses or gets wrong

1. **The order is wrong.** B removes the forms from the cards while the commands still differ
   (rows 1 to 3). C must come before B, or at least rows 1, 3, 8 and 9 of it. The plan's own
   reason for "A before B" applies to C.
2. **A dead case is planned as CLI work.** Part A wants the line for "a host that does not
   compact and tokens past the autocompact". `NO_COMPACT` is empty
   (`cli/commands/context_size.py:28-31`: "none today"), so `does not compact` is never printed.
   The clause in `ref/cr-driver.md:14` can simply go: a pure cut, no CLI line.
3. **Host difference.** On Copilot and T3 Code the line is `context: not measured`
   (`cli/commands/context_size.py:106-107`), so the step is never printed there. The card's
   "`context: not measured`: go on" must stay, and the plan must say that change 1 changes nothing
   on those two hosts but the bytes cut.
4. **The measure of raw commands is wrong.** `gh pr create`, `gh pr edit` and `gh pr ready` are
   the Driver's own procedure (`ref/topics/cr-path.md:49`, `:55`, `:57`) and AGENTS.md says the
   agents do the forge work. Counting "raw `gh pr`" counts correct behaviour. Count only
   `git push` on a `chantier/*` branch outside `chantier push`, and `--force`.
5. **Change 3 against the plan's own measure** (section 1): a form taught by a refusal raises the
   refusal count the eval must not raise. Either keep the two forms in `cr-path`, or print them
   before the call (in `next`'s `handback` step) and not in a refusal.
6. **Cards the plan forgets.** `ref/pruning-driver.md` (added at `d5da937f`, after the review;
   brief cap 11,000, the largest Driver brief): not reviewed, not in part B. The five `SKILL.md`
   files and the agent wrappers of both hosts carry command forms too and are read at start; the
   review read them by grep only.
7. **Ceilings.** The review found `references/` 15 b under its ceiling. Part A adds no card text,
   but part B's additions land before its cuts unless the PR does both; say so.
8. **AGENTS.md's rule on new CLI surface.** Words added to an existing line are not a new tool,
   but the review left it as "the owner's call"; the plan treats it as settled. It needs the
   user's yes, once.

## 5. The fear: a Driver that runs raw `git push`

Is the plan's guard enough? **No.** The card keeping the name and the interdiction is what exists
today (`ref/cr-driver.md:19`, `ref/stack-driver.md:19`, `ref/release-driver.md:21`); the eval
counts after the fact, on five frozen CRs, once per batch.

What else holds it, without a new tool:
- **Not `rails.py`.** A rail runs inside a chantier command; a raw `git push` never calls chantier.
  A rail cannot see it.
- **The step printed at the moment of the push.** `next`'s `push` step and the `next:` line after
  `gate` already print `chantier push <cr> --lease <n>` filled in. That is the real guard: the
  right command is on screen when the push is due. Keep it, and add to that one line the words
  "never `git push`" (about 20 b, printed once per push).
- **`study-driver.md` and `qa-driver.md` have no such line** (grep of `git push|chantier push` in
  both: no hit). A study with a PR publishes a branch. Part B should add the interdiction there.
- **The plugin's hook module** (`hooks/hooks.json`, `hooks/register.tsx`) is the only place that
  could see a raw command before it runs. I did not read `register.tsx`, and a check there is new
  surface: it needs a measured cost first. AGENTS.md gives one (13 classifier refusals of force
  pushes in 12 days); whether that is enough is the user's call. I do not propose it.
- **The host's classifier** already refuses many raw force pushes (same measure). It is a guard
  the plan can name, not one it controls.

## 6. Changes wanted in the plan

1. Reorder: A, then C limited to rows 1, 3, 5, 8, 9 (with "also accepted" forms), then B, then the
   rest of C.
2. Change 1: print the step only inside the `tokens > most` condition; drop the "does not compact"
   case; state the Copilot and T3 Code case.
3. Change 3: do not teach by refusal; keep the forms, or move them to the `handback` step of `next`.
4. Change 5: remove it from part A's CLI list.
5. Count part B's additions in the byte balance, and state the expected net per role (the table of
   section 1), so nobody expects the eval's cost to move.
6. Fix the behaviour measure: `git push` and `--force` only, never `gh pr`.
7. Part C: add rows 1, 2, 5, 8, 9, 12 to 15; build on the three existing tests; say that a refusal
   names its next step, since no `next:` line follows one.
8. For every command outside `next`'s walk that a card names without its form, say where the form
   is printed (`take`'s lease line already does it for the lease commands,
   `cli/core/leases.py:206`); if nowhere, the form stays in the card.
9. Add `pruning-driver.md`, the `SKILL.md` files and the wrappers to part B's list, and the push
   interdiction to the study and QA cards.
10. Ask the user once whether words added to an existing CLI line need a measured cost.

## 7. What I did not read

- The 208 topic pages but `cr-path` lines 49 to 61; `pruning-driver.md`; the `SKILL.md` files; the
  agent wrappers; `references/hosts/*.json` beyond a grep; `hooks/register.tsx`.
- In the CLI: `status/advice.py`, `status/due.py`, `commands/brief*.py`, `commands/push.py` beyond
  one line, `rails_idle.py`, `rails_release.py`, `rails_round.py`, the board and the hub. The
  refusal-shape count (603 raises, 35 `refused:`) is a grep count, not a reading of each text.
- The 22 `declare/*.py` files not quoted in section 3 were read by grep of their arguments only
  (`intake`, `summary`, `issues`, `models`, `serve`, `watch`, `forge_stack` among them): the
  backlog and board commands are not audited.
- No command was run, so no output size is measured: the `context:` step's 150 b and part B's
  700 b are estimates from the card text. No transcript or batch record: how often an agent meets
  a refusal or opens a topic is not measured here.
- The byte sizes of the cards are the review's (LF); my own `wc -c` gives 30 to 60 b more per
  file (CRLF on this checkout).
