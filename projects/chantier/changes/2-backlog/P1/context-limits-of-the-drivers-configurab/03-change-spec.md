# Drivers autocompact at 300k; a 400k maximum ends one; both configurable

The Drivers stop handing back their context at a fixed figure. Two settings replace the figures:
`context.autocompact` (300,000 tokens by default), the window at which the host compacts a Driver,
and `context.maximum` (400,000 by default), the safety net for a missing or badly configured
autocompact: a Driver past it ends itself by a `blocked context` hand-back. Both live in
`chantier.yaml` and on the board's Limits tab, and `playbook --context` lists them with value and
source. The cards name no figure. The 115,000 closing hand-off and the 130,000 hand-back go away.
The `context:` line is printed less often: `phase` stops printing it.

Issue: none

## Goal

A Driver works through its CR in one session, compacted by its host, and the user sets the two
context limits where every other limit is set. Today the cards fix two figures (115,000 for the
closing hand-off, 130,000 for the hand-back) that no setting changes, below the window the plugin's
agents compact at, so the Drivers hand back work that the host would have compacted and carried on.

## Place in the chain

- Intent: `01-intent.md`. It still says 400,000 and 500,000; Answer 12 in `02-answers.md` sets
  300,000 and 400,000. This specification follows Answer 12.
- Answers 1 to 9 are history; Answers 3, 4 and 5 stand (the Limits tab, warn without blocking, a
  list of the context limits only). Answers 10, 11 and 12 are the current ones; the rulings in
  Answer 12 are final.
- `work/spec-before-rework.md` is the old draft (batch-31, a 200,000 threshold). Three things are
  kept from it: the list of card sentences that carry figures (re-checked below against
  origin/main fd348eb2), the `playbook --context` list, and the warn-without-blocking idea.
  Nothing else is copied.

## Measured cost

The reason for this CR is measured behaviour, not a guess.

| Batch | What was measured | Cost |
|---|---|---|
| batch-31 | Five `blocked context` hand-backs at 68k to 97k tokens under a 100,000 limit | Five relaunches, each re-reading its brief and CR |
| batch-32 | CR-515 handed back at about 133k; CR-522's closing hand-off came at about 116k. Workers compacted at 166k to 175k and went on | Two hand-backs the host's compaction would have absorbed |
| batch-16, batch-17 | Agents with `autoCompactWindow: 200000` compacted near 162k to 167k; sessions set to 300000 compacted near 165k to 170k | The window setting does not move the compaction point linearly (known gap below) |
| batch-33 so far | 13 hand-backs, none for context, under the owner's note "no Driver hands back for its context size; autocompact". Events: `note` 96, `phase` 61, `round` 17, so about 174 `context:` lines | Dropping the line from `phase` removes 61 of them, about 35% |

batch-33 is the evidence that the Drivers run without the context hand-back; this CR turns the
owner's note into the default.

## Decisions carried (from the answers)

1. Two settings, autocompact and maximum, kept separate (Answer 10). The text says the maximum is
   for a missing or badly configured autocompact.
2. Defaults: autocompact 300,000, maximum 400,000 (Answer 12).
3. Both are configurable in `chantier.yaml` and on the board's Limits tab (Answer 3).
4. A setting that looks wrong is warned about, never blocked (Answer 4), in the list and when a
   batch opens.
5. A command lists the context limits only, with value and source (Answer 5).
6. The 115,000 closing hand-off is removed; the Driver carries out the closing in the same session
   (Answer 12).
7. At the autocompact value, on a host that cannot autocompact, the Driver hands back
   `blocked context` at a safe point, as today (Answer 12).
8. Past the maximum, the Driver ends itself by the same hand-back at its next `context:` line
   (Answer 12).
9. The release and QA Drivers use the same settings (Answer 12).
10. A changed setting applies from the next `take` of a Driver (Answer 12).
11. The context is measured less often: at the start of a round, at a worker's reply and before
    the closing (Answers 11 and 12).
12. Known gap: whether the model and the host accept a 300k or 400k window is not measured
    (Answer 12).

## Decisions taken on the means (each Settled here)

- **S1. Keys.** Settled: a top-level block in `config/chantier.defaults.yml`:

  ```yaml
  context:
    # The window at which the host compacts a Driver (Claude Code: autoCompactWindow).
    autocompact: 300000
    # Safety net for a missing or badly configured autocompact: a Driver past it hands back.
    maximum: 400000
  ```

  Each key is a whole number of 1 or more, and `default` resets it to the shipped value like every
  other key. The layers are the usual ones: shipped defaults, surface root, surface project,
  repository `chantier.yaml`.
- **S2. Autocompact per host.** Settled:
  - Claude Code: the four Driver agent files (`cr-driver`, `stack-driver`, `release-driver`,
    `qa-driver`) carry `autoCompactWindow: 300000`. A test beside the model test in
    `test_playbook_layers.py` keeps them equal to the shipped `context.autocompact`. The ten other
    plugin agents keep 200000; `board-griller.md` keeps none.
  - chantier writes no agent file. On Claude Code, a user value other than the shipped one does not
    reach the plugin's Drivers; warning W2 says so, and the value applies through the user's own
    agent (`agent:` key) only.
  - Copilot and T3 Code: chantier sets no window; the host's own compaction applies and is not
    proved. Their `context:` line stays `not measured`.
  - Answer 12's rule for a host that measures the context but cannot autocompact: no host is both
    today. The `context:` line says `does not compact` for such a host and the CR Driver's card
    carries one clause for it, so a future host needs no new card text.
- **S3. When a change applies.** Settled: `take` records `context_limits: {autocompact, maximum,
  layer}` on the CR entry; `take stack` records it on the batch record (both models carry
  `extra="allow"`, no schema change). `context_line` prints the recorded values. An entry without
  them (taken before this version) reads the current values and the line says `(current settings)`.
  A `take` after a hand-back records the values anew, so a changed setting applies from that take.
- **S4. The line.** Settled:

  ```text
  context: <n> tokens (agent <id>); autocompact <a> (<host> compacts), maximum <m>[ [<layer>]][; maximum reached]
  ```

  `[<layer>]` appears only when the value does not come from the shipped defaults. A `not measured`
  line carries the two limits too. `context_line(repo, d, agent)` keeps its signature, so
  `commands/delivery.py` is not edited.
- **S5. Where it is measured.** Settled: the commands that print the `context:` line after this CR
  are exactly:
  - `round` (start of a round; `commands/driver.py`);
  - `note` (a worker's reply, and the `closing: VERIFIED at` note before the closing;
    `commands/driver_notes.py`);
  - `stack` read-only (the Stack Driver; `commands/delivery.py`, unchanged).

  `phase` stops printing it and prints `ok` only. No other command measures the context.
- **S6. The QA Driver.** Settled: its agent window rises to 300000 (it shares the settings). No
  maximum applies to it: a QA order records no agent, so its context cannot be read. Known gap,
  stated in its card's absence of a rule (no text added).
- **S7. The cards name no figure.** Settled; the edits are in section 3 below. Every card stays
  within its `BRIEF_BYTES` figure; removing the second bullet of the CR Driver saves bytes.
- **S8. The list.** Settled: `playbook --context` (a flag on an existing command, not a new tool).
  Plain `playbook` and `playbook --batch` print one `context:` summary line after `limits:`.
- **S9. Warnings.** Settled, never blocking, exit code unchanged:
  - W1: `context.autocompact` is greater than or equal to `context.maximum` (the maximum would end
    the Driver before the host compacts it).
  - W2: on Claude Code, `context.autocompact` differs from the window in the plugin's Driver agent
    files (the value does not reach them; set it through your own agent).
  - W3: on Claude Code, `context.autocompact` is outside 100,000 to 1,000,000 (the host's
    documented range, capped at the model's window).

  They are shown by `playbook --context`, plain `playbook`, `open` (after its `next:` line), the
  board's Limits tab and the reply to a save.
- **S10. No window trial in this CR.** Settled: Answer 12 makes the window a known gap. The PR body
  records it as unproved and says how to try it (a Driver past 200k on Claude Code, its compaction
  point read from its session file).
- **S11. Inbox items.** Settled: `drivers-compact-not-hand-back` is covered in substance; the Chief
  of Staff may fold it into this CR. `driver-context-second-cut` names 115,000 in its done line;
  the Chief of Staff restates it. This CR edits neither.
- **S12. Base and order.** Settled; see "Base and order in batch-33".

## What changes

### 1. Settings

- `config/chantier.defaults.yml`: the `context` block of S1.
- `playbook/limits_check.py`: `LIMIT_KEYS` gains `context.autocompact` and `context.maximum`; a
  `context_key` check accepts whole numbers of 1 or more and refuses anything else with the same
  message shape as `batch.slots`.
- `playbook/limits.py` and `missing_limits`: read the two keys with their layer.
- `playbook/config.py` `_KEYED` (lines 323 to 329): the two keys; the "unknown key" message lists
  them.

### 2. Measuring and recording

- `commands/driver.py` `take` (line 170) and `_take_stack`: record `context_limits` (S3).
- `commands/driver.py` `context_line`: print the S4 line from the recorded values, compare the
  measured tokens with the maximum, add `; maximum reached` past it, and the host compaction note.
- `commands/driver_notes.py` `phase` (line 70): print `ok` only. `note` (line 42) unchanged in its
  call.
- `costs/sessions.py` `agent_context`: unchanged.

### 3. Cards and topics (no figure left)

| Place at origin/main | Change |
|---|---|
| `cr-driver.md` lines 14 and 15 (115,000 and 130,000 bullets) | One bullet: the host compacts you; after a compaction, read this brief again whole; when the `context:` line ends `; maximum reached`, `note` then hand back `blocked context`; when it says `does not compact` and the tokens pass the autocompact, the same at a safe point |
| `cr-driver.md` line 33 (Rare cases: `closing`, "a context near 115,000 tokens") | Trigger reworded: "the closing" without a figure |
| `release-driver.md` line 13 ("At 130,000 tokens ... `phase` and `note` print it") | "When the `context:` line of `note` ends `; maximum reached`, hand back `blocked context`" |
| `stack-driver.md` line 13 ("At 130,000 tokens ... `context:` line of `$CHANTIER stack`") | Same wording, on the `context:` line of `$CHANTIER stack` |
| `topics/closing.md` lines 3 and 11 | Carry out the closing yourself; past the maximum, or when the host asks: `blocked context: closing: <last step>; next: ...`. The `not measured` hand-off is removed |
| `topics/lost-context.md` lines 3 and 5 | No figure; "after a compaction or a `blocked context` relaunch" |
| `topics.json` line 334 (`closing` trigger) | No figure |
| `topics/host-compact.md` ("the plugin's agents carry 200000") | "the plugin's Drivers carry the shipped `context.autocompact`; the other agents 200000" |
| `topics/handback-other.md` line 4 | No change |
| `qa-driver.md` | No change (no context rule today, S6) |
| The config topic and the watcher-events topic | A `config@1` line for a context key is one line to the user, no action |

After this CR, `git grep -nE "115[,_]?000|130[,_]?000"` on `skills/`, `scenario/`, `docs/` and
`evals/` returns nothing.

### 4. The list and the warnings

- `commands/rules.py` `playbook()` and `declare/rules.py`: the `--context` flag. Output, in order:
  the autocompact and the maximum with value and source file; the per-host compaction note
  (Claude Code: agent files; Copilot and T3 Code: not set by chantier); the Driver agent windows;
  `applies from each Driver's next take`; `measured by: round, note, stack`; then W1 to W3. Exit 0.
- Plain `playbook` and `playbook --batch`: one `context: autocompact <a>, maximum <m>` line after
  `limits:`, followed by any warning.
- `commands/opening.py`: the warnings after the `next:` line of `open`.

### 5. The board

- `clients/web/js/views/config-limits.js`: `LIMITS` gains `{key:'context.autocompact',
  id:'autocompact', min:1}` and `{key:'context.maximum', id:'maximum', min:1}`; the view shows
  `context_warnings`.
- `en-board.js` and `fr-board.js`: `config.limits.autocompact`, `.maximum` and their `.text`
  (the maximum's text says it is the safety net for a missing or badly configured autocompact).
- `board/config_api.py` `_limit_line`: "... applies from each Driver's next take".
- `hub/schemas.py`: `LIMITS` gains the two keys; `config_text` says "applies from each Driver's
  next take; tell the user, act on nothing".
- `edit.py` and `edit_text.py`: accept the two keys; a save's reply carries the warnings.

### 6. Docs, evals and scenario

- `AGENTS.md` (lines 84, 85, 102) and `CONTRIBUTING.md` (line 124): "the two limits" becomes "the
  limits".
- `docs/agents-and-models.md`: the two settings, the host matrix, the known gap.
- `docs/web-board.md` line 126 and `docs/server-api.md` line 120: the context rows.
- `docs/tutorial-claude-code.md` line 239: the Drivers compact at the shipped autocompact.
- `docs/proofs/claude-code.md` lines 294 to 328 (`compact`): the Driver window and the known gap.
- `evals/kit/audit.py` line 91: `WINDOW = 200_000` is replaced by the window read per agent file
  (J17, line 621).
- `scenario/run_scenario.py`: line 1350 (`phase` prints `ok` only); lines 7000 to 7021 (the
  expected `note` lines with the S4 suffix); lines 7202 to 7204 (the check asserts no figure in the
  CR Driver's card and topics); a new step sets `context.maximum` below the autocompact (W1 shown,
  `open` not blocked) and drives a `note` past the maximum (`; maximum reached`).

## Out of scope

- Writing agent files from `chantier.yaml` (S2; W2 covers the gap).
- A window trial on any host (S10).
- A maximum for the QA Driver (S6).
- The context size question of the configure skill (CR-540): this CR's `context:` line wakes it;
  it is not edited here.
- Any new CLI command (S8).

## Host and default matrix

| Host | Who compacts | Window set by | `context:` line | Maximum applies |
|---|---|---|---|---|
| Claude Code, plugin's Drivers | The host | Agent files, 300000 shipped | Measured | Yes |
| Claude Code, user's own agent | The host | The user's agent file | Measured | Yes |
| Copilot | The host's own, unproved | Not set by chantier | `not measured` with the limits | No (not measured) |
| T3 Code | The host's own, unproved | Not set by chantier | `not measured` with the limits | No (not measured) |
| A host that measures but cannot compact (none today) | Nobody | - | `does not compact` | Yes, and the autocompact value acts as the hand-back point |

## Acceptance evidence

- Unit: `limits_check` accepts and refuses; `_KEYED`; `context_line` with recorded limits, with
  none, with `maximum reached`, `not measured`; `take` and `take stack` record `context_limits`;
  `phase` prints `ok` only; the agent-window test; W1 to W3.
- `playbook --context` output pasted in the PR body (shipped values, then a repository override
  showing its layer and W1).
- The board's Limits tab with the two rows and a warning, screenshot in the PR body; CR-539's test
  that `limits` holds exactly two keys is updated to four.
- Scenario: the changed and new steps pass.
- The `git grep` of section 3 returns nothing.
- `test_brief_bytes.py` passes with every card at or below its figure at the base.

## Gates

- The project's gates as for any CR, run on the base of the take; this CR becomes the top of the
  stack, so the local Windows long gate moves to it (the O-11 waiver named CR-546; the Chief of
  Staff restates it for this CR).

## Base and order in batch-33

The CR goes into the running batch-33, on top of its stack and below the release CR-524:

- `order after <cr> CR-532, CR-533, CR-535, CR-541, CR-542`; CR-524 gains a wait on this CR.
- Base: the head of the CR below it at `take`; origin/main is fd348eb2 today (CR-516, 517, 527, 528
  and 531 merged).
- Its own Driver runs under batch-33's note "no context hand-back".
- CR-524's release notes name this CR.

### Overlap with batch-33

| CR | Shared files | How this CR handles it |
|---|---|---|
| 518, 519 | Driver cards, `topics.json`, `BRIEF_BYTES`; 519 joins the -pN pages (config-p1 to p3 into `config.md`, watcher-events-p1/p2 into `watcher-events.md`) | Edits go by meaning, wherever the sentence sits after the join |
| 520 | Driver cards, `run_scenario.py` (other lines), lower `BRIEF_BYTES` | Cards fit the lowered figures; scenario edits on the lines of section 6 |
| 521 | `cr-driver.md`, `topics.json`, `AGENTS.md` | Rebase on it; only the context sentences change |
| 529 | `release-driver.md` | One line; no new rule there |
| 530, 534 | `delivery.py` | Not edited here (S4) |
| 532, 536 | `test_brief_bytes.py` (other roles) | Only the Driver figures are read |
| 533 | watcher-events-p2 | One context line added |
| 535 | `hub/schemas.py`, `web-board.md`, watcher-events-p2 | `LIMITS` and `config_text` only |
| 537 | `playbook/lines.py` | Leaves `context_line` unchanged; no conflict |
| 538 (`4-batch/1-pending/538-chantier-configure`) | `lines.py`, `rules.py` (fallback line after `escalate:`), `config.py`, `chantier.defaults.yml`, `agents-and-models.md`, the config topic, `test_limits.py`, `test_playbook_config.py` | 538 adds no context key and keeps the context size dormant; this CR adds the keys and the `context:` line after `limits:` |
| 539 | `config-limits.js` `LIMITS` ("the one place the CR that defines a context setting extends"), `config_api.py`, `schemas.py`, `edit*.py`, i18n, `server-api.md`, `web-board.md` | Extends `LIMITS`; updates its two-key test |
| 540 | Configure skill (context question dormant until `playbook` names a context setting), tutorial, `agents-and-models.md` | The `context:` line wakes it; no skill edit |
| 541 | README and docs | Docs edits by meaning |
| 524 | Release notes | Must name this CR |

## Risk

- The window is unproved above 200k on Claude Code (measured compaction near 165k to 170k even at
  300000). If the host compacts earlier, nothing breaks: the Driver compacts earlier. If it never
  compacts, the maximum ends the Driver at 400,000 by a hand-back.
- A user value on Claude Code that does not reach the plugin's Drivers: W2 says it.
- Overlap with nine batch-33 CRs: the order above puts this CR last before the release.

## Open questions

None. Every point is settled above (S1 to S12); the Chief of Staff may overrule any of them.
