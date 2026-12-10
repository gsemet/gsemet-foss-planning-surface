# A total size test that keeps the cards from growing back

## Goal

The card cleanup (the Fable recheck of 2026-12-10, `intake/fable-recheck.md`, section 3, "CR C")
found that the help pages had grown back to their size before the cleanup: 353 206 bytes in
`references/topics` today, against 339 296 at v0.16.0, and no test holds a total. The only guard,
`test_every_topic_stays_within_its_figure`, holds one figure per topic, which each CR that grows a
page simply raises.

This CR replaces that guard with two totals: the bytes of `skills/chantier/references/topics/` and
the bytes of `skills/chantier/references/` as a whole. A CR that adds card text must either raise a
total in its own PR, where every reviewer sees it, or remove as much text elsewhere. It gains no
byte by itself: it keeps the gain of the cleanup CRs below it (`cards-hold-worker-pages`,
`cards-driver-path-page`, `cards-split-pr-template`, per `depends.json`) from being undone, as
happened after v0.16.0. It also removes the `review_by` mark, which no longer serves.

## Decisions (`02-answers.md`)

- cards-guard-Q1: start it now, on the user's word « S'il reste du nettoyage il faut le lancer
  maintenant »; the scope is the recheck's section for this CR; destination: the running batch
  batch-35. No spec critic.
- card-cleanup-Q8: « Totaux seuls »: the guard holds the totals only; the per-topic figures that
  exist today are not kept as the guard.

## What changes

### 1. The two totals (`skills/chantier/scripts/cli/tests/test_help_topics.py`)

- Remove `_FIGURES`, `TOPIC_BYTES`, `CUT_FROM` and their comment (the guard of CR-577), and the
  test `test_every_topic_stays_within_its_figure`. Its one assertion that is not a figure,
  `"verifier-review-box" not in topics`, is kept, in the new test or in an existing topic test.
- Add one test (for instance `test_the_cards_stay_within_their_totals`) and two named constants
  beside it, the figure of `references/topics` and the figure of `references`, with a comment that
  says what they hold and the rule: a CR that grows the cards raises a figure in the same PR, or
  removes text elsewhere.
- The measure: every file under the folder, on disk at the head under test (the shipped files read
  through `SKILL / "references"`, never a copy), recursively, files only, each read as bytes with
  CRLF counted as LF, so the figure is the same on Linux, macOS and Windows (the convention of the
  recheck's table and of `_lf` in `commands/help.py`). `references` includes `topics/`,
  `topics.json`, `hosts/` and `forges/`: the whole folder.
- The figures: each set to its measure at the CR's head, on top of the three cleanup CRs below it,
  rounded up to the next 100 bytes, the convention of `test_brief_bytes.py` ("set each figure to
  its new measure, rounded up"). Each figure's comment says the CR and the head it was measured at.
- The failure names the folder, its measure and its figure, and says what to do, for example:
  `references/topics: 354 112 bytes, past its figure 353 300: raise the figure in this PR, or remove
  as much text elsewhere`. Both totals are checked and reported in one run.

### 2. `review_by` removed

- `skills/chantier/references/topics.json`: remove the `review_by` key of each topic that has one
  (25 topics today, all `0.16.0` but one `0.17.0`). Nothing else in the file changes.
- `skills/chantier/scripts/cli/src/chantier/commands/help.py`: remove the `review_by` field of
  `Topic`, its reading and its check in `_topic`, and the `VERSION` pattern if nothing else uses it.
  `help`'s output does not change (it never printed the mark).
- Tests: remove the `review_by` assertion of `test_every_topic_resolves_on_every_host`
  (`test_help_topics.py`), the `prepared bad review_by` case of `test_prepared_topics_are_refused`
  and the `review_by` argument and assertion of `test_prepared_host_map_reading_is_resolved_per_host`
  (`test_help_pages.py`). Add one assertion that no topic of the shipped `topics.json` carries a
  `review_by` key, so the mark does not come back.

### 3. What a CR above it does

In batch-35 this CR goes on top of the stack, after the three cleanup CRs (`depends.json`). A CR
stacked above it that adds card text raises the figure in its own PR, as it raised its topic's
figure before; at a restack the figure is the one place the conflict shows. Nothing in the cards or
in `AGENTS.md` changes for this: the failure's own words say what to do.

## Out of scope

- The brief figures of `test_brief_bytes.py`: per role, not per page; untouched.
- Any card or page text: this CR moves and cuts none.
- The cognitive load measures of the P2 CR `cognitive-load-budget` (rules per sentence, nesting,
  quiz): this test is the byte ratchet that CR's grill names as one of its leads ("a budget as a
  ratchet"); this CR does not do the rest of it, and edits nothing in that CR's folder.
- The recheck's other tests (each page named by a CLI line; no host or forge tool in a page), its
  CR A, B and D (their own CRs), and `chief-of-staff.md`.

## Evidence

- `just check-changed` and, at the PR's head, the `check` jobs on the three systems: green.
- The new test, run at the head, passes, and fails when one byte is added past a figure: shown by a
  run against a copy of the head with one page grown past the `topics` figure, its failure line
  quoted in the PR (the test itself reads only the shipped files).
- The two figures in the PR's description, each with its measure at the head and the measure at
  `511b6e37` (topics 353 206, references 651 601 bytes, LF), so the reader sees what the cleanup
  CRs below it cut.
- `rg review_by skills/` finds nothing at the head; `help <topic>` prints the same text before and
  after for a topic that carried the mark (one quoted, for instance the first in `topics.json`).
- `just test` stays within its time budget: the new test reads about 250 files once, where the old
  one ran `help` once per topic (196 runs).

## Questions for the Chief of Staff

1. Should the Chief of Staff add one line to `cognitive-load-budget` (P2) naming this CR as the byte
   ratchet already in place, so its grill starts from it? This specification writes nothing there.
