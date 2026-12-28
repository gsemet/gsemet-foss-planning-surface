# CR-671 restack onto CR-672

rebase: done, `git rebase --onto 030746f 19ec4d0d`; f214b49a replayed as 2996046178f24f81cd9227e0728f45dbef9b3273; 4 files conflicted; not pushed
fast gate: `just check-changed 030746f` FAILED (exit 1): 1 failed, 1407 passed, 1 skipped; lint steps passed
failing: `test_code_targets.py::test_files_and_functions_are_small_and_the_imports_have_no_cycle`: `src\chantier\commands\delivery.py: over 400 lines`
not reached by the gate: `just release-notes`, run alone afterwards: ok
needs a commit (not mine to make): `delivery.py` is 422 lines (old base 339, CR-671 376, CR-672 385); both sides' additions merged without a text conflict, so 22 lines or more must move out
open: none

## docs/cr-lifecycle-texts.md, the one paragraph

CR-672's side rewrote the retro and release sentences; CR-671 changed one sentence on the pruning CR. Kept CR-672's paragraph with CR-671's sentence: "it stands in a stack only when the Stack driver places its PR there," in place of "it never stands in a stack,".

## docs/cr-lifecycle.svg, `<desc>`

Same paragraph, same choice. The drawn text merged without conflict.

## skills/chantier/scripts/cli/tests/test_brief_bytes.py, module docstring

Kept both: the new base's lines (CR-663, CR-664, CR-665, CR-668), then CR-671's line on the Pruning Driver. The byte table merged without conflict.

## skills/chantier/scripts/cli/tests/test_help_topics.py, comments and totals

Kept both comment sets. Figures are neither side's: sizes measured after the merge are `references/topics` 385,602 and `references` 730,840 bytes (CRLF as LF), rounded up to the next 100:
`TOPICS_TOTAL = 385_700`, `REFERENCES_TOTAL = 730_900`.
`test_brief_bytes.py` and `test_help_topics.py`: 54 passed.

## Log

Gate output: `work/scratch/check-changed-restack.log`.
