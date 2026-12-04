## Summary

A help page that was cut in parts (`board-p1.md`, `board-p2.md`, and so on) held only half a theme, and `help` printed the parts one after the other. Every theme is now one file under `skills/chantier/references/topics/`, named for its theme, with the same words in the same order: only the part markers are gone. No file is named `-pN` any more, and a test keeps it so.

## Deliverables

The 83 page parts in 48 sets become 48 files, one per theme. The table shows what a reader of the folder sees before and after (a few of the sets, as examples):

| Before (base) | After |
| --- | --- |
| `topics/board-p1.md`, `topics/board-p2.md` | `topics/board.md` |
| `topics/direct-mode-switch-p1.md` … `-p4.md` | `topics/direct-mode-switch.md` |
| `topics/session-shell-p1.md`, `-p2.md` | `topics/session-shell.md` |
| `topics/config-p1.md`, `topics/config-p3.md` | `topics/config.md` |
| `topics/direct-mode-p2.md` (one part left) | `topics/direct-mode.md` |

Each joined file starts with the first part's heading minus its ` (part k of n)` marker, then each part's text in order, one blank line between parts. `topics.json` replaces the readings of a set by the one joined page, at the place of the set's first part; no topic is added or removed (192 before and after, `help`'s first line is unchanged). The page-size target of 1,500 bytes is written and checked nowhere in the tracked files outside the history folders (`docs/proofs/`, `evals/results/`), so no line was removed.

The proof script's closing lines, at `fc52f44` against the base `0830cbb` (48 `<theme>: p1+p2 -> topics/<theme>.md OK` lines above them):

```text
edits applied (section 2):
  forge-permissions: 'A stack, a merge by the steering session, GitLab and what the user hears: part 2.' -> ''
  main-checkout: 'The steps: part 2.' -> ''
  merge-gaps: "apply part 1's gap rule" -> 'apply the gap rule above'
  merge-gaps: 'say what part 1 says for that result' -> 'say what is said above for that result'
  mode-switch: '(the others: part 2)' -> ''
sets: 48, pages: 83
references/ bytes: base 594665, head 590573 (-4092)
PROOF PASSED (0 difference(s))
```

The choices:

- The join is scripted and proved by a script that rebuilds each expected file from the base's parts (`git show`) and compares it byte for byte with the file at the head; the script is not committed.
- Four places named a part by its number: three are edited as the specification lists, and the fourth, the end of `main-checkout`'s first paragraph ("The steps: part 2."), is dropped the same way as the first (the steps follow right after it).

## Blast radius

Grade: 1

The change moves help text between files and rewires `topics.json`; no code under the CLI's `src/` changes. A plain `git revert` restores the parts.

## Autonomous decisions

- `direct-mode-epoch-p1.md` and `direct-mode-p2.md`, whose only part left had no ` (part k of n)` marker at the base, keep their heading as is.
- `main-checkout`'s sentence "The steps: part 2." is dropped: the specification lists three part references and this is a fourth, found at the base; it carried only the pointer, and the steps follow in the same page.
- A search of every page under `references/` for other part pointers ("part 1" to "part 9", "part one" to "three", "page N", "the other part", `-pN`) found none besides the four above.

## Known gaps

- `chantier help direct-mode-switch` prints two page headers (`topics/direct-mode-switch.md` and `topics/direct-mode-back.md`), not one: the topic also reads `direct-mode-back.md`, which is a page of its own and not a part.

<details>
<summary>Details</summary>

## Changes

- `skills/chantier/references/topics/`: 48 joined pages replace 83 part files (44 sets renamed from their first part with history kept, 4 shown by git as add and delete).
- Four part references edited: the line "A stack, a merge by the steering session, GitLab and what the user hears: part 2." leaves `forge-permissions`; " The steps: part 2." leaves `main-checkout`; " (the others: part 2)" leaves `mode-switch`; `merge-gaps` says "the gap rule above" and "what is said above for that result".
- `skills/chantier/references/topics.json`: each set's readings replaced by the joined page.
- `docs/incidents.md`, `docs/protective-rules.md`, `evals/ticket-summary/RUNBOOK.md`: every `-pN` path replaced by the joined path.
- Tests: `test_cli_stop.py`, `test_launch_modes.py` and `test_triage_moves.py` read `topics/session-shell.md`; new `test_no_topic_page_is_cut_in_parts` in `test_help_topics.py` fails if a file under `references/` is named `-p<digits>.md` or a Markdown line matches `# … (part k of n)`.

## Human decisions

- One theme, one file: a help page is no longer cut in parts (« il faut mettre dans une carte un theme »); the rest of that request (progressive disclosure, removing what the model infers from the CLI's output) is left to later steps.
- This is the second of the first three steps of the cleanup of the help pages; the later steps wait, and the version bump is not part of this change.
- The two mentions of "part 1" in `merge-gaps` become "the gap rule above" and "what is said above for that result".
- The 22 topics that print their own page and a neighbour's keep their readings for now; they wait for a later step.

## Impacts

No visual change. `help <topic>` prints one `--- references/topics/<theme>.md ---` block per page instead of one per part; the text is the same. `references/` is 4,092 bytes smaller (594,665 to 590,573).

## Test plan

- [x] New or changed tests (`test_no_topic_page_is_cut_in_parts` fails at the base, passes at the head `fc52f44`)
- [x] Local gates at `fc52f44`: `just check` passes (2996 passed, 19 skipped)
- [x] Evidence: before at `0830cbb`, after at `fc52f44` (the proof script's output, rerun by the verifier)
- [x] Review: approved at `fc52f44`
- [x] Verified at `fc52f44`
- [x] CI green at `fc52f44` (`just check` on Linux, macOS and Windows, `just scenario`, `just eval-dry-run`)

## Internal references

CR-519 cards-one-page-per-theme. Work files: `work/r1.md`, `work/r2.md`, `work/scratch/proof.py`, `work/scratch/proof-output.txt`.

</details>
