# Surface slots: a cap on Drivers across a planning surface

Short name: `surface-slots`.

## Goal

A project's batch has its own slots (`batch.slots`, for example 4), but nothing caps the Drivers running at once across a whole planning surface. Several projects running batches at once loaded the machine past what it could carry, and the user stopped batch-36 on 2026-12-15.

This CR adds a surface limit beside each project's slots. A project never runs more than its own slots, and the surface never runs more than its limit. When the limit holds a project back, the CLI says why in plain words and what to do, and the board shows those same words. A freed surface slot goes first to the least served project that has a CR ready, so a project with a large batch cannot starve a smaller one.

This CR also computes, from the projects' events, the slots used over time: the batch's own and the surface's. The board serves them in the shape that CR 638 (`timeline-show-project-slots-and-surface`) specifies, so CR 638 only draws them.

## Decisions (from `02-answers.md`)

| Q | Decision |
| --- | --- |
| Q1 | A worker is counted the same way as a project slot today (`rails.held`): one per CR in `working` and one per open QA order. The surface's count is the sum of `held` over every open batch (running or paused) of the surface. A Driver's sub-agents (Coder, Inspector, Verifier, long gate) do not count. The stack driver holds no project slot today, so it holds no surface slot. |
| Q2 | The limit is a key in the `chantier.yaml` at the surface's root, editable on the board's Configuration page like `batch.slots`. Not set means no cap. The shipped defaults file has no value for it. |
| Q3 | Least served first: a freed surface slot goes to the project that holds the fewest active workers relative to its own slots, among the projects with a CR ready. |
| Q4 | Refuse and reserve: while a slot is reserved for a less served project, a more served project's `take` is refused with the reason in plain words. The reservation lapses if the less served project does not take its CR in time, so a slot is never left empty for nothing. |
| Q5 | A reservation holds 3 minutes by default, set by a second key in the surface's `chantier.yaml` and on the Configuration page. |
| Q6 | A limit lowered below the running workers stops nothing: the running Drivers finish. While the surface holds more workers than its limit, every `take` is refused with the reason, and the load falls at each hand-back. The UI says that the surface is above its limit (for example "5 running, limit 3"). |
| Q7 | The CLI says it first: the reason a slot is not filled and what to do, in `status`, `next` and the refusal of `take`. The board shows those same words per project and per CR. They come from one source, and the board has no words of its own. |
| Q8 | The watcher tells a waiting project that a slot freed: a journal line wakes the project entitled to it (the least served with a CR ready). The other projects are not woken. |
| Q9 | The only way out of a refusal is a higher limit. There is no per-CR exception and no exempt kind: a release, a QA order and a fix all count. The refusal says: surface full (n/limit), wait for a hand-back, or the user raises the surface's limit. |
| Q10 | A reservation that lapses is not passed on: the slot is no longer reserved, and the first `take` that the Q3 ranking allows takes it. Nobody is woken at the lapse. The next project sees the free slot at its next `next`, `status` or heartbeat. The forge hub gets no new duty. |
| Q11 | "Waited longest" only breaks ties. The ranking is held slots over own slots, lowest first. On a tie, the project whose last `take` is the oldest goes first, or, with no take, the project whose batch started first. |
| Q12 | This CR computes the surface's workers over time that CR 638's `timeline.slots.surface` needs, with its `capped` and `held_back`, from the projects' events. CR 638 only draws it. CR 638's own specification gives the shape. |

The answers name the overlap: CR 638 lands after this CR.

## Behaviour

### The configuration

Two keys under a new top-level key `surface`, in the surface root's `chantier.yaml` (or `chantier.yml`):

```yaml
surface:
  slots: 6          # Drivers at once across every project of this surface; not set: no cap
  reservation: 3m   # how long a freed slot waits for the project it is reserved for
```

- `surface.slots` is a whole number, 1 or more. The shipped defaults do not set it (Q2), so with no user value there is no cap, and the CLI's refusals stay as they are today.
- `surface.reservation` is a duration of the form `<whole number><s|m|h>`, one minute or more, the same form as `hosts.<host>.timing`. The shipped `config/chantier.defaults.yml` sets `surface: reservation: 3m` (Q5), and `defaults_check` requires it, as it requires the other limits.
- Only the surface layer may set these keys, plus the shipped defaults for `reservation`.
  - In a project's `chantier.yaml` (the surface's project folder or the code repository's), the key is refused as a configuration problem: `surface: set in the planning surface's root chantier.yaml (<path>), not in a project's`.
  - A project with no external planning surface has no surface. The key is refused in its repository file with `surface: this project plans in its own repository; a planning surface's root chantier.yaml holds the surface's limit`, and such a project never has a cap.
  - A plain `default` resets the key, as for the other keys.

### The rule `take` applies

The surface check applies where `check_slot` applies today:

- It applies to a `take` of a CR that is not `working` (queued, or ready or blocked taken back with `--note`), and to an `order qa`.
- It does not apply to a `take --note "resume: ..."` of a working CR, which keeps its slot. The project's own check skips this case today too.
- It does not apply to `take stack`, which holds no slot.
- A release, a fix and a QA order are checked like any other take (Q9).

After the project's own checks pass, the steps are:

1. If `surface.slots` is not set, nothing more is checked.
2. Let `W` be the slots held by every open batch of the surface, this project's included, and `L` the limit. If `W >= L`, the take is refused: the surface is full, or above its limit when `W > L`.
3. Let `free = L - W`, and `R` the number of live reservations held for other projects (one slot each). If `free - R <= 0`, the take is refused: the free slot is reserved for the named project.
4. Otherwise the take goes ahead. If this project held a live reservation, the take uses it up.

The check, the batch record's write and the reservation's write happen under one surface lock, so two projects' takes at the same moment cannot both pass the last slot.

### Reservations

- **When a reservation is made.** A slot frees when a saved change of a batch lowers its `held` count: a hand-back of any result, a `hold`, a `park`, a `cancel`, a QA order done, the end of a CR. A raised `surface.slots` frees slots too (see "The Configuration page"). When the limit is set and a slot frees, the CLI ranks the projects that have a CR ready. It reserves the slot for the first of them, unless free slots outside the existing reservations already cover that project.
- **"A CR ready".** The project's open batch is running (not paused), its own slots have one free, its budget is not spent, and `status.words.next_to_start` names a CR. These are the rules the Foreman's `take` due line already uses.
- **"Least served" (Q3, Q11).** The ratio of held slots to own slots, lowest first. A tie goes to the project whose last `take` event is the oldest, or, with no take, to the project whose batch started first.
- **How long it lasts.** `surface.reservation` from the moment the slot freed. It ends early when its project takes a slot, or when its project no longer has a CR ready (batch paused or closed, or every queued CR waits).
- **After it lapses (Q10).** It is gone, and no new reservation replaces it. The slot is open to the first `take` that steps 2 and 3 allow, so the remaining live reservations still count. No line is written and nobody is woken. The other projects see the slot at their next `next`, `status` or heartbeat.
- **A project's own freed slot.** If the project whose change freed the slot is itself the least served with a CR ready, the slot is reserved for it and no journal line is written: its steering session already has the hand-back.
- **Storage.** The live reservations are kept in `chantier/surface-slots.json` in the surface's git folder, which is never published. Its lock is `chantier/surface-slots.lock` beside it. A lapsed entry is dropped at the next read under the lock.

### The wake (Q8)

The CLI writes one journal line when a slot frees and the reservation goes to a project other than the one whose change freed it:

- **The line.** One line of a new published type, `surface-slot@1`, appended to the entitled project's `forge-journal.jsonl`. It goes through the one append function `hub.journal.append`, with source `cli` and audience `project`.
- **Payload.** `batch` (the entitled project's batch), `cr` (its CR ready, from `next_to_start`), `until` (the reservation's end), and `from` (the freeing project, and its CR or order). The line wakes its watcher.
- **Text.** `surface slot free for <project>: take <cr> before <HH:MM> (freed by <project> <cr>); after that it goes to the first take the ranking allows`.
- **Readers.** `hub/watch_lines.FOREMAN_TYPES` gains `surface-slot@1`, so the Foreman's watcher reads it. The Chief of Staff's watcher reads it in direct mode. No other project gets a line, and nothing is written when a reservation lapses (Q10).

### The words (Q7): one function, every reader

A new module, `core/surface_slots.py`, reads the surface, its limit, the open batches' held counts and the reservations. It returns the figures and the first sentence below that applies. `rails`, `status`, `next`, the board and the wake line all use it; nothing words this twice.

| Case | Sentence (fields in angle brackets) |
| --- | --- |
| surface full | `slots held back: the surface runs <W> of its <L> workers (<project> <n>, ...); wait for a hand-back, or the user raises surface.slots (<surface>/chantier.yaml or the board's Configuration page)` |
| surface above its limit | `slots held back: the surface runs <W> workers, above its limit of <L> (<project> <n>, ...); nothing is stopped: the load falls at each hand-back; wait, or the user raises surface.slots (...)` |
| reserved for another project | `slots held back: the free surface slot is reserved for <project> until <HH:MM> (less served: <h> of <s> slots held, <cr> ready); wait for it to take its CR or for the reservation to lapse, or the user raises surface.slots (...)` |
| budget spent | the budget refusal's existing words |
| batch paused | `slots idle: the batch is paused` |
| every queued CR waits | `slots idle: every queued CR waits: <cr> waits for <what>; ...`, from `status.words.waits` |
| nothing queued | `slots idle: no queued CR` |

The commands use the sentence this way:

- **Refusal of `take` and `order qa`.** A new `check_surface` runs from `commands/take_checks.check_take_all` right after `check_take`, and from `order qa` after `check_slot`. Its refusal is `no surface slot for <cr or "a QA driver">: ` followed by the full, above-limit or reserved sentence without its `slots held back: ` prefix. Because the check sits in `check_take_all`, `chantier access claim <cr>` answers the same.
- **`status`.** The slots line adds the surface's figure when a limit is set: `slots: <h> of <s> held; surface <W> of <L>`. When the project has a free slot that is not filled, the sentence follows. The P14 line `other batches on this surface: ...` stays as it is.
- **`next --epoch`** (`status/due._takes`). When the project has a free slot that the surface holds back, the due list gives no `take` line and gives the sentence instead, so the Foreman does not try a take that will be refused. Plain `next` (`commands/next_advice.chief_view`) gives the same sentence.
- **The `take` line.** `took <cr> (<h> of <s> slots held)` adds `, surface <W> of <L>` when a limit is set.

### The slots over time (Q12, for CR 638)

`board/times.timeline` returns `slots`, in the shape of CR 638's specification (`4-batch/1-pending/638-timeline-show-project-slots-and-surface/03-change-spec.md`, "Server"):

```json
"slots": {
  "project": [{"from": "<iso>", "to": "<iso or null>", "used": 2, "total": 4, "held_back": false}],
  "surface": [{"from": "<iso>", "to": "<iso or null>", "used": 5, "total": 6, "others": 3, "capped": false}]
}
```

CR 638's own "Server" part (the `slots` events of `open`, the `project` series, its opening total) needs the same per-batch count that the surface sums. That part is delivered here, by the rules CR 638's specification gives, so CR 638 keeps only the web client and its docs:

- **`project`.** It follows CR 638's table "What a used slot is" and its rules on totals, word for word:
  - `take`, `handback`, `hold`, `park`, `cancel`, the end of a CR, `order drop` freed only at its `cancel`, `order qa` up to its `order-done`, and `order slots <n>` taking effect at the order;
  - the opening total from the `open` event's new `slots` field, written by `commands/opening.py`; with none and no `order slots`, the batch's current slots; else null;
  - neighbouring stretches with the same values merged, and a stretch of no duration dropped;
  - the last stretch open, ending at "now" with `slots.taken` and `slots.total`.

  One function, a new `core/slot_series.py`, computes a batch's held count over time from its `events.jsonl` and its CRs. The `project` list and the surface's sum both use it.
- **`surface.used`.** At each moment, the sum of `used` over this batch and every other project's open batch of the surface. Each other batch's count comes from the same function, applied to its own `events.jsonl`, read with no lock, the way `core/surface_batches` reads `batch.json`.
- **`surface.others`.** `used` minus this project's `used` at the same moment.
- **`surface.total`.** The limit at that moment:
  - the `new` of the latest `config@1` line for `surface.slots` at or before that moment, across the surface's projects' `forge-journal.jsonl`;
  - before the first such line, that line's `old`;
  - with no such line, the current limit;
  - the open last stretch always takes the current limit.

  A stretch with no cap (total null) is not served. `surface` is null when there is no cap at any moment of the timeline, and CR 638 then draws no Surface line.
- **`capped`.** True when the surface's `used` is at or above its `total` while this project's `used` is below its own `total`. This is CR 638's definition.
- **`held_back`.** True on each `project` stretch for the moments `capped` is true. The `project` stretches are cut at those moments.
- **Cuts.** A stretch ends at any change of `used`, `total`, `others` or `capped`, and the same merge and drop rules apply.
- **Where it is served.** `board/state._batch` passes `timeline` the batch's current slots, the surface's current limit and the other projects' open batches' events. `board.get` and the `board` topic carry it as part of `timeline`. The module docstring's rule "nothing but times, kinds and a step's detail leaves here" is updated to name these counts. The existing `slots` field (`taken`, `total`) is unchanged.

### The board

- **State.** In `board/state._batch` and in `status/views` (the dashboard), `slots` keeps `taken` and `total`, and gains two fields:
  - `surface`: null with no limit, else `{running, limit, others: {<project>: <n>}, above: bool, reserved_for: <project or null>, until: <iso or null>}`;
  - `reason`: the sentence above, or null.

  Each queued CR row gains `held_back`: the sentence, on the CR that `next_to_start` names, when the surface holds it back.
- **Web client** (`clients/web/`; read `DESIGN.md` first and keep it true).
  - The batch head (`js/views/batch-head.js`) and the home project card (`js/views/home-batch.js`) show the surface's figure beside the project's slots, for example "Surface 5 of 6", or "5 running, limit 3" above the limit (Q6).
  - Under it they show the `reason` text as the server gives it, and the CR row named by `held_back` shows its text. No reason is translated on the page.
  - Only the labels ("Surface", "running", "limit") go in `js/i18n/en*.js` and `fr*.js`.
  - The Timeline's slot lines are CR 638's.
- **The Configuration page** (`js/views/config-limits.js`, `board/config_api.py`, `playbook/edit.py`, `playbook/edit_write.py`, `playbook/edit_views.py`).
  - It shows `surface.slots` and `surface.reservation` in their own group, labelled as the whole surface's, and names the file.
  - A save of either key writes the surface root's `chantier.yaml` with the same reading, checks and writing as the project's file, including its `base_sha256` guard. The surface's writer publishes that file, which is already a published path.
  - A save appends its `config@1` line (key `surface.slots` or `surface.reservation`) to the saving project's journal, as other limits do, with the line `surface.slots <old> -> <new>: from the next take`. These lines also give the limit's history above.
  - A save that raises `surface.slots` frees slots: it makes the reservations and the `surface-slot@1` line as described above.

## What changes, file by file

Paths are under `skills/chantier/scripts/cli/src/chantier/`, except the repository-level files named as such.

**Configuration**

- `config/chantier.defaults.yml` (repository root): `surface: reservation: 3m` with a comment, and no `slots`.
- `playbook/config.py`: the top-level key `surface` in `_KEYED` and in the unknown-key message.
- A new `playbook/surface_check.py`: the two keys' checks, their refusal outside the surface layer, and the "lacks `surface.reservation`" line for `defaults_check`.
- `playbook/layers.py` or `playbook/limits.py`: a reader `surface_limits(repo)`. It reads `surface.slots` from the surface layer only, and `surface.reservation` from the surface layer, else the defaults. `LIMIT_KEYS` stays the project's four, and the board's view lists the surface keys apart.

**The count and the check**

- `core/surface_batches.py`: `other_batches` stays. Its per-project reading (no lock, no git) is shared with the new modules.
- A new `core/surface_slots.py`: the surface's count, the ranking, the reservations, the sentence and the surface lock.
- A new `core/slot_series.py`: a batch's held count over time.
- `rails.py` and `commands/take_checks.py`: the surface check.
- `commands/orders.py`: the check for `order qa`.
- `commands/driver.py`: `take` holds the surface lock around its check and its record, and its line adds the surface's figure.
- `commands/opening.py`: the `open` event records `slots`.
- `lifecycle/session.RenderedBatch.after_save`, or the layer above it that sees the record before and after a change: when `held` fell and a limit is set, it makes the reservation and appends the wake line. A failure there warns on stderr and never undoes the saved change, as `after_save` already does.

**The words and the board**

- `status/due.py`, `commands/next_advice.py`, `commands/batch_status.py`, `status/views.py`, `board/state.py`, `board/crs.py`: the sentence and the figures.
- `board/times.py`: `timeline` returns `slots`.
- `hub/schemas.py` and `hub/schemas.json`: the published type `surface-slot@1`, which wakes.
- `hub/watch_lines.py`: `FOREMAN_TYPES` gains `surface-slot@1`.
- `board/config_api.py` and `playbook/edit*.py`: the surface keys and their file.
- Web client: the files named in "The board".

**Cards and docs**

- `skills/chantier/references/concepts.md`: slots.
- `references/topics/config.md`: the `surface` key.
- `references/topics/watcher-events.md`: the new line.
- `references/topics/batch-plan-show.md`: P14 next to the surface's figure.
- `docs/planning-folder.md`: the journal type table and its writers.
- `docs/server-api.md`: `slots.surface`, `slots.reason`, `held_back`, `timeline.slots`, and the configuration's surface keys.
- `docs/web-board.md`.

**`AGENTS.md` (the project's rules, which list what chantier writes and reads)**

- The surface root's `chantier.yaml`, written by the board's Configuration page for its `surface` key.
- `chantier/surface-slots.json` (live reservations, never published) and its lock `chantier/surface-slots.lock`, in the git folder.
- A CLI command appending one `surface-slot@1` line to another project's journal of the same surface, through the one append function.
- The Foreman's watcher reading `surface-slot@1`.
- The forge hub gets no new duty (Q10).

## Host and default matrix

No host dependency. The configured value against the planning layout:

| Cell | Expected |
| --- | --- |
| external surface, `surface.slots` not set (shipped default) | no surface check, no figure, no line, `timeline.slots.surface` null; the behaviour of today |
| external surface, `surface.slots: 6`, `surface.reservation` not set | cap of 6; reservations of 3 minutes, from the shipped default |
| external surface, `surface.slots: 6`, `surface.reservation: 5m` | cap of 6; reservations of 5 minutes |
| key set in a project's `chantier.yaml` (surface project folder or repository) | refused as a configuration problem naming the surface's file |
| in-project planning (no surface) | key refused in the repository's file; never a cap; `surface` null |

## Out of scope

- Stopping or interrupting any process when the limit is lowered (Q6).
- A per-CR exception or an exempt kind (Q9).
- Counting the stack driver or a Driver's sub-agents (Q1).
- A wake or a new reservation when a reservation lapses, and any new duty for the forge hub (Q10).
- Drawing the Timeline's slot lines, their looks, legend and words: CR 638's web client part. This CR serves their data only.
- A Timeline for closed batches. Another project's batch that closed keeps no events, so its slots are not counted in `surface.used` once it is closed.
- Batches of the surface run on another machine: their held slots count only as far as this clone's `batch.json` and `events.jsonl` hold them, and reservations live in this clone's git folder.
- A limit edited by hand in the file: its history starts at the board's next save. Until then the open last stretch shows the current value.
- A `chantier models set`-like command for the surface keys: the answers name the file and the board only.

## Evidence

- `just check` on the three systems through the PR's CI.
- The long gate `scenario`, since the CLI and the cards change, with the Windows run as the project's rules say.
- Tests: in-process, parametrized and few. `tests/` is `skills/chantier/scripts/cli/tests/`.
  - **`test_rail_refusals.py`**, on a prepared surface with two projects' batches:
    - limit not set: the take passes;
    - surface full: the "surface full" text, whole;
    - after a lowered limit: the "above its limit" text, and no CR changed;
    - a live reservation for the other project: the "reserved" text naming it and its time;
    - that reservation lapsed: the take passes, with no line written and no new reservation (Q10);
    - the reserved project's own take: it passes and uses up the reservation;
    - `order qa` and a release's take: refused like a CR (Q9);
    - `take --note "resume: ..."` of a working CR: not checked;
    - `access claim`: the same text as the refusal.
  - **The ranking.** A project with 1 of 4 held comes before one with 3 of 4. On equal ratios, the project with the older last `take` comes first (Q11). A project with no CR ready, or with its own slots full, is passed over.
  - **The wake.** A hand-back in project A, with project B entitled, appends exactly one `surface-slot@1` line to B's journal and none to A's. A hand-back where A is entitled appends none.
  - **`test_limits.py`.**
    - The keys' checks: a whole number of 1 or more, a duration of one minute or more, an unknown sub-key.
    - The refusal in a project layer and in-project.
    - One check reads the shipped `config/chantier.defaults.yml` at the head under test: `surface.reservation` is set there and `surface.slots` is not.
  - **`test_board_config.py`.** A save of `surface.slots` writes the surface root's file, not the project's, and appends its `config@1` line. A raise, with an entitled project waiting, appends its `surface-slot@1` line.
  - **`test_watch_foreman.py`** (a `surface-slot@1` line wakes the Foreman's watcher) and **`test_event_types.py`** (the type's schema in `schemas.json`).
  - **`test_board_times.py`.** Parametrized cases, each checking the whole `project` and `surface` lists:
    - the `project` cases of CR 638's Evidence item 1: takes and hand-backs, a reclaim, hold, park and cancel, `order drop`, a QA order, `order slots` down to under what is used and to 0, the three opening totals;
    - two projects whose stretches overlap: `used` and `others` summed;
    - the surface full while the project has a free slot: `capped` true and `held_back` true on the same cut moments;
    - the surface full while the project's own slots are full too: `capped` false;
    - the limit changed by two `config@1` lines: the `old` before the first line, then each `new`;
    - no limit at any moment: `surface` null;
    - the open last stretch equal to the board's `slots` and the current limit.
  - **One in-process run through the CLI.** Open, two takes, a hand-back, then `order slots`. The `open` event holds `slots`, and the last `project` stretch equals `slots.taken` and `slots.total`.
  - **One sentence everywhere.** `status`, `next --epoch` and `board.get` give the same sentence for one prepared state, compared as text.
- Screenshots of the batch head, the home card and the Configuration page, before and after, following `.agents/guidelines/screenshots.guidelines.md`, with no username or home folder.
- `just mod` is not needed: `hooks/` and `types/` do not change.
