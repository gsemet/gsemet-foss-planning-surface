# Web Triage: grill as a mark, current and next batch, paused banner

## Goal

On the web board's Triage page, the lane "Running batch" shows CRs that are not in the batch. The user met it on "Validate and integrate PR 706", still in the Inbox and in grill, drawn inside the paused batch-15. The Batch page of that same batch does not explain why nothing happens.

After this change:

- a card is drawn where its folder is, and nowhere else;
- "in grill" is a coloured dot on the card, not a place;
- the last column holds **Current batch** (CRs of the open batch) over **Next batch** (`3-ready`);
- any CR of the Inbox or the backlog can be marked for the open batch, however far its grill is, from the board and from the CLI;
- a paused batch says so at the top of the Batch page, with the CRs that wait for the user.

## Decisions

| Source | Decision |
| --- | --- |
| Q1, replaced by Q2 | No "Grill" zone. A CR in grill only carries a coloured mark, wherever it is. |
| Q2 | A card shows only according to its folder: "Current batch" holds only CRs of `4-batch/`, "Next batch" holds `3-ready`. |
| Q3 | Mark: option 1a, a coloured round dot in the card's top row, its label in the tooltip and in the grey line. |
| Q3 | Last column: option 2a, two renamed zones. A CR marked for the open batch but not ordered stays in its own column, with a chip "→ batch-N". |
| Q3 | Paused batch: option 3b, a banner "batch-N is paused" that says no CR is ready and, when CRs wait for the user, names them and why. |
| Q4 | A drop on "Current batch" only marks the CR, as today. The card stays in its column and the Chief of Staff runs `order add`. Moving the CR into `1-pending` from the board was declined. Who may be marked: replaced by Q7.3. |
| Q5 | Option 4c: "Current batch" shows cards for the `1-pending` CRs only; its grey sub-line says how many CRs are marked and wait for the order. Small statistics below the cards. |
| Q6 | Four counters in very small type: in development (`2-actives`), finished (`3-done` and merged), blocked, waiting for the user. |
| Q7.1 | "Waiting for you", in the banner and the fourth counter: only CRs with an open `answer` or `approval` wait. A blocked CR with no such wait is not named in the banner; it stays in the "blocked" counter. |
| Q7.2 | The banner drops "No CR is ready" when a CR is ready to merge or pending, or when every CR has ended. It then says only "batch-N is paused", plus the CRs that wait for the user. |
| Q7.3, replaces part of Q4 | The refusal "the grill is not finished" is lifted, in the server and in the CLI's marking. A CR may be marked whatever its grill state. The Chief of Staff runs `order add` only once the specification is final. |
| Q7.4 | Automatable is violet. The dot comes after the priority chip. The legend and the column counts use the same dot. |
| Q7.5 | A marked card loses "waiting for its spec" and "spec written: joins soon". The chip and the grill dot replace them. |
| Default | No open batch: the lane stays greyed, "no running batch", as today. |
| Default | The banner shows only while the batch is paused; a running or closed batch has none. |
| Default | Every new string is an i18n key in every language file; `DESIGN.md` is updated. |
| Destination | The running batch, batch-36. |

The picks come from `work/prototype-triage.html` in this folder. It shows the look; this text wins where they differ.

## What changes

In sections 1 to 5, paths are under `skills/chantier/scripts/cli/src/chantier/clients/web/`. Read `DESIGN.md` there first and keep it true.

### 1. The grill dot on a Triage card

Every post-it carries a plain round dot of about 9px in its top row:

| Stage (`stageOf`, `js/model/grill.js`) | Colour |
| --- | --- |
| raw | grey, `--grey` |
| in grill (a CR being specified included) | amber, `--amber` |
| specified | green, `--green` |
| automatable | violet, `--violet` (blue already means "working") |

- The dot comes right after the priority chip, which stays first as `DESIGN.md` requires.
- The tooltip stays the existing `postit.<stage>` text. The stage word ("in grill") stays in the card's grey text, as today, so the colour never carries the meaning alone. The dot is hidden from screen readers.
- The legend above the columns and the counts in the column heads use the same dot. Today their specified and automatable marks have no colour: `mark()` in `js/triage/postit.js` writes the classes `spec` and `auto`, while `css/views/triage.css` styles `.gs.specified` and `.gs.automatable`. The class names and the sheet must agree, and rules left without a user go.

### 2. A marked CR stays in its column

- A CR marked for the open batch (`running_batch` on its item) is drawn in the Inbox or in its priority row, and counts there.
- Its top row carries a chip "→ batch-N", N being the batch named by `running_batch`. The look is `--accent-tint` fill, `--accent` text and an `--accent-line` border. The chip is a variant in `css/components/chip.css`, with a tooltip saying that the CR joins this batch once the Chief of Staff orders it.
- The words "waiting for its spec" and "spec written: joins soon" leave the card: the chip and the grill dot (with its stage word, as on any card) replace them. Their keys `triage.state_specifying` and `triage.state_written`, and `markedWord`, are removed if nothing uses them.
- In `js/model/triage.js`, `shownIn` no longer drops marked items and `columnOf` returns the folder's column. `runningItems` serves only to count the marked CRs.

What a drop writes. Only the first row changes (section 6); the others must write exactly what they write today:

| Dropped | On | Result |
| --- | --- | --- |
| an unmarked CR of the Inbox or a priority row, at any grill stage | "Current batch" | marked; the folder does not move |
| a CR of `3-ready` | "Current batch" | a journal line only; the Chief of Staff's `order add` joins it |
| a marked CR, or a group whose first CR is marked | its own column | sent; the server clears the mark |
| a marked CR | "Current batch", for the same batch | nothing is written |
| an unmarked CR | its own column | nothing is written |
| any CR | another column | moved; the server clears a mark |

`columnOf` is what decides this today, in `js/triage/move.js` (`moveTo`) and `js/triage/groups.js` (`moveWhole`). Both need one shared rule that also looks at the mark. `js/triage/fold.js` and `js/triage/selection.js` use `columnOf` too: a marked CR in a row that is folded now leaves the selection, like any other. Comments that say a marked CR is drawn in the running batch are corrected.

### 3. The last column

Both lanes stay in `js/triage/columns.js`, always drawn, each half of the column and scrolling in itself.

**Current batch** (was "Running batch"; French "Batch actuel"):

- Cards: the open batch's CRs whose `stage` is `1-pending`, and no other, drawn as the plain cards of today: CR number, title, "waiting for a slot", neither draggable nor selectable. The head's count is the number of these cards. It has no grill counts.
- Sub-line: the batch, its state, then how many CRs are marked and not ordered yet:
  - "batch-36 · running · 2 marked, waiting for order";
  - with none marked, "batch-36 · running";
  - with no CR at all in the batch's three folders and none marked, "batch-15 · paused · no CR in it".
- The number marked covers the whole backlog: a label filter does not change it.
- Below the cards, one line of statistics in the smallest type token (`--text-badge`), in grey, wrapping on a narrow lane: "3 in development · 5 finished · 1 blocked · 2 waiting for you". The four are always shown, zeros included:
  - in development: CRs whose `stage` is `2-actives`;
  - finished: CRs whose `stage` is `3-done`, which holds the merged and the done ones. A cancelled CR is in none of the folders and is not counted;
  - blocked: CRs in state `blocked`;
  - waiting for you: see section 5.
- The counters overlap: a blocked CR is also in `2-actives`. They are not meant to add up.
- The lane stays a drop target. With no open batch it is greyed, reads "no running batch", has no cards and no statistics, and a drop goes to `3-ready`.

**Next batch**: unchanged. It holds `3-ready`, with its sub-line, counts, foot and button.

The internal drop target keeps its name, `running-batch`: it belongs to the published API and the journal.

### 4. The paused banner on the Batch page

In `js/views/batch.js`, when the live batch's state is `paused`, a banner stands under the four figures and above the tabs, on every tab:

- in bold, "batch-15 is paused";
- then the text of this table. "Ready or ended" means that a CR of the batch is ready to merge (`toReview`) or pending (`stage` is `1-pending`), or that the batch has held CRs and none is open any more.

| | No CR waits for the user | CRs wait for the user |
| --- | --- | --- |
| Otherwise | "No CR is ready for now." | "No CR is ready. 2 CRs wait for you: CR-702 (approval), CR-703 (answer)." |
| Ready or ended | nothing more | "2 CRs wait for you: CR-702 (approval), CR-703 (answer)." |

- The singular form is "1 CR waits for you". A CR with two reasons is named once, with both.
- Look: `--state-waits-tint` fill, `--warn-ink` text, a hairline border, the prototype's 10px radius, all from existing tokens. It is markup with `role="status"`, has no button and cannot be dismissed. All its text wraps on a phone.
- On the Kanban, Timeline and Gantt tabs the page fills the window (`.batch.fill`). The banner takes its own height and the view keeps the rest, with no second page scroll.
- A running batch, a closed batch's record and a project with no batch have no banner.
- A batch opened with no CR yet (`noCrYet`) shows the banner too, with "No CR is ready for now.", above its existing line "Paused, no CR yet: order add joins one.", which stays.

### 5. One rule for "waiting for you"

The banner's names and the fourth counter come from one function in `js/model/semantics.js`, so they always agree. It returns the open CRs of the batch that have an open wait of type `answer` or `approval` (`open_waits`), with the existing words `wait.answer` and `wait.approval` as reasons. A blocked CR with no such wait is not in it: only the "blocked" counter shows it.

The existing `waitingForYou`, which counts the blocked CRs for the Home page, keeps its result. The new function has a name that cannot be confused with it.

### 6. Marking a CR at any grill stage: server and CLI

Today a CR is marked only once `work/specifying` or `03-change-spec.md` exists. This condition goes in both places. Paths here are under `skills/chantier/scripts/cli/src/chantier/`.

- **`board/write_api.py`**, `_to_running`: the check of `running_batch.grilled` and its refusal "the grill is not finished: finish it, then drop it here again" are removed. In a drop of several CRs or of a group, every member of the Inbox or the backlog is marked.
- **`lifecycle/running_batch.py`**, `mark_running_batch` (`triage <folder> --running-batch`): the refusal "is not grilled: grill it first" is removed, and `grilled()` with it, since nothing else calls it. The function's docstring follows.
- **`declare/intake.py`**: the help of `triage` and of `--running-batch` no longer says "a grilled" CR. The flag's help says that the CR can be at any stage of its grill, and still that it moves nothing and joins by `order add` once its specification is final.

What stays:

- The other refusals: a CR in `3-ready`, a path that is not an Inbox or backlog CR, no open batch, and an item on which a board Griller's run is working.
- The mark file, the `board@1` line (action `running-batch`) and its sentence, the `running_batch` field, and how a mark is cleared.
- A mark does not finish a grill and starts nothing. `order add` still refuses an Inbox or backlog CR with no specification, and the Chief of Staff runs it only once the specification is final. The cards already say so (`skills/chantier/references/topics/watcher-board.md` and `where-cr-goes.md`), so no card changes.
- `status` already names a marked CR that has no specification, as "(no specification)" on its `running batch:` line.

### 7. Words, contract and docs

Client files are under the web client's folder; `docs/`, `README.md` and `scenario/` are at the repository's root.

- **`js/i18n/en-write.js`, `fr-write.js`, `en-batch.js`, `fr-batch.js`**: the renamed lane, the sub-lines, the chip's tooltip, the statistics and the banner, with singular forms through `tn()`. The same keys in both languages.
- **`DESIGN.md`**: the "One card, one column, one chip" entry and "The last column of Triage" (the lane's name, what it holds, marked CRs in their own column, the state words, the statistics), the dot and the destination chip, "A batch with no CR yet" (the banner) and the banner itself.
- **`docs/web-board.md`**: the Triage bullets that describe "Running batch", the words "a CR whose grill is not finished is refused", which go, and the Batch page's paused banner.
- **`docs/server-api.md`**: the `backlog.move` row says that a CR is marked at any stage of its grill.
- **`scenario/README.md`**: the paragraph on the board's running-batch lane (see the evidence).
- **`README.md`**, "Running batch or next batch": its last sentence quotes the column's names, and the running-batch bullet says that a CR can be marked before its specification is started. The section's title and the term "running batch" stay: they are chantier's word for the batch, used by the CLI and the cards.
- The images of `docs/web-board/` that show Triage are retaken with `just docs-screenshots`; unrelated images that differ by a few pixels are not committed.

## Out of scope

- Any other change to the server, its API, the journal or the CLI than section 6, and any change to the cards. The page already receives every field used here: `running_batch`, `stage`, `state`, `open_waits`.
- What `order add` accepts, and ordering a CR into the batch from the board.
- The Home page, the Inbox page, `chantier live`, `status` and the STATUS files.
- The other options of the prototype (1b, 1c, 2b, 3a, 3c, 4a, 4b), and the line "active CRs: see the Batch view" drawn in 4c: the statistics take its place.

## Overlap with other CRs

These files are shared with the other web CRs: `js/triage/columns.js`, `js/model/triage.js`, `js/i18n/*`, `DESIGN.md`. A conflict there is expected and is not a dependency.

- **CR-634** (narrow screens), merged: build on its page-width rules, not on window widths.
- **CR-635** (link colours) and **CR-636** (READY TO CLOSE stamp on the Costs receipt), in progress in batch-36. CR-636 also speaks of a paused batch whose CRs have all ended, on another page; the banner does not repeat its message.
- **CR-637** (renames the server and its clients), queued in batch-36: it touches `docs/web-board.md`, `docs/server-api.md`, `README.md`, `DESIGN.md`, `scenario/README.md` and `scenario/run_scenario.py`.
- **CR-638** (project slots on the Timeline), queued in batch-36: it touches `DESIGN.md`, `docs/web-board.md`, `js/i18n/en-batch.js` and `fr-batch.js`.
- In the inbox: the collapsible sidebar, the Kanban's PR panel, the times of closed batches.

## Evidence

1. **The model and the markup**, in a test that renders the shipped modules under Node, as `skills/chantier/scripts/cli/tests/test_cost_shares_web.py` does with `web_cost_shares_render.mjs`. Parametrized and few. It reads the files at the head under test, never a copy:
   - a marked CR of the Inbox is drawn in the Inbox with "→ batch-N", and not in "Current batch";
   - each stage gives its own dot and keeps its stage word;
   - with CRs in the three batch folders, only the `1-pending` ones have a card, and the sub-line and the four counters are right, with a blocked CR counted twice;
   - an empty paused batch reads "no CR in it"; no open batch gives the greyed lane with no statistics;
   - whether the client sends each drop of the table in section 2, for a post-it and for a group;
   - the banner, the four cells of its table: no one waiting, one CR, two CRs for different reasons; a CR ready to merge, a pending CR, and every CR ended, each without "No CR is ready"; a batch with no CR yet; none for a running batch or a closed record;
   - a blocked CR with no `answer` or `approval` wait: in the "blocked" counter, not in the banner nor the fourth counter;
   - one case of the lane and one of the banner in French.
2. **The server's marking**, in `test_board_running_lane.py` (same tests folder). The `not-grilled` case leaves `test_a_drop_that_marks_nothing`. `test_a_drop_with_an_open_batch_writes_the_mark` gains two cases, a raw CR (neither answers nor specification) and one with answers only: the drop answers 200, writes the mark and one `board@1` line, and moves nothing. The other server cases are not edited. The last test, which reads the shipped files, follows the keys this CR removes.
3. **The CLI's marking**, in `test_running_batch.py`. The `ungrilled` case leaves `test_the_mark_is_refused_where_it_cannot_hold`, whose `ready` and `no-batch` cases stay. A CR with no specification is marked with exit code 0, `status` names it "(no specification)", and `order add` on it is still refused, with the mark kept.
4. **The scenario**: `scenario/run_scenario.py` asserts today that a grilled CR whose spec-writer has not started is refused with 409. That step now expects 200, the mark and an unmoved folder, then clears the mark so that the later steps see the state they see today. `scenario/README.md` says the same, and the test it names is `test_a_drop_with_an_open_batch_writes_the_mark`.
5. **`test_board_design.py`** and **`test_board_phone.py`** stay green: the tokens, the sheets' ownership and the last column's scrolling.
6. **In a real browser**, on a made-up planning folder with an open batch: dropping an Inbox CR that has answers and no specification on "Current batch" leaves its card in the Inbox with the chip and raises the marked count; dropping it back on the Inbox removes the chip.
7. **Before and after captures**, laptop and phone, of Triage and of the Batch page of a paused batch, the banner with and without CRs waiting, on a fill tab and on the Graph tab. They follow `.agents/guidelines/screenshots.guidelines.md`: made-up data, fixed clock, no username or home folder. If `docs/demo/` has no paused batch, use a temporary copy, not committed.
8. **The project's gates**: the PR's `check` jobs, and the long gate `scenario`, which applies because the CR changes the CLI and the scenario (in the pipeline on ubuntu, and locally on Windows as `AGENTS.md` says).
