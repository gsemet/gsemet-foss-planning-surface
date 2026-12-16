# Round 1, coder B (CLI: brief, drift)

Checklist
- brief option + delta blocks + saved copies: done (`commands/brief_once.py` new; wired in `brief.py`; `--pass normal|matrix|description|image`, `--image PATH` repeatable, in `registry.add_pass`, used by `declare/brief.py`). Docstring updated.
- verifier facts: checks not its own, proof, way out (words only): done, normal pass only. `verdict` untouched.
- drift: done. `commands/body_check.py` (new; `_stale_body_shas` moved there as `stale_body_shas` to keep delivery.py/ship under the size limits, plus `body_notes`, `log_drift`). `ship` prints `note: the description changed ...` and `advice: pr-body.md line N holds a count ...`, logs `body-drift`; `handback ready` (driver.py `_record_ready`) prints the note and logs `body-drift`. Never refuses.
- tests: done, `tests/test_brief_once.py` (4 tests, parametrized short passes); `test_brief_bytes.py` verifier budget 8_900 -> 9_200 (+ docstring line).
- AGENTS.md `brief` bullet: done.

Names the cards (coder C) must use
- Inspector reply kept by the Driver: `work/inspector-r<n>.json` (brief names the newest).
- Short verifier passes write `work/verify-description.md` / `work/verify-image.md`, never `verify.md`; normal pass `verify.md`, matrix `matrix-r<n>.md` (the previous findings are the newest of those two kinds).
- Copies in `work/scratch/`: `inspector-diff-<n>.patch`, `pr-body.checked-<n>.md` (saved at `brief verifier --pass description`; `ship`/`handback` compare the latest, SHA marks apart).
- Brief verifier lines: `pass: normal; checks that are not yours, never run: ...` and `delta (a repeat pass): ...`; inspector: `delta (a repeat pass)`, `compare: git diff --no-index <prev> <cur>`.

Gates
- `just check-changed` not run whole; run: ruff format/check (pinned 0.17.5) clean; pytest of test_brief_once, test_brief*, test_carry_ship, test_handback_text, test_driver_prompt, test_code_targets, test_event_types, test_help_topics: pass. Full `pytest tests` earlier: 1 failure (test_code_targets, since fixed for delivery.py; remaining file-size items were A's crs.py and test_carry_ship.py at that time, last run shows test_code_targets green).
- mypy: the project's pinned mypy was not run (uv run --with mypy picked a newer one, 1 error in untouched hub/state.py).

Open
- Handback drift has no dedicated test (same `body_drift` as ship's, covered there).
- Inspector's rebase interdiff uses the base recorded in the copy header (range-diff line only when the base changed).
