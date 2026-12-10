Head: d984309f856a651bb3fd28e0fd40eeaf547dbaa7

Description of PR 606 read with `gh pr view 606 --json body`; judged against pr-template.md "The audit", `git diff origin/main...HEAD --stat` (17 files) and verify.md.
- Deliverables, Changes match the diff (six topic files, status/due, judge, judge_words, batch_status, stack_shape, stack_upkeep, scenario, tests). OK.
- Example output matches verify.md claim 1. OK. Blast radius one grade, explained. OK.
- Review/Verified boxes: SHAs d984309 / carried 4e31f65 match the brief notes. OK.
- CI box: gh pr checks 606: ubuntu/windows check, both eval-dry-run, scenario ubuntu pass; 2 macOS pending. Body says so. OK.
- Known gaps hold the judge no-ask observation from verify.md. OK. Internal refs last, outside the fold. OK.
- Human decisions: "Tout de suite" is in 02-answers.md. OK.
- FALSE detail: "17 cases" in the Test plan. `pytest --collect-only tests/test_stack_first_ready.py`: 26 tests collected (verify.md claim 6: 26 passed). Fix: "26 cases".
VERIFIED (with that one Wording fix, not blocking)
