# Web Triage: grill as a mark, current and next batch, paused banner

## Goal

On the web board's Triage page, the lane "Running batch" shows CRs that are not in the batch. The user met it on "Validate and integrate PR 706", still in the Inbox and in grill, drawn inside the paused batch-15. The Batch page of that same batch does not explain why nothing happens.

After this change:

- a card is drawn where its folder is, and nowhere else;
- "in grill" is a coloured dot on the card, not a place;
- the last column holds **Current batch** (CRs of the open batch) over **Next batch** (`3-ready`);
- a paused batch says so at the top of the Batch page, with the CRs that wait for the user.

Where a point below carries "(question N)", the answers leave it open. The text states the recommended reading, and the question at the end decides it.

## Decisions

| Source | Decision |
| --- | --- |
| Q1, replaced by Q2 | No "Grill" zone. A CR in grill only carries a coloured mark, wherever it is. |
| Q2 | A card shows only according to its folder: "Current batch" holds only CRs of `4-batch/`, "Next batch" holds `3-ready`. |
| Q3 | Mark: option 1a, a coloured round dot in the card's top row, its label in the tooltip and in the grey line. |
| Q3 | Last column: option 2a, two renamed zones. A CR marked for the open batch but not ordered stays in its own column, with a chip "→ batch-N". |
| Q3 | Paused batch: option 3b, a banner "batch-N is paused" that says no CR is ready and, when CRs wait for the user, names them and why. |
| Q4 | A drop on "Current batch" only marks the CR, as today. The card stays in its column and the Chief of Staff runs `order add`. Moving the CR into `1-pending` from the board was declined. |
| Q5 | Option 4c: "Current batch" shows cards for the `1-pending` CRs only; its grey sub-line says how many CRs are marked and wait for the order. Small statistics below the cards. |
| Q6 | Four counters in very small type: in development (`2-actives`), finished (`3-done` and merged), blocked, waiting for the user. |
| Default | No open batch: the lane stays greyed, "no running batch", as today. |
| Default | The banner shows only while the batch is paused; a running or closed batch has none. |
| Default | Every new string is an i18n key in every language file; `DESIGN.md` is updated. |
| Destination | The running batch, batch-36. |

The picks come from `work/prototype-triage.html` in this folder. It shows the look; this text wins where they differ.

## What changes

Paths are under `skills/chantier/scripts/cli/src/chantier/clients/web/` unless they say otherwise. Read `DESIGN.md` there first and keep it true.

### 1. The grill dot on a Triage card

Every post-it carries a plain round dot of about 9px in its top row:

| Stage (`stageOf`, `js/model/grill.js`) | Colour |
| --- | --- |
| raw | grey, `--grey` |
| in grill (a CR being specified included) | amber, `--amber` |
| specified | green, `--green` |
| automatable | violet, `--violet` (question 4) |

- The dot comes first in what follows the priority chip, which stays first as `DESIGN.md` requires (question 4).
- The tooltip stays the existing `postit.<stage>` text. The stage word ("in grill") stays in the card's grey text, as today, so the colour never carries the meaning alone. The dot is hidden from screen readers.
- The legend above the columns and the counts in the column heads use the same dot (question 4). Today their specified and automatable marks have no colour: `mark()` in `js/triage/postit.js` writes the classes `spec` and `auto`, while `css/views/triage.css` styles `.gs.specified` and `.gs.automatable`. The class names and the sheet must agree, and rules left without a user go.

### 2. A marked CR stays in its column

- A CR marked for the open batch (`running_batch` on its item) is drawn in the Inbox or in its priority row, and counts there.
- Its top row carries a chip "→ batch-N", N being the batch named by `running_batch`. The look is `--accent-tint` fill, `--accent` text and an `--accent-line` border. The chip is a variant in `css/components/chip.css`, with a tooltip saying that the CR joins this batch once the Chief of Staff orders it.
- The words "waiting for its spec" and "spec written: joins soon" leave the card: the dot, the stage word and the chip replace them (question 5). Their keys `triage.state_specifying` and `triage.state_written`, and `markedWord`, are removed if nothing uses them.
- In `js/model/triage.js`, `shownIn` no longer drops marked items and `columnOf` returns the folder's column. `runningItems` serves only to count the marked CRs.

A drop must write exactly what it writes today:

| Dropped | On | Result |
| --- | --- | --- |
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
- then one of:
  - "No CR is ready for now.";
  - "No CR is ready. 2 CRs wait for you: CR-702 (approval), CR-703 (answer)." The singular form is "1 CR waits for you". A CR with two reasons is named once, with both.

The banner always says that no CR is ready, as answered (question 2 asks about two cases where that is false).

- Look: `--state-waits-tint` fill, `--warn-ink` text, a hairline border, the prototype's 10px radius, all from existing tokens. It is markup with `role="status"`, has no button and cannot be dismissed. All its text wraps on a phone.
- On the Kanban, Timeline and Gantt tabs the page fills the window (`.batch.fill`). The banner takes its own height and the view keeps the rest, with no second page scroll.
- A running batch, a closed batch's record and a project with no batch have no banner.
- A batch opened with no CR yet (`noCrYet`) shows the banner too, above its existing line "Paused, no CR yet: order add joins one.", which stays.

### 5. One rule for "waiting for you"

The banner's names and the fourth counter come from one function in `js/model/semantics.js`, so they always agree. It returns the open CRs of the batch that have an open wait of type `answer` or `approval` (`open_waits`), with the existing words `wait.answer` and `wait.approval` as reasons (question 1).

The existing `waitingForYou`, which counts the blocked CRs for the Home page, keeps its result. The new function has a name that cannot be confused with it.

### 6. Words, contract and docs

- **`js/i18n/en-write.js`, `fr-write.js`, `en-batch.js`, `fr-batch.js`**: the renamed lane, the sub-lines, the chip's tooltip, the statistics and the banner, with singular forms through `tn()`. The same keys in both languages.
- **`DESIGN.md`**: the "One card, one column, one chip" entry and "The last column of Triage" (the lane's name, what it holds, marked CRs in their own column, the state words, the statistics), the dot and the destination chip, "A batch with no CR yet" (the banner) and the banner itself.
- **`docs/web-board.md`**, at the repository's root: the Triage bullets that describe "Running batch", and the Batch page's paused banner.
- **`README.md`**, "Running batch or next batch": its last sentence quotes the column's names. The section's title and the term "running batch" stay: they are chantier's word for the batch, used by the CLI and the cards.
- The images of `docs/web-board/` that show Triage are retaken with `just docs-screenshots`; unrelated images that differ by a few pixels are not committed.

## Out of scope

- The server, its API, the journal, the CLI and the cards. The page already receives every field used here: `running_batch`, `stage`, `state`, `open_waits`.
- What a drop writes, and who may be marked (question 3).
- Ordering a CR into the batch from the board.
- The Home page, the Inbox page, `chantier live`, `status` and the STATUS files.
- The other options of the prototype (1b, 1c, 2b, 3a, 3c, 4a, 4b), and the line "active CRs: see the Batch view" drawn in 4c: the statistics take its place.

## Overlap with other CRs

These files are shared with the other web CRs: `js/triage/columns.js`, `js/model/triage.js`, `js/i18n/*`, `DESIGN.md`. A conflict there is expected and is not a dependency.

- **CR-634** (narrow screens), merged: build on its page-width rules, not on window widths.
- **CR-635** (link colours) and **CR-636** (READY TO CLOSE stamp on the Costs receipt), in progress in batch-36. CR-636 also speaks of a paused batch, on another page (question 2).
- **CR-637** (renames the server and its clients), queued in batch-36: it touches `docs/web-board.md` and `README.md`.
- In the inbox: the collapsible sidebar, the Kanban's PR panel, the times of closed batches.

## Evidence

1. **The model and the markup**, in a test that renders the shipped modules under Node, as `skills/chantier/scripts/cli/tests/test_cost_shares_web.py` does with `web_cost_shares_render.mjs`. Parametrized and few. It reads the files at the head under test, never a copy:
   - a marked CR of the Inbox is drawn in the Inbox with "→ batch-N", and not in "Current batch";
   - each stage gives its own dot and keeps its stage word;
   - with CRs in the three batch folders, only the `1-pending` ones have a card, and the sub-line and the four counters are right, with a blocked CR counted twice;
   - an empty paused batch reads "no CR in it"; no open batch gives the greyed lane with no statistics;
   - the four rows of the drop table in section 2, for a post-it and for a group;
   - the banner: paused with no one waiting, with one CR, with two CRs for different reasons, and with no CR yet; none for a running batch or a closed record;
   - one case of the lane and one of the banner in French.
2. **`tests/test_board_running_lane.py`** (same folder) stays green. Its server cases are not edited. Only its last test, which reads the shipped files' keys and names, follows the keys this CR removes.
3. **`tests/test_board_design.py`** and **`tests/test_board_phone.py`** stay green: the tokens, the sheets' ownership and the last column's scrolling.
4. **In a real browser**, on a made-up planning folder with an open batch: dropping an Inbox CR on "Current batch" leaves its card in the Inbox with the chip and raises the marked count; dropping it back on the Inbox removes the chip.
5. **Before and after captures**, laptop and phone, of Triage and of the Batch page of a paused batch, the banner with and without CRs waiting, on a fill tab and on the Graph tab. They follow `.agents/guidelines/screenshots.guidelines.md`: made-up data, fixed clock, no username or home folder. If `docs/demo/` has no paused batch, use a temporary copy, not committed.
6. **The project's gates**: the PR's `check` jobs, and the long gate `scenario`, which applies because the web client ships in the CLI's package.

## Questions for the Chief of Staff

1. **Who is "waiting for you"?** The answers name "approval, answer..." and do not close the list. The board has two rules today: Home counts the blocked CRs, and the Inbox page lists questions, approvals, PRs ready to merge and blocked CRs. Recommended, and written above: open `answer` and `approval` waits only, because blocked has its own counter and a PR ready to merge would contradict "No CR is ready". The cost is that a blocked CR with no such wait is not named in the banner.
2. **Does the banner say "No CR is ready" when that is false or beside the point?** Two cases: a CR of the paused batch is ready to merge or pending, and every CR of the batch has ended so only the close is left (CR-636's case). Written above: always, as answered. Recommended: drop the sentence in both cases and keep "batch-N is paused" with the CRs that wait for the user.
3. **May a CR with answers but no specification started be marked?** Q4 says a CR in grill may be marked, "as today". Today the server accepts it only once its specification is being written or exists, and otherwise refuses with "the grill is not finished". Both stages show as "in grill". Written above, and recommended: keep today's rule. Accepting any CR in grill would change the server and the CLI.
4. **Are these three details of the dot right?** The prototype draws automatable in blue and the dot before the priority chip, and it does not say whether the legend and the head counts change. Recommended, and written above: violet, the colour the board's sheet already gives automatable, since blue means "working"; the dot just after the chip, which `DESIGN.md` keeps first; and the same dot in the legend and the counts.
5. **Do the words "waiting for its spec" and "spec written: joins soon" go?** The prototype's marked card does not show them, and no answer says so. Recommended, and written above: they go.
