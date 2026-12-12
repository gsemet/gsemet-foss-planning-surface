Head: 9e78f697d432225155032ffd461678d78a0cce18

Claims (all judged at 9e78f697):

1. roles.yaml: `orchestration: true` on cr-driver (l.20), release-driver (l.39), stack-driver (l.58) only; header comment lists the field.
   Command: `just roles` -> `roles: 21 roles, 17 wrappers on 2 hosts agree`. tests/test_roles_data.py (refusal on non-driver / non-bool) in the run below: pass.
2. Targeted tests: `pytest tests/test_cost_shares.py test_cost_shares_web.py test_cost_trend.py test_roles_data.py test_cost_reading.py test_cost_copilot.py test_close_stopped_unreadable.py test_cost_t3code.py` -> `123 passed in 95.99s`.
3. Real `chantier cost --batch batch-35` (T3 Code, live batch) prints:
   `Orchestration (Foreman + CR Drivers): at least 28% of the batch's spend (agents not tied to a CR may hold a Driver's spend)`
   `Chief of Staff (outside the budget): 7% of the batch's spend`
   no `Orchestration (steering + Drivers)` line; `grep "steering + Drivers"` in docs, skills, scenario -> no hit. T3 no longer "not measured (no parent link)".
4. Receipt `shares` and `close` keeping it, trend in `cost_trend` (previous closed batch, points, null when not measured): covered by test_cost_shares.py, test_cost_trend.py, test_close_stopped_unreadable.py (passed above); diff touches receipt.py, close_cost.py, board/cost_trend.py, dashboard_records.py.
5. Web client: tests/web_cost_shares_render.mjs run under Node on the test fixtures (receipt, Costs page, Home HTML). Observed: measured `31 %` / `18 %` with `▲ 2 pts since batch-8` and `▼ 3 pts since batch-8`; floor `at least 31 %` with tooltip `Foreman + CR Drivers - untied tasks hold spend` and trend tooltip `A floor: the trend counts a share that is a floor`; unmeasured `not measured` with cause tooltip and no trend, no `0 %`; pending state `not computed yet` (receipt and Home); direct mode tooltip `steering + CR Drivers`; French variant renders; closed batch with no shares shows nothing new; Home with no batch shows only the empty text. `git diff --name-only` has no `views/batch*` file (Batch page untouched).
   Note (not a failure): trend text omits the sign the spec showed (`▲ 2 pts`, spec `▲ +2 pts`; `= same as batch-8`, spec `= since batch-34`); the arrow carries direction.
6. Docs/cards: docs/costs.md, references/status-layout.md, scenario/run_scenario.py, DESIGN.md all in the diff, no old wording left.
7. Gate: `gates/20261212-023210.log` first line `gate CR-629 branch ... head 9e78f697d432225155032ffd461678d78a0cce18`; handoff shows long gate passed, result: pass at 9e78f697.
8. CI at head (gh pr checks 656): ubuntu/windows check, both eval-dry-run, scenario pass; macos pending (never fails the run).
9. Review notes in `log`: `r3 approved at a22c3c4, committed as 9e78f697`.
10. PR body: renders (sections, details fold), matches diff (shares.py, cost_trend.py, roles data, web, docs), screenshots waived with stated reason (no closed batch holds measured shares; a fixture render exists in the tests only as HTML, no cheap image), no UNVERIFIED claims, no STALE marks. Unchecked Test plan boxes have placeholders `<sha7>`; no check claimed.

Wording: Test plan: "- [ ] Evidence: after at `<sha7>`" -> remove (no screenshots) or fill at the final head
Wording: Test plan: "- [ ] Verified at `<sha7>`" -> "- [x] Verified at `9e78f69`"

No background task started by me remains (pytest runs ended, exit 0).

VERIFIED

Closing pass on the posted description (gh pr view 656 --json body), judged at 9e78f697d432225155032ffd461678d78a0cce18 (Head: 9e78f697d432225155032ffd461678d78a0cce18):
- Renders (sections, details fold); no image; no STALE, no UNVERIFIED; Known gaps names the trend wording (matches claim 5 note) and no screenshots.
- Boxes: tests (claim 2); gates: `just check-changed origin/main` re-run at 9e78f697 -> `4413 passed, 39 skipped`, release-notes ok, exit 0; `just roles` (claim 1); long gate pass at 9e78f697 (log: gate pass head=9e78f697, run 20261212-023210-20508); Evidence (claim 5); Review: log `r3 approved at a22c3c4, committed as 9e78f697`; Verified: log `verdict VERIFIED head=9e78f697`; CI: gh pr checks 656 at 9e78f697: ubuntu/windows check x3, both eval-dry-run, scenario pass, macOS pending (as stated).
- Claims vs diff: matches claims 1-6. Internal references only in the Internal references section.

VERIFIED
