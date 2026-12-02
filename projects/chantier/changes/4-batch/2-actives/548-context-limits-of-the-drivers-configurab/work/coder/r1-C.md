# Round 1, coder C (cards and topics)

Worktree: C:\Users\gaeta\Projets\chantier.worktrees\batch-33-CR-548 (uncommitted). Only chunk C's files were edited.

## Checklist

1. cr-driver.md, the two context bullets become one (compaction, read this brief again whole, `; maximum reached` -> `note` + `handback <cr> blocked context: ...`, `does not compact` past the autocompact -> the same at a safe point; "Never say `context:` otherwise ..." kept without "the closing hand-off and"; "`context: not measured`: go on" kept): done
2. cr-driver.md Rare cases, `closing` trigger now "(the pushed-head `VERIFIED`, the closing)": done
3. release-driver.md line 13, only the opening clause replaced: done
4. stack-driver.md line 13, "When the `context:` line of `$CHANTIER stack` ends `; maximum reached`, send ...": done
5. qa-driver.md, the S6 clause after the end line: done. Paid for in part by shortening two lines (the `msg` refusal line, the large-output line) with no rule lost; still 61 B over, so `BRIEF_BYTES["qa-driver"]` rises 6,400 -> 6,500 (+100, within Answer 14's 300) and the docstring names CR-548. The PR must say so.
6. routing.md QA row gains `qa blocked context <folder>: <where it stopped>` (past the context maximum); ask-lines.md: on `qa blocked context`, no ask, relaunch the QA order (new QA driver, `agents set O-k <id>` anew, new lease): done
7. topics/closing.md: line 3 "Carry it out yourself, ..."; line 11 "Past the maximum (the last `context:` line ends `; maximum reached`), or when the host asks: `handback <cr> blocked context: closing: <last step done>; next: <what is left>`, and end; a fresh Driver starts with `resume: closing`." The `not measured` hand-off and both figures are gone: done
8. topics/lost-context.md: line 3 "the context passed the maximum"; plus one sentence "A compaction hands nothing back: the Driver reads its brief again whole, after a compaction or a `blocked context` relaunch alike."; line 5 "(the context rule during the closing)". topics.json `closing` trigger matches the card: "the pushed-head `VERIFIED`, the closing": done
9. topics/host-compact.md: "the plugin's Drivers carry the shipped `context.autocompact`; the other agents 200000": done
10. topics/config.md Keys list gains `context.autocompact` (300,000, with the S2 limit sentence verbatim) and `context.maximum` (400,000, the safety net; both apply from a Driver's next `take`); topics/watcher-events.md line 7 names the two context keys with the `specifying.parallel` and role-key lines (one line of a few words, no action): done
11. configure.md step 3: no longer dormant; asks about the two keys and states the S2 sentence verbatim with the question: done

## Measures (pytest -s, claude host)

| Role | Figure | Brief | Margin |
|---|---:|---:|---:|
| cr-driver | 11,200 | 11,195 | 5 |
| release-driver | 10,600 | 10,596 | 4 |
| stack-driver | 10,500 | 10,410 | 90 |
| qa-driver | 6,500 (was 6,400) | 6,461 | 39 |

`git grep -nE "115[,_]?000|130[,_]?000" -- skills/` returns nothing.

## Gates run

- `uv run --locked --group dev pytest -q -s tests/test_brief_bytes.py test_brief.py test_card_homes.py test_driver_prompt.py test_plugin_files.py test_help_topics.py` (under skills/chantier/scripts/cli/tests/): 190 passed. Whole `just check` not run (tree mid-edit, per the round's note).

## Open points / hand-over

- configure.md section 4 ("The keys:") and section 6 ("When it applies") still name only models and fallbacks; the spec allows one clause in step 3 only. If the reviewer wants it, add `context.autocompact` / `context.maximum` (top level) to section 4 and "a context change applies from each Driver's next take" to section 6.
- cr-driver's margin is 5 B: any later round's word in that card must be paid for.
- `topics/watcher-pull.md:4` ("two-key `config@1` lines") left unchanged (optional, not in the spec; not in my list).
