# A held CR reads that its release does not wait for it, and the fix

## Goal

When a running release does not wait for a CR, the CR's reading says that fact and the way out,
instead of its opposite (release-waits-reading-Q1).

Seen in batch-33 on 2026-12-02. CR-549 was ready with its PR mergeable on the forge and read "PR in
draft ... do not merge: waits for CR-524", although CR-524 (the release) did not wait for CR-549.
"waits for CR-524" says the CR waits for the release; the fact is the reverse, and the reading names
no way out. It becomes `CR-524 does not wait for it: order after CR-524 --add CR-549`, the release's
own id and the exact command, in the `do not merge:` line and in the table label, so that one
`status` never shows "waits for" and "does not wait for" for one CR.

This is the second half of the CR `release-waits-edit` (what a release waits for is editable until it
acts). That CR makes the command the reading names work on a started release that has not acted; this
CR changes the words only, and nothing about the orders (release-waits-reading-Q2, Q3). The CR
follows `release-waits-edit` in the batch: its `order after <release> --add <cr>` on a started
release, and its predicate "the release has acted", are what the tests below rest on.

## What changes

All paths below are under `skills/chantier/scripts/cli/src/chantier/` unless they start with another
folder.

### 1. The reading of a CR a running release does not wait for (`stack_words.py`)

`stack_words.held_reason(d, c)` reads `core/releases.holding`: the running releases that do not wait
for the CR. Its logic does not change: it already follows each release's `after`, so a CR that the
release waits for is no longer held by it. A CR ready with its PR out of draft, read as held by the
release, reads "ready to merge" once `order after <release> --add <cr>` has run.

Only the text changes. For a CR that a running release does not wait for, `held_reason` returns, for
each such release, `<release> does not wait for it: order after <release> --add <cr>` (the release's
own id, the exact command, the CR's own id), the releases joined by `; ` when several hold it. The
line of the CR then reads, in `status` and in `judge`:

`do not merge: CR-524 does not wait for it: order after CR-524 --add CR-549`

The reading names the command whatever the release did. For a release that has acted, the command is
refused by `release-waits-edit` with the act and the routes left, which is the answer the owner needs.

The other two readings of `held_reason` keep their words: `carries <release>'s changes` (a release
that left or was abandoned unmerged) and `held for its grant` (a release PR its grant keeps a draft).

### 2. The two sentences that read the text after "it" stay grammatical

The text is also read after "it" in two sentences: `stack_words.draft_clause` (`its PR <link> is a
draft on the forge; it <reading>`) and `commands/release_rail.refuse_held_draft` (`<cr>: it stays a
draft: it <reading>`). `stack_words.held_words` becomes the whole clause: it carries its own "it" for
the readings that need one (`it carries <release>'s changes`, `it is held for its grant`) and none
for the new reading. Both callers print `held_words(reason)` with no "it" of their own, so the two
sentences read:

- `its PR <link> is a draft on the forge; CR-524 does not wait for it: order after CR-524 --add CR-549`
- `CR-549: it stays a draft: CR-524 does not wait for it: order after CR-524 --add CR-549`

and, unchanged in their words, `its PR <link> is a draft on the forge; it carries CR-9's changes`,
`CR-9: it stays a draft: it is held for its grant`. The now line of a Driver (`commands/driver.py`,
`<cr> PR in draft: <clause>`) and `status/words.notify` read `draft_clause` and follow.

Everything else that prints `held_reason` follows with no other change: the `handed back:` line
(`status/ready_line.py`), the ask of `judge` (`status/judge_words.py`, `do not merge: <reading>`),
and the `held` field of `forge-stack show` (`commands/forge_stack.py`, now the new text; the readers
that take it as true or false only, `forge_stack_shared._held`, `mergeable`,
`stack_words._ready_word` and `_out_of_draft_word`, `status/release_due.py`, are not touched).

### 3. The table label of a held CR takes the same reading (`status/words.py`, `stack_words.draft_waits`)

Today a held CR's label in every table reads `🟤 PR in draft, waits for CR-524`, built by
`status/words.state_label` from `stack_words.draft_waits`, while its `do not merge:` line reads
section 1: one `status` would show "waits for" and "does not wait for" for the same CR. The label of a
held CR now reads the same words as its line, for each of the three readings:

- `🟤 PR in draft, CR-524 does not wait for it: order after CR-524 --add CR-549` (a running release
  that does not wait for it);
- `🟤 PR in draft, carries CR-9's changes` (a release that left or was abandoned unmerged);
- `🟤 PR in draft, held for its grant` (a release PR its grant keeps a draft).

The last two kept the words "waits for CR-9" and "waits for its grant" in the label until now, beside
a line that read otherwise. The label and the line now never differ, whichever reading a held CR has
(release-waits-reading-Q1: the reading and the label follow the fact).

The change, by file:

- `status/words.py`: `label` takes the reading as a clause of its own and prints
  `<icon> <state>, <reading>` (the reading, not `waits for <reading>`); the existing
  `waiting` list keeps printing `<icon> <state>, waits for <ids>` for a queued CR and for a PR in
  draft that waits on a CR, a branch or its turn. `state_label` passes `held_reason(d, c)` as that
  clause when the word is `PR in draft` and a reading exists, and `draft_waits` as `waiting` for every
  other PR in draft, as today. A held CR with no PR reads `ready locally` and keeps its label.
- `stack_words.draft_waits`: loses its three first branches (`marked`, `holding`, `held_for_grant`),
  which the label no longer reads and which no other consumer reaches (the table below). It answers
  only what a PR in draft waits for besides a release's hold: the CR's id, the branch, or its own turn
  out of draft, and the text of an apart CR's hold (`order hold`, a park), which is another hold than a
  release's and keeps its place there. Its docstring says so. The imports `marked` and `holding` stay
  for `held_reason`.
- `stack_words.do_not_merge` and `status/judge_words.py`: no change of code. Both read `held_reason`
  first, so `draft_waits` reaches them only for a CR with no reading.

Every consumer of `draft_waits` and of the old wording, checked:

| Consumer | What it does with it | Change |
|---|---|---|
| `status/words.py` `state_label` | the label of every table | this section |
| `board/crs.py`, `status/views.py` (two rows) | copy `state_label` into `label` of STATUS.json and the board's rows | follows `state_label` |
| `status/markdown.py` | prints the label as the text of a link in `STATUS.md` | none: the new texts hold no `[`, `]` or `\|` |
| `hooks/register.tsx` (`stateCell`, line 200) | the pane shows `label` as it is, dropping one repeated word (`(\p{L}+) \1`, case-folded) | none to the code; the new texts hold no repeated word; a fixture with the new label joins its test (below) |
| the web board and `chantier live` | read `readiness`, never `label` | none |
| `status/judge_words.py` | `draft_waits` after `held_reason` is empty | none |
| `stack_words.do_not_merge` | `held_reason` first | none |
| `stack_words.draft_clause`, `commands/release_rail.refuse_held_draft` | `held_words` | section 2 |
| `commands/driver.py` (the now line), `status/words.py` `notify` | `draft_clause` | follows section 2 |
| `tests/test_stack_base.py`, `tests/test_stack_hold.py` | call `draft_waits` for CRs with no release's hold | none |
| `scenario/run_scenario.py` | `drawn` compares the label in the STATUS files; two checks quote the old reading | Evidence |

### 4. Cards, docs and scenario text that quote the old reading

The contract lives in the cards: each place that quotes the old reading quotes the new one, and each
place that says a release's waits change "until it starts" says "until it acts" (the words of
`release-waits-edit`: a PR, a pushed branch, an approval, the procedure word, a `go`, a published
release or a merged release PR). The way to put a ready CR before a release that has not acted is the
command the reading names, run by the Chief of Staff on the user's word.

- `skills/chantier/references/topics/release-chief-p2.md` (the end of the bullet on the release PR):
  quotes the reading `do not merge: waits for <release>`; it quotes the new one. The sentence "While it
  is started and not finished, a ready CR it does not wait for is not to be merged" stays verbatim:
  `docs/protective-rules.md` row R1 quotes it.
- `skills/chantier/references/topics/merge-words-p1.md` (the line that lists the readings): `do not
  merge: <release> does not wait for it: order after <release> --add <cr>`, `carries <release>'s
  changes` and `held for its grant`, each said as it reads. `merge-words-p2.md` (the `handed back:`
  line): "its `do not merge: waits for` text" becomes its `do not merge:` text.
- `skills/chantier/references/topics/refusals-to-say-p1.md` (B): a started release that has not
  acted takes the CR with `order after <release> --add <cr>`, the way to merge it before the release,
  and the reading is quoted anew; a release that has acted keeps today's ways (add it and give the
  word again, keep it for the next batch, `order add --release`).
- `skills/chantier/references/concepts.md`: the **PR in draft** paragraph, which quotes `do not
  merge: waits for <release>`, and the release CR paragraph ("`order after` changes a release's waits
  until it starts" becomes "until it acts").
- `skills/chantier/references/status-layout.md` (a PR in draft "says what it waits for (and "do not
  merge")"): a held one says why it is held, as its line does.
- `skills/chantier/references/topics/chain.md` (the bullet on a release's waits),
  `skills/chantier/references/topics/release-chief-p1.md` (the bullet "Prepare it as any CR") and
  `skills/chantier/references/topics/order-verbs-p1.md` (`order after`): "until the release starts" /
  "a release not started" becomes "until it acts" / "a release that has not acted".
- `declare/opening.py` (the `--release` help: "`order after` changes it until it starts"): "until it
  acts".
- `docs/boards.md` (the table labels: `🟤 PR in draft, waits for …`): `🟤 PR in draft, <what it waits
  for, or why it is held>`.
- `docs/use-cases-foreman.md` (the release that waits for every other CR: "you can change that until
  it starts"): "until it acts".
- `scenario/README.md` (two places, lines about releases: "`order after` changes them before a start
  only" and the line that quotes `do not merge: waits for <release>`): "before it acts", and the new
  reading.

Not changed: `docs/protective-rules.md` (R1 quotes a sentence that stays; the rule that a release
stays above the CRs it waits for is untouched), `topics/stack-joins.md` ("waiting for a running
release" describes the case in words and quotes no reading), the other cards that name `do not
merge:` with no reading after it. The cards keep within their byte tests
(`skills/chantier/scripts/cli/tests/test_brief_bytes.py`).

### 5. The pane: `stateCell` and its fixture

`hooks/register.tsx` `stateCell` draws `label` as the CLI gives it, dropping one repeated word, so it
needs no code change: the new texts hold no repeated word. `hooks/register.test.tsx`, the test "the
board shows each label the CLI draws unchanged, one icon per state", gains one label with the new
reading (`🟤 PR in draft, CR-1 does not wait for it: order after CR-1 --add CR-2`), so the pane's
repeated-word rule is checked on the exact text (release-waits-reading-Q2). A change to `hooks/` runs
`just mod` before the PR (AGENTS.md).

The pane draws `label`, so the PR's Deliverables carry one screenshot of the pane from a real Claude
Code session running the PR's head, captioned with the head's seven-character SHA, of a PR in draft
held by a running release. When the Driver has none, the PR's Known gaps names it ("no screenshot of
the pane from a real session") so that the ready line quotes it, and the Chief of Staff asks the owner
for one at the ready line (release-waits-reading-Q4, AGENTS.md).

## Decisions of `02-answers.md`

- **Q1, what is wanted.** Sections 1 to 3: the reading and the table label follow the fact, with the
  release's own id and the exact command; the design is that of the first specification of
  `release-waits-edit`, taken in whole, with its consumers (section 3's table), its cards (section 4)
  and its tests (Evidence).
- **Q2, scope.** Sections 1 to 5: the wording of `held_reason`, `draft_waits`, `state_label` and their
  consumers, the cards, docs and scenario text that quote it, the pane's `stateCell` and its fixture.
  Nothing about the orders.
- **Q3, order.** After `release-waits-edit` in the batch: the command the reading names works on a
  started release once that CR has landed, and the tests that run it (Evidence) start from its
  behaviour.
- **Q4, the pane's screenshot.** Section 5: the Known gaps names "no screenshot of the pane from a
  real session" unless the Driver has one; the Chief of Staff asks the owner for one at the ready
  line.

## Known gaps

- The reading names `order after <release> --add <cr>` for a release that has acted too; there the
  command is refused with the act and the routes left (`release-waits-edit`). It can also be refused
  for a CR the release cannot wait for alone (a CR that depends on one the release does not wait for),
  whose refusal names the CR it depends on. The reading is a pointer to the command, not a promise
  that it is accepted.
- With several running releases that do not wait for the CR, the reading names one command for each;
  the commands of the later releases may be refused by the rule that a later release cannot be added.
  The owner reads the refusal.
- No screenshot of the pane from a real session, unless the Driver supplies one (section 5).

## Out of scope

- The orders: `order after`, `order hold`, `order add`, `order drop`, `order abandon`, and what a
  release does once it acts. All of that is `release-waits-edit`.
- The logic of `held_reason` and `holding`, the rails that refuse a merge or a `stack --out-of-draft`
  of a held CR, and the web board's and `live`'s reading of a CR (they read `readiness`).
- The label of a PR in draft that no release holds (a PR waiting on the CR under it, on a branch, on
  its turn, or on an apart CR's hold): it keeps its words, `waits for <what>`.
- A new command, flag or event; no forge call, no git command, no message to a Driver.

## Evidence

- Tests (`skills/chantier/scripts/cli/tests`, few, parametrized, in-process):
  - `test_releases_several.py`, the reading tests that quote `do not merge: waits for {first}`
    (`test_a_cr_added_after_a_release_started_is_the_later_ones_and_waits_to_be_merged`, lines 38 and
    40 in `status` and `judge`; `test_a_cr_taken_out_of_a_running_releases_waits_reads_draft_and_do_not_merge`,
    lines 149 and 152) are rewritten: before the edit, `do not merge: <release> does not wait for it:
    order after <release> --add <cr>`; after `order after <release> --add <cr>` (a started release,
    as `release-waits-edit` makes it accepted), no `do not merge` and the word "ready to merge"; with
    two running releases that do not wait for the CR, the two parts joined by `; `; with a release
    that has acted (a `go` event on it), the same reading.
  - `test_release_order.py::test_out_of_draft_refuses_a_cr_a_running_release_does_not_wait_for`
    reads `{c}: it stays a draft: {rel} does not wait for it: order after {rel} --add {c}`; the
    `carries` and `held for its grant` refusals read as today (`test_release_carries.py`,
    `test_release_forge.py`, unchanged: `it carries …`, `it is held for its grant`).
  - The label: one parametrized test over the three readings (a running release that does not wait for
    the CR, a release that left with its changes carried, a release PR kept a draft by its grant). For
    each, `state_label`, the CR's row in the batch's `STATUS.json` and `STATUS.md`, the CR's own
    STATUS pair, and the `handed back:` line read the same reading (`🟤 PR in draft, <reading>` and
    `do not merge: <reading>`), and none of them reads `waits for`. A CR whose PR waits on the CR under
    it, on a branch, on its turn, or on an apart CR's hold still reads `waits for …`
    (`test_stack_base.py`, `test_stack_hold.py`, unchanged: `draft_waits` is called in them only for CRs
    with no release's hold).
  - `forge-stack show`: the `held` field of a CR a running release does not wait for carries the new
    text; an existing test that reads the old text of that field is updated.
  - The shipped cards, `docs/` and `scenario/README.md` quote the old reading nowhere: one check
    reads those files at the head under test, not a copy, and finds no `do not merge: waits for` and
    no `until it starts` about a release's waits.
  - `hooks/register.test.tsx`: the test "the board shows each label the CLI draws unchanged" gains the
    label `🟤 PR in draft, CR-1 does not wait for it: order after CR-1 --add CR-2` (section 5); `just
    mod` runs before the PR (a change to `hooks/`).
  - The tests that run `order after <release> --add <cr>` on a started release rest on
    `release-waits-edit` being in the batch's base (release-waits-reading-Q3).
- Scenario (`scenario/run_scenario.py`): the check near "ready while the release runs, it is not to
  be merged" (line 9905) quotes `do not merge: {rel} does not wait for it: order after {rel} --add {x}`
  in the `handed back:` line, and also checks that the CR's label in the batch's STATUS files reads
  `PR in draft, {rel} does not wait for it: order after {rel} --add {x}` and that neither the line nor
  the label reads `waits for`. The check "a CR the running release does not wait for stays a draft"
  (line 10355) reads `{one} does not wait for it: order after {one} --add {b}` in the refusal instead
  of `waits for {one}`. The checks of PRs waiting on the CR under them (`PR in draft, waits for {a}`,
  line 11022) stay as they are. `scenario/README.md` follows (section 4). `drawn` keeps comparing the
  label across the STATUS files.
- The pane: the screenshot of section 5, or its Known gap.
- `just check` on Linux, macOS and Windows; `just mod` (a change to `hooks/`); `just eval-dry-run` (a
  change under the CLI's `src/`); the pipeline's `just scenario (ubuntu-latest)` green at the PR's
  head, and the long gate `scenario` run locally on Windows before the PR is called ready to merge.

## Questions for the Chief of Staff

None. The answers settle what is wanted, the scope, the order and the screenshot; the design is that
of the first specification of `release-waits-edit`, taken in whole.
