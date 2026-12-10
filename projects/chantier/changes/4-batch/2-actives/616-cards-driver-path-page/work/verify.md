# CR-616 verification, pass after a move

Head: 4090cdf424d1e50d29bd5a90c405d04e4f71fa33

Verdict: VERIFIED.

Previous judgment: VERIFIED at `0e425ae`. Move `0e425ae..4090cdf`: rebase onto CR-615 (old base `ad127fdd`, new base `14b78cd2`) with conflicts resolved (`ee1868c`), then one commit (`4090cdf`). Each claim the move touched is judged again at `4090cdf`.

`git rev-parse HEAD`, `gh pr view 634 --json headRefOid` and the remote branch all give this head; `git merge-base HEAD <base branch>` and the PR's `baseRefOid` give `14b78cd278c3b979413e6509f45c44d9589efc4f`. `git status --porcelain` is empty after the test runs.

`<wt>` is the CR's worktree, `<base>` a detached worktree of `14b78cd2` under `work/scratch/` (removed). The CLI was run from the tree under test (`uv run --project <wt or base> chantier`). Logs are in `work/verifier/r3/`.

## Claims

1. (`4090cdf`) The move loses nothing from either side.
   - `git diff ad127fdd 14b78cd2` over the seven retired pages and the Driver card: only `cr-ship.md` (`help pr-template`, `help pr-audit`) and the card's `pr-template` and `pr-audit` entries changed.
   - Both are carried: `cr-path.md` "The PR" bullet names both topics; `git diff 14b78cd2 HEAD -- cr-driver.md` keeps both entries on the `Rare cases` line. `help pr-template pr-audit` exits 0 (`help-pr.log`).
   - The base's `driver_steps.py` change adds the two study steps only; `handback_text.py` gains `local_run_reminder`. No rule the table sends to the CLI moved.
2. (`4090cdf`) `help cr-path --host claude` prints the page and the commit rule, under their headers, 10,974 bytes LF, under the user's ceiling of 11,000 (`02-answers.md`): exit 0, raw 11,048, CR stripped 10,974, `--- references/topics/cr-path.md ---` line 2, `--- references/topics/commits.md ---` line 71 (`help-cr-path.log`).
3. (`4090cdf`) The four restored wordings match the base pages: "host or shipped defaults", "(its own repository, every call naming it)" and "never discard the worktree's work" (base `cr-rounds.md` lines 3, 5, 9); "When the base is the default branch" (base `closing.md` line 6). `git show HEAD -- cr-path.md` changes those four lines and nothing else.
4. (`4090cdf`) Topic lists (`help-for-*.log`): `--for cr-driver` lists `cr-path`, `pr-template`, `pr-audit`; `--for stack-driver` and `--for release-driver` list `commits`; none of the five lists run (also `study-driver`, `qa-driver`) names an old topic.
5. (`4090cdf`) The seven old names are unknown topics (`old-names.log`): each `error: no topic <name>...; nothing printed`, exit 2; `help cr-path closing` exit 2. `git grep` for the names, `help closing` and `topics/closing` outside `evals/results/`, on the whole tree with the new base's files, finds only `ONE_PAGE` in `test_cr_path.py`.
6. (`4090cdf`) `help commits`: exit 0, 569 bytes LF, header `(stack-driver, release-driver)` (`help-commits.log`).
7. (`4090cdf`) Sizes. At `<base>` (`old-sizes-base.log`): cr-workers 3,347, cr-rounds 2,854, cr-review-step 997, cr-ship 3,752, cr-handback 1,960, closing 2,002 = 14,912 (`cr-prompt` 1,522 is inside `cr-workers`). At the head 10,974.
8. (`4090cdf`) Briefs (`brief-bytes-base.log`, `tests-head.log`): CR Driver 8,452 before, 8,174 after (figure 8,200); Stack Driver 7,982 and Release Driver 7,734 on both sides.
9. (`4090cdf`) The tests the move touched pass: `pytest test_help_topics.py test_cr_path.py test_help_pages.py test_card_homes.py test_step_folds.py test_brief_bytes.py test_code_targets.py` = `154 passed` (`tests-head.log`). The split holds the 400-line rule: `test_help_topics.py` 386 lines, `test_cr_path.py` 84.
10. (`4090cdf`) The new tests fail on the previous code (`tests-head-on-base.log`): the head's five changed test files copied into `<base>`: `8 failed, 141 passed` (figures, pinned rules, old names present, `cr-path.md` missing in the starter, gate and phase tests, CR Driver brief over its figure).
11. (carried from 0e425ae: the five lines the last commit changed in `cr-path.md` are claim 3, the conflict's are claim 1; `rails_round.py` is unchanged by the new base) The rules of the specification's table are in the page, the card, the floor or the CLI. Its pinned phrases pass at `4090cdf` (claim 9). The specification's 7,000-byte ceiling is replaced by the user's 11,000.
12. (`4090cdf`) Pointers: `stack-driver.md` and `release-driver.md` change `cr-ship` to `commits` only; `concepts.md` names `help cr-path`; `restart.md` named `help closing` at `<base>` and names `help cr-path` at the head; `docs/protective-rules.md` A21 and the `handback_text.py` docstring point at `cr-path.md`; `scenario/run_scenario.py` reads `topics/cr-path.md`; `topics.json` drops seven entries and adds two. The scenario's six closing spans and the A21 span are in the page (`True` each), no context figure (`[]`).
13. (`4090cdf`) Long gate and CI, forge check list at the head (`pr-checks.log`, read about 18:40Z): `just scenario (ubuntu-latest)` **pass** (8m17s, job 149402904715); `just eval-dry-run` ubuntu and windows pass; `just check (windows-latest, 1/2)` pass; `just check` ubuntu, windows 2/2 and macOS 1/2, 2/2 **still pending**. This verdict does not claim those four jobs green. No local gate was run by me.
14. (`4090cdf`) PR description: the posted body equals `work/pr-body.md` (python compare, line ends normalised: `True`, `pr-body-posted.md`); draft, base CR-615's branch, `MERGEABLE` (`pr-view.log`).
    - Table figures: claims 7, 6, 8. Seven names gone: claims 5. Pointers: claim 12. Known gaps' 10,974 and 11,000: claim 2 and `PATH_CEILING = 11_000`. Autonomous decisions: claim 1 and 12, and `cr-path.md` lacks "never `-A`" and "never your edit". Human decisions: `02-answers.md`.
    - `git diff 14b78cd2 HEAD | git apply -R --check` passes (revert).
    - Review box, "approved at `4090cdf`": `log CR-616` has `r3 body re-inspection approved at ee1868c...`, `move 0e425ae..ee1868c (conflict) inspector approved at ee1868c...` and `r3 approved at ee1868c, committed as 4090cdf`. Test plan's checked "fail on the previous code": claim 10. Other boxes unchecked.
    - No visible change, so no screenshot is asked.

## Short description pass, posted body at `4090cdf`

The posted body alone, after it gained one Known gaps bullet and its Test plan boxes were checked. Output in `work/verifier/desc/checks.log`, rendered body in `desc/body.html`.

15. (`4090cdf`) The posted body equals `work/pr-body.md` (`gh pr view 634 --json body`, python compare: `equal True`); head `4090cdf424d1e50d29bd5a90c405d04e4f71fa33`, draft, base CR-615's branch, open. `body_html`: sections, table, lists, code spans, the fold and six checked boxes render; "Internal references" is last, outside the fold.
16. (`4090cdf`) New Known gaps bullet: base `cr-rounds.md` line 3 says "the real flow" and head `cr-path.md` line 17 "flow that proves it"; base `cr-ship.md` line 5 says "check its reply as a Verifier's", which `git grep` no longer finds in `cr-path.md` (the reply's fields remain). The other bullet's 10,974 and 11,000: claim 2.
17. (`4090cdf`) CI box: `gh pr checks 634` lists eight checks, all `pass` (this supersedes the four pending of claim 13). Local gates box "None": `log CR-616` records no local gate pass and `ship` says `no long gate passed at 4090cdf`; AGENTS.md makes the PR's CI the pre-push gate. Tests box: claim 10. Evidence box: `work/verifier/evidence/before-after.md` (before `14b78cd2`, after `4090cdf`). Review box: claim 14's notes. Verified box: the recorded `verdict ... VERIFIED head=4090cdf`.
18. (`4090cdf`) Autonomous decisions: `cr-path` is named in no CLI line but a docstring (`git grep cr-path HEAD -- scripts/cli/src`); the "After a compaction" line of `cr-driver.md` has the same md5 at base and head; `cr-path.md` line 11 says "Before any other" with no step list; `core/driver_steps.py` names a rebase only for a chain base (line 39) and no check before the first push. Blast radius matches `git diff --stat 14b78cd2 HEAD` (23 files: cards, one scenario line, one docs row, tests, one docstring). The other sections: claims 5-8, 12, 14.

No wording line.

VERIFIED
