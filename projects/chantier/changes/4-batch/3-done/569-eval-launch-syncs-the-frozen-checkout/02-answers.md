# Answers

Owner order (2026-12-03): « Ok corrige », after the verdict of eval run 7 (failed). Standing: « Stop les questions »; every open point below is decided with the cautious default, taken for the owner.

- Q1 Scope: findings 1 and 11 of run 7. Docs, runbooks and cards only; no CLI code.
- Q2 The launch syncs after the checkout is at the head under test and before the operator starts, and goes on only on a check that exits 0. A process running from that checkout is stopped only on the user's yes, by the session that started it, as `sync-checkout.md` already says; the launcher's board and watchers are started again after.
- Q3 The line about the main checkout says it means chantier's own checkout; a sandbox's checkout is still fast-forwarded (J26).

Destination: running batch batch-33.
Spec critic: no (docs and card wording).

Grilled enough: yes.
- Q4 (taken for the owner) The launch also checks that the build `uvx --from <checkout>` serves is the head under test, and does not start otherwise. Run 7 ran a cached build of `55ae4bba` while the head under test was `36f7d4b`.
- Q5 (taken for the owner) The run 7 report gets a correction note: its CLI was that stale build, so the run exercised none of the CLI changes after `55ae4bba`.
- Q6 This CR runs after `plugin-mode-uvx-build-stays-stale-when-c` (`order after`).
- Q7 (taken for the owner) The build check is an inline `python -c` command in the README.
- Q8 (taken for the owner) The text pins may go into `evals/kit/dry_run.py` and `test_card_homes.py`.
- Q9 (taken for the owner) `sync-checkout.md`'s rule on when one's own board may be offered a stop stays as it is; no special rule for an eval launch.
- Q10 (taken for the owner, from the Chief of Staff's review) `AGENTS.md` says chantier's own sessions never run `uvx --from <checkout>`, and the launch's build check is run by one. That sentence names this one exception: the check runs no chantier command, only `python` in the served build, before an eval's launch.
- Precision (2026-12-03, checked): the stale build of run 7 was made at 15:59Z from run 6's head `882959a`, whose CLI source is identical to `55ae4bba` (the same change before its rebase merge, hence the later commit date). The correction note says it that way.
- Fold these answers into the decisions and drop the questions section.
- Q11 (found at the Chief of Staff's review of `plugin-mode-uvx-build-stays-stale-when-c`'s specification) That CR makes the plugin build of a checkout point at the checkout's source, so the installed `chantier` package then lies in the checkout, not in uv's cache. The launch check must pass in that case and still fail on a stale copy: the served code is the checkout under test's own source, or a copy equal to it byte for byte; a folder that is neither stops the launch. The current rule "the printed folder must be in uv's cache" would stop every launch and goes.
- The specification of that CR is final, now CR-568: C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/chantier/changes/4-batch/1-pending/568-plugin-mode-uvx-build-stays-stale-when-c/03-change-spec.md . Write against it (its remedy documents no rebuild step, so the launch step names none).
