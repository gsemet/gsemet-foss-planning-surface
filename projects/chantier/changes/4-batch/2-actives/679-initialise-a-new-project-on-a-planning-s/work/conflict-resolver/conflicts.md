# CR-679 rebase onto CR-678's head 3e5aa98
result: done, 2/2 commits, head 78921b14e04feb7af8bb17c70c0724982b9a0d84 (was 1250da9); clean, not pushed
gate: `just check-changed chantier/batch-37/cr-678-take-over-a-human-takes-a-driver-s-work-`: FAIL at lint, CR-678's 2 errors
  (too-many-return-statements: commands/leftover.py:82, status/words.py:177); tests and release notes then run apart
`just test-changed <same base>`: 4 failed, 5122 passed, 39 skipped (before the 400-line fix below)
  3 are CR-678's: test_host_rows.py::test_every_row_has_means_and_a_one_word_mark[claude|copilot|t3code] (60 == 59)
  1 was this rebase's: test_help_topics.py over 400 lines; fixed, full suite not rerun after that comment-only edit
at 78921b14: 7 affected test files 162 passed, the same 3 host_rows failed; `just release-notes` ok; lint as above
open: none

## AGENTS.md (commit 824f590): "no setup" bullet
CR below moved the bullet to CONSTITUTION.md, "No setup, the files written and the network"; CR-679 added two texts to it.
Choice (specification, section 7): AGENTS.md keeps the short bullet (now identical to 3e5aa98); both additions moved
to that CONSTITUTION.md section: `init`'s `git ls-remote` and forge tool login status in a planning surface, and the
`project.md`, `checkout.yml` and `chantier.yaml` that `init` creates. CR-675's text there is unchanged.

## skills/chantier/scripts/cli/tests/test_help_topics.py (commit 824f590): byte figures and their comments
Kept both histories. Measured at the rebased tree: topics 388,214 bytes, references 740,209.
TOPICS_TOTAL stays 391_500 (CR below; not exceeded). REFERENCES_TOTAL 739_600 -> 740_300 (next 100 bytes).

## Same file, not a conflict: 400-line limit
The CR below leaves the file at 400 lines; CR-679's comment line made 401. CR-675's two comment lines are now one.
Folded into the first commit (now afa06ff6) by a second, non-interactive `rebase -i` edit stop on 3e5aa98.

## Commit 1250da9 (now 78921b14)
Applied with no conflict.

## Log
Full test run: `work/gates/conflict-resolver-test-changed.log`.
