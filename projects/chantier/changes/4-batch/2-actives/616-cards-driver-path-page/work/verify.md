# CR-616 verification, full pass

Head: 0e425aee65e587ec359cf0c493b921993238e714

Verdict: VERIFIED. The specification's 7,000-byte ceiling is not met; it is asked to the user, named in Known gaps, and by the Driver's note does not fail the verdict.

`git rev-parse HEAD`, `gh pr view 634 --json headRefOid` and `handoff CR-616` all give this head (`PR: .../pull/634; head 0e425ae`). `git status --porcelain` is empty at the end. Base: `git merge-base origin/main HEAD` = `ad127fddb9c5d0ccb96f10e82a14fac4d4d45bc3`.

`<wt>` is the CR's worktree, `<base>` a detached worktree of the base under `work/scratch/` (removed). The CLI was run from the tree under test: `uv run --project <wt or base> chantier`. Logs are in `work/verifier/`. All claims judged at `0e425ae`.

## Claims

1. `help cr-path` prints the page and the commit rule, each under its header, 10,833 bytes LF.
   - `help cr-path --host claude`: exit 0; line 1 `topic cr-path: your path: ...  (cr-driver)`, line 2 `--- references/topics/cr-path.md ---`, line 71 `--- references/topics/commits.md ---`; raw 10,907, CR stripped 10,833 (`help-cr-path.log`).
2. The topic lists (`help-for-*.log`).
   - `help --for cr-driver`: `cr-path` listed; grep for the seven old names and `commits` finds no other line.
   - `help --for stack-driver` and `--for release-driver`: `commits: a commit message` listed; no `cr-ship`.
3. Each old name is an unknown topic (`old-names.log`): `help cr-workers|cr-rounds|cr-review-step|cr-ship|cr-handback|closing|cr-prompt` each `error: no topic <name>...; nothing printed`, exit 2. A mixed call `help cr-path closing` prints nothing else, exit 2.
   - No pointer is left: grep for the seven names outside `evals/results/` finds only `ONE_PAGE` in `test_help_topics.py`.
4. `help commits`: exit 0, 569 bytes LF, header `(stack-driver, release-driver)`. The bullet equals the base's `topics/cr-ship.md` bullet (`diff` of the `- Commits` lines: same).
5. Printed sizes before and after: base `help` gives cr-workers 3,347, cr-rounds 2,854, cr-review-step 997, cr-ship 3,705, cr-handback 1,960, closing 2,002 = 14,865 (`cr-prompt` 1,522 is already inside `cr-workers`); head 10,833 (`old-sizes-base.log`).
6. CR Driver start brief 8,373 before, 8,095 after; Stack Driver 7,926 and Release Driver 7,734 both sides (`brief-bytes-base.log`, `brief-bytes-head.log`: `18 passed` each).
7. The changed tests pass at the head (`tests-head.log`): `pytest test_help_topics.py test_help_pages.py test_card_homes.py test_step_folds.py test_brief_bytes.py` = `143 passed`.
8. The new tests fail on the previous code (`tests-head-on-base.log`): the four changed test files of the head copied into `<base>`, same command: `8 failed, 135 passed` (figures, pinned rules, old names present, `cr-path.md` missing in the starter, gate and phase tests, brief 8373 > 8100).
9. Rules of the specification's table. The seven base pages were read whole against the new page and the card.
   - Every `cr-path`/`commits` row of the table is in its page and has a pinned phrase in `PATH_RULES`.
   - Rows sent to the card, floor or CLI, spot-checked: the round refusal names its three ways out (`rails_round.py` line 49); `core/driver_steps.py` says a red CI, a failed gate and `NOT VERIFIED` are a new round; the card holds push, `gate` and compaction lines.
   - "worktree against base" left the page and is still in `inspector.md` line 3.
   - Observation, no failure: the matrix checklist line says "flow that proves it" where the base said "the real flow"; `cr-driver.md` still asks the evidence plan "by the real flow".
   - The page keeps the order sentence (rebase ... verifier) that the table said to drop: nothing lost, and `DRIVER_STEPS` has no step for the ordinary rebase or the pre-push checks.
10. The cards and pointers: the diff of `cr-driver.md` is the added `help cr-path` sentence and six Rare cases entries removed (14 left); `stack-driver.md` and `release-driver.md` change `cr-ship` to `commits` only; `topics.json` drops seven entries and adds two; `concepts.md`, `restart.md`, `docs/protective-rules.md` A21 and the `handback_text.py` docstring point at `cr-path`. `grep cr-path` in the CLI source: that docstring only, so no CLI line names the page.
11. The scenario's closing spans are in `cr-path.md` (python check: the six `closing:`/context spans and the A21 span `True`; context figure `[]`).
12. Long gate and CI, forge check list at the head (`pr-checks.log`): `just scenario (ubuntu-latest)` pass (8m24s, job 149371834519); `just check` ubuntu, windows 1/2 and 2/2, macOS 2/2 pass; `just eval-dry-run` ubuntu and windows pass; `just check (macos-latest, 1/2)` still pending (macOS never fails the run, by the project's rules). No local gate was run by me.
13. PR description (`pr-view.log`): the posted body equals `work/pr-body.md` line for line (python compare: True); draft, base `main`.
   - Counts of run 11 (`figures/help_topics`): closing 7, cr-rounds 6, cr-ship 6, cr-workers 5, cr-handback 4.
   - Table figures: claims 5 and 6. Seven names gone: claim 3. Pointers: claim 10. Known gaps' 10,833 and 10,900: claim 1 and `PATH_CEILING = 10_900`.
   - `git diff HEAD~1 HEAD | git apply -R --check` passes (revert).
   - Review box: checked "approved at `0e425ae`"; log notes `r2 inspector approved at ad127fd...` and `r2 approved at ad127fd, committed as 0e425ae`. Test plan's checked "fail on the previous code": claim 8. Other boxes unchecked.
   - No visible change, so no screenshot is asked.

## Wording (description, verdict unchanged)

Wording: Summary: "A CR Driver read seven help pages of one ordinary path (rounds, ship, CI, closing, hand-back), several of them more than once." -> "A CR Driver's ordinary path (rounds, ship, CI, closing, hand-back) was spread over seven help pages, and it read several of them more than once."
Wording: Deliverables: "The CR Driver reads it as the second half of `cr-path`." -> "The CR Driver reads it at the end of `cr-path`."
Wording: Autonomous decisions: "" -> "- The page still gives the order from the rebase to the `verifier`: `next` has no step for the ordinary rebase or the checks before the first push."

VERIFIED
