# Surface slots: a cap on Drivers across a planning surface

Short name: `surface-slots`.

## Goal

A project's batch has its own slots (`batch.slots`, for example 4), but nothing caps the Drivers that run at once across a whole planning surface. Several projects running batches at once loaded the machine past what it could carry, and the user stopped batch-36 on 2026-12-15.

This CR adds a surface limit beside each project's slots. A project never runs more than its own slots, and the surface never runs more than its limit. When the limit holds a project back, the CLI says why in plain words and what to do, and the board shows those same words. A freed surface slot goes to the least served project that has a CR ready, so a project with a large batch cannot starve a smaller one.

## Decisions (from `02-answers.md`)

| Q | Decision |
| --- | --- |
| Q1 | The unit is the one the project's slots use today (`rails.held`): one per CR in `working` and one per open QA order. The surface's count is the sum of `held` over every open batch (running or paused) of the surface. A Driver's sub-agents (Coder, Inspector, Verifier, long gate) do not count. The stack driver holds no project slot today, so it holds no surface slot. |
| Q2 | The limit is a key in the `chantier.yaml` at the surface's root, editable on the board's Configuration page like `batch.slots`. If it is not set, there is no cap. The shipped defaults file holds no value for it. |
| Q3 | Least served first. The next free surface slot goes to the project with the fewest held slots relative to its own slots (or the one that has waited longest), among the projects with a CR ready. |
| Q4 | Refuse and reserve. While a slot is reserved for a less served project, a more served project's `take` is refused with the reason in plain words. The reservation lapses if the less served project does not take its CR in time, so a slot is never left empty for nothing. |
| Q5 | A reservation holds 3 minutes by default, set by a second key in the surface's `chantier.yaml` and on the Configuration page. After that, the slot goes to the next project by the Q3 rule. |
| Q6 | A limit lowered below the running workers stops nothing: the running Drivers finish. While the surface holds more workers than its limit, every `take` is refused with the reason, and the load falls at each hand-back. The UI says the surface is above its limit (for example "5 running, limit 3"). |
| Q7 | The CLI says it first: the reason a slot is not filled and what to do, in `status`, `next` and the refusal of `take`. The board shows those same words per project and per CR. There is one source, and the board has no words of its own. |
| Q8 | The watcher tells a waiting project when a surface slot frees. A journal line wakes only the project entitled to the slot (the least served with a CR ready). The other projects are not woken. |
| Q9 | The only way past a refusal is a higher limit. There is no per-CR exception and no exempt kind: a release, a QA order and a fix all count. The refusal says: surface full (n/limit), wait for a hand-back, or the user raises the surface's limit. |

The overlap named in the answers: CR 638 `timeline-show-project-slots-and-surface` (in `4-batch/1-pending`) reads the limit this CR creates. It lands after this CR, or it reads an absent limit as "no cap". Its own specification leaves `timeline.slots.surface` null and says that computing it belongs to this CR. See question 3.

## Behaviour

### The configuration

Two keys under a new top-level key `surface`, in the surface root's `chantier.yaml` (or `chantier.yml`):

```yaml
surface:
  slots: 6          # Drivers at once across every project of this surface; not set: no cap
  reservation: 3m   # how long a freed slot waits for the project it is reserved for
```

- `surface.slots` is a whole number, 1 or more. It is not set in the shipped defaults (Q2), so with no user value there is no cap and nothing in this CR changes the CLI's behaviour.
- `surface.reservation` is a duration `<whole number><s|m|h>`, one minute or more (the same form as `hosts.<host>.timing`). The shipped `config/chantier.defaults.yml` sets `surface: reservation: 3m` (Q5), and `defaults_check` requires it as it requires the other limits.
- Only the surface layer may set these keys, together with the shipped defaults for `reservation`. In a project's `chantier.yaml` (the surface's project folder or the code repository's) the key is refused as a configuration problem: `surface: set in the planning surface's root chantier.yaml (<path>), not in a project's`. A project with no external planning surface has no surface: the key is refused in its repository file with `surface: this project plans in its own repository; a planning surface's root chantier.yaml holds the surface's limit`, and that project never has a cap. A plain `default` resets the key, as for the other keys.

### The rule `take` applies

The surface check runs when a project takes a slot, which today means `check_slot`: a `take` of a CR that is not `working` (queued, or ready or blocked taken back with `--note`), and an `order qa`. A `take --note "resume: ..."` of a working CR keeps its slot, so it has no surface check, as it has no project check today. `take stack` holds no slot and has no surface check. A release, a fix and a QA order are checked like any other take (Q9).

The steps, in order, after the project's own checks pass:

1. If `surface.slots` is not set, nothing more is checked.
2. Let `W` be the held slots of every open batch of the surface, this project's included, and `L` the limit. If `W >= L`, the take is refused because the surface is full, or above its limit when `W > L`.
3. Let `free = L - W`, and let `R` be the live reservations held for other projects (one slot each). If `free - R <= 0`, the take is refused because the slot is reserved for the named project.
4. Otherwise the take goes ahead. When this project held the live reservation, the take uses it up.

The check, the batch record's write and the reservation's write happen under one surface lock, so two projects' takes at the same moment cannot both pass the last slot.

### Reservations

- **When one is made.** A slot frees when a saved change of a batch lowers its `held` count, from a hand-back with any result, a `hold`, a `park`, a `cancel`, a QA order done, the end of a CR, or anything else. The surface limit being raised also frees slots (see "The board's Configuration page" below). When the surface is set and a slot frees, the CLI ranks the projects that have a CR ready. It reserves the slot for the first one, unless free slots outside the reservations already cover it.
- **"A CR ready".** The project has an open batch that is running (not paused), its own slots have a free slot, its budget is not spent, and `status.words.next_to_start` names a CR. These are the same rules the Foreman's `take` due line already uses.
- **"Least served" (Q3).** The projects are ordered by held slots over own slots, lowest first. A tie goes to the project that has waited longest (see question 2 for what measures the wait).
- **How long.** A reservation lasts `surface.reservation` from the moment the slot freed. It ends early when its project takes a slot, or when its project no longer has a CR ready (its batch paused or closed, or its queued CRs all wait).
- **After it lapses.** The slot goes to the next project by the Q3 rule (Q5). How that project learns of it is question 1.
- **A project's own freed slot.** When the project that freed the slot is itself the least served one with a CR ready, the slot is reserved for it and no journal line is written: its steering session already handles the hand-back.

### The wake (Q8)

When a slot frees and the reservation goes to a project other than the one whose change freed it, the CLI appends one line of a new published type, `surface-slot@1`, to the entitled project's `forge-journal.jsonl`. It uses the one append function `hub.journal.append`, with source `cli` and audience `project`. The payload holds `batch` (the entitled project's batch), `cr` (its CR ready, from `next_to_start`), `until` (the reservation's end), and `from` (the freeing project and its CR or order). The line wakes.

Its text: `surface slot free for <project>: take <cr> before <HH:MM> (freed by <project> <cr>); after that it goes to the next project`.

The Foreman's watcher reads this type too, so `hub/watch_lines.FOREMAN_TYPES` gains `surface-slot@1`, and so does the Chief of Staff's watcher in direct mode. No other project gets a line.

### The words (Q7): one function, every reader

The new module `core/surface_slots.py` reads the surface, its limit, the open batches' held counts and the reservations. It returns the facts and one sentence, the first that applies, saying why a project's free slot is not filled. `rails`, `status`, `next`, the board and the wake line all use this one function, so nothing words it twice.

| Case | Sentence (fields in angle brackets) |
| --- | --- |
| surface full | `slots held back: the surface runs <W> of its <L> workers (<project> <n>, ...); wait for a hand-back, or the user raises surface.slots (<surface>/chantier.yaml or the board's Configuration page)` |
| surface above its limit | `slots held back: the surface runs <W> workers, above its limit of <L> (<project> <n>, ...); nothing is stopped: the load falls at each hand-back; wait, or the user raises surface.slots (...)` |
| reserved for another project | `slots held back: the free surface slot is reserved for <project> until <HH:MM> (less served: <h> of <s> slots held, <cr> ready); wait for it to take its CR or for the reservation to lapse, or the user raises surface.slots (...)` |
| budget spent | the budget refusal's existing words |
| batch paused | `slots idle: the batch is paused` |
| every queued CR waits | `slots idle: every queued CR waits: <cr> waits for <what>; ...`, from `status.words.waits` |
| nothing queued | `slots idle: no queued CR` |

- **`take` and `order qa` refusal.** The refusal from `rails.check_take`'s slot step, or a new `check_surface` called from `commands/take_checks.check_take_all` right after `check_take`, is `no surface slot for <cr or "a QA driver">: ` followed by the "surface full", "above its limit" or "reserved" sentence without its `slots held back: ` prefix. Because the check sits in `check_take_all`, `chantier access claim <cr>` gives the same answer.
- **`status`.** Its slots line adds the surface figure when a limit is set (`slots: <h> of <s> held; surface <W> of <L>`), followed by the sentence when the project has a free slot that is not filled. The P14 line `other batches on this surface: ...` stays as it is.
- **`next --epoch`** (the steering session's due list, `status/due._takes`). When the project has a free slot but the surface holds it back, the due list has no `take` line. It has one line with the sentence instead, so the Foreman does not try a take that will be refused. Plain `next` (the Chief of Staff's view, `commands/next_advice.chief_view`) gives the same sentence.
- **The `take` line.** `took <cr> (<h> of <s> slots held)` adds `, surface <W> of <L>` when a limit is set.

### The board

- **State.** In `board/state._batch` and `status/views` (the dashboard), `slots` keeps `taken` and `total`. It gains `surface`, which is null when there is no limit, else `{running, limit, others: {<project>: <n>}, above: bool, reserved_for: <project or null>, until: <iso or null>}`, and `reason`, the sentence above or null. Each queued CR row gains `held_back`: the sentence, on the CR `next_to_start` names, when the surface holds it back.
- **Web client** (`clients/web/`; read `DESIGN.md` first and keep it true). The batch head (`js/views/batch-head.js`) and the home project card (`js/views/home-batch.js`) show the surface figure beside the project's slots, for example "Surface 5 of 6", and "5 running, limit 3" when the surface is above its limit (Q6). Beneath it they show the `reason` text as the server gives it. The CR row named by `held_back` shows that text. The page translates no reason. Only its labels ("Surface", "running", "limit") go in `js/i18n/en*.js` and `fr*.js`.
- **The Configuration page** (`js/views/config-limits.js`, `board/config_api.py`, `playbook/edit.py`, `playbook/edit_write.py`, `playbook/edit_views.py`). It shows `surface.slots` and `surface.reservation` in their own group, labelled as the whole surface's and naming the file. A save of either key writes the surface root's `chantier.yaml` with the same reading, checks and writing the project's file gets, including its `base_sha256` guard. The surface writer then publishes that file, which is already a published path. A save appends its `config@1` line to the saving project's journal as other limits do, with the line `surface.slots <old> -> <new>: from the next take`. A save that raises `surface.slots` frees slots: it makes the reservations and the `surface-slot@1` line described above.
- **CR 638's timeline.** This CR does not fill CR 638's `timeline.slots.surface` (see question 3).

## What changes, file by file

Paths are under `skills/chantier/scripts/cli/src/chantier/` unless they say otherwise.

- `config/chantier.defaults.yml` (repository root): add `surface: reservation: 3m` with a comment. There is no `slots` entry.
- `playbook/config.py`: the top-level key `surface` in `_KEYED` and in the unknown-key message.
- A new `playbook/surface_check.py` checks the two keys, refuses them outside the surface layer, and gives `defaults_check` the "lacks `surface.reservation`" line.
- `playbook/layers.py` or `playbook/limits.py`: a reader `surface_limits(repo)` that reads `surface.slots` from the surface layer only, and `surface.reservation` from the surface layer, else from the defaults. `LIMIT_KEYS` stays the project's four keys. The board's view lists the surface keys apart.
- `core/surface_batches.py`: it keeps `other_batches`. The per-project reading it already does, with no lock or git call, is shared with the new module.
- A new `core/surface_slots.py` holds the surface's count, the ranking, the reservations, the sentence, and the surface lock.
- `rails.py` and `commands/take_checks.py`: the surface check (see "The rule `take` applies").
- `commands/orders.py`: `order qa` runs the surface check after `check_slot`.
- `commands/driver.py`: `take` holds the surface lock around its check and record, and its line gains the surface figure.
- `lifecycle/session.RenderedBatch.after_save`, or the layer above it that sees the record before and after a change: when `held` fell and a limit is set, it makes the reservation and appends the wake line. A failure there warns on stderr and never undoes the saved change, as `after_save` already does.
- `status/due.py`, `commands/next_advice.py`, `commands/batch_status.py`, `status/views.py`, `board/state.py`, `board/crs.py`: the sentence and the figures.
- `hub/schemas.py`, `hub/schemas.json`: the published type `surface-slot@1`, which wakes. `hub/watch_lines.py`: `FOREMAN_TYPES` gains it.
- `board/config_api.py` and `playbook/edit*.py`: the surface keys and their file.
- Web client: the files named in "The board" above.
- Cards and docs: `skills/chantier/references/concepts.md` (slots), `references/topics/config.md` (the `surface` key), `references/topics/watcher-events.md` (the new line), `references/topics/batch-plan-show.md` (P14 next to the surface figure), `docs/planning-folder.md` (the journal type table and its writers), `docs/server-api.md` (`slots.surface`, `slots.reason`, `held_back`, the configuration's surface keys), `docs/web-board.md`.
- `AGENTS.md`, the project's rules, which list what chantier writes and reads:
  - the surface root's `chantier.yaml`, written by the board's Configuration page for its `surface` key;
  - in the git folder, `chantier/surface-slots.json` (the live reservations, never published) and its lock `chantier/surface-slots.lock`;
  - a CLI command appending one `surface-slot@1` line to another project's journal of the same surface, through the one append function;
  - the Foreman's watcher reading `surface-slot@1`.

## Host and default matrix

There is nothing host-specific. The matrix is the configured value against the planning layout:

| Cell | Expected |
| --- | --- |
| external surface, `surface.slots` not set (shipped default) | no surface check, no figure, no line; behaviour as today |
| external surface, `surface.slots: 6`, `surface.reservation` not set | cap of 6; reservations of 3 minutes, from the shipped default |
| external surface, `surface.slots: 6`, `surface.reservation: 5m` | cap of 6; reservations of 5 minutes |
| key set in a project's `chantier.yaml` (surface project folder or repository) | refused as a configuration problem naming the surface's file |
| in-project planning (no surface) | key refused in the repository's file; never a cap |

## Out of scope

- Any process stopped or interrupted when the limit is lowered (Q6).
- A per-CR exception or an exempt kind (Q9).
- Counting the stack driver or a Driver's sub-agents (Q1).
- CR 638's timeline Surface line (question 3).
- Batches of the surface run on another machine: their held slots count only as far as the `batch.json` this clone holds. Reservations live in this clone's git folder.
- A `chantier models set`-like command for the surface keys. The answers name the file and the board only.

## Evidence

- `just check` on the three systems through the PR's CI, and the long gate `scenario`, since the CLI and the cards change. Run the Windows long gate as the project's rules say.
- Tests (in-process, parametrized, few; `tests/` is `skills/chantier/scripts/cli/tests/`):
  - `test_rail_refusals.py`: a prepared surface with two projects' batches:
    - limit not set: the take passes;
    - surface full: the "surface full" refusal text, whole;
    - above the limit after a lowered limit: the "above its limit" text, and no CR changed;
    - a live reservation for the other project: the "reserved" text naming it and its time;
    - that reservation lapsed: the take passes;
    - the reserved project's own take: it passes and uses up the reservation;
    - `order qa` and a release take are refused like a CR (Q9);
    - `take --note "resume: ..."` of a working CR is not checked;
    - `access claim` gives the same text.
  - The ranking: a project with 1 of 4 held is served before one with 3 of 4. A project with no CR ready, or whose own slots are full, is passed over.
  - The wake: a hand-back in project A with project B entitled appends exactly one `surface-slot@1` line to B's journal and none to A's. A hand-back where A is itself entitled appends none.
  - `test_limits.py`: the key's checks (whole number 1 or more, duration of one minute or more, unknown sub-key), refused in a project layer and in-project. One check reads the shipped `config/chantier.defaults.yml` at the head under test and asserts `surface.reservation` is set there and `surface.slots` is not.
  - `test_board_config.py`: a save of `surface.slots` writes the surface root's file, not the project's. It appends its `config@1` line. A raise with a waiting entitled project appends its `surface-slot@1` line.
  - `test_watch_foreman.py`: a `surface-slot@1` line wakes the Foreman's watcher. `test_event_types.py`: the type's schema in `schemas.json`.
  - `status`, `next --epoch` and the board's `board.get` show the same sentence for one prepared state, compared as text.
- Screenshots of the batch head, the home card and the Configuration page, before and after, by `.agents/guidelines/screenshots.guidelines.md`, with no username or home folder in the image.
- `just mod` is not needed: `hooks/` and `types/` do not change.

## Questions for the Chief of Staff

1. **When a reservation lapses (Q5), who tells the next project?** The answers give the slot to the next project by the Q3 rule and wake only the entitled project (Q8), but no process runs at the moment a reservation lapses. There are two options:
   - (a) No wake at the lapse. The next project's steering session sees the free slot at its next `next`, `status` or heartbeat. The reservation ends and the slot is open to the next take that the Q3 ranking allows.
   - (b) The forge hub, at its next cycle, writes a `surface-slot@1` line for the next project and reserves the slot for it. This is a new duty for the hub, and the project's rules would have to name it.

   Also: does the lapsed slot pass as a new reservation to the next project, or is it open to the first take after the lapse?
2. **"Or has waited longest" (Q3): a tie-break or a second rule?** This specification uses it to break a tie in held slots over own slots. It measures the wait from the project's last take (else its batch's start). Is that the measure the user meant?
3. **CR 638's Surface line.** CR 638's specification says that computing `timeline.slots.surface` (the surface's workers over time, `capped`, `held_back`) belongs to this CR. The answers here do not ask for it, and it needs a replay of every project's events over time. Does it belong in this CR, in CR 638, or in a later CR?
