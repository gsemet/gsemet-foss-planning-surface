# CR-566 investigation (head 7831e885, CR-565's commit; the specification names 0abd6260)

`D` = `skills/chantier/scripts/cli/src/chantier`, `R` = `skills/chantier/references`.

## 1. The specification against the current code

Holds (read at the head):
- `D/hub/autostart.py:143` `not_running_line`: never reads the seat; every session with no lock that is not the Foreman gets the Chief of Staff's line.
- `records_foreman` (autostart.py:117), `holds_seat` (:34), `seat_rule` order (`D/hub/watch_seat.py`), `TAIL` (`D/cli.py:233`), `NO_SEAT` with `<session id>`.
- `D/commands/seat.py` `_transcript` records the value as given; the refusal, claims and steering switch use it.
- `evals/kit/audit.py:395` `claim_call` matches only the id as recorded.
- `4-batch/batch.json` records the batch-33 Foreman as `mcp:launch:<hex>` (`foreman` and `foreman_transcript`).
- `autostart.py`, `seat.py`, `opening.py`, `plugin_files.py` are identical at 55ae4bba and 0abd6260.

No longer holds, or is imprecise:
1. Since 0abd6260, `seat.py` changed (CR-565: usage texts only, `<transcript id>`). `hub/`, `opening.py`, `plugin_files.py`, `evals/kit/`, `AGENTS.md`, the chief-of-staff SKILL and the four topics of area 3 did not.
2. "The card asking for `foreman transcript <uuid>`" was run 7's state. Now `R/foreman.md:8` says `<your transcript id>`, and the T3 row `own-session-id` says `$T3CODE_THREAD_ID` "exactly as printed, any prefix such as `mcp:` kept, never shortened". Area 1 is now a safety net for a Foreman that still types the bare id.
3. The cost lookup (CR-565, `D/costs/t3code.py` `_resolve`) already finds a bare `<uuid>` as `mcp:<uuid>`, but not a bare `<hex>` as `mcp:launch:<hex>`. The watcher key, `status`'s `foreman watch:` and `msg steering` still need the whole id.
4. "A seat.json that cannot be read": `core/seat.py` `read_seat` turns only bad JSON into `ChantierError`. Wrong types raise pydantic `ValidationError` (a `ValueError`; checked), a read error `OSError`. The line must catch `(ChantierError, OSError, ValueError)`, as `hub/arrivals.py:101` does. `watch_seat.py` catches only `ChantierError` and `seat get`/`take` nothing: out of scope.
5. `open` with no CR (`opening.py` `_empty_lines`, returned at :302) prints no `watch:` line at all, today and after. Evidence 2 needs `open` with a CR; `foreman-start.md` step 5 "also after a batch opened paused" cannot rest on a line from that `open` (`status` prints it).
6. "A Driver gets no line" while another holds the seat: on Claude Code a subagent shares its parent's session id, so a Foreman's Driver reads the Foreman's line and a Chief of Staff's subagent the seat holder's. Unchanged behaviour.

## 2. Files and the smallest change

1. `D/commands/seat.py` `_transcript`: after the empty-value check, `value = args.value`; when `b.record.foreman_transcript != value`, read `own_transcript(detect_host())` inside `try/except ChantierError`; when it `endswith(":" + value)`, `value = own`. Use `value` everywhere below. Imports already there.
2. `D/hub/autostart.py` `not_running_line`: after the Foreman branch, `session_key() != NONE` then the seat table; two constants; import `read_seat` from `core.seat` (no cycle). "No transcript" = `kept(seat.transcript)` empty; "holds" = `holds_seat(seat.transcript)` (`read_seat` already returns None with no `session`). Ruff line length 100.
   Callers, all unchanged: `open`, `seat`/`seat take`, `foreman transcript` (switch to direct), `status` and `status --since`, `next` (`next_advice.py`), `take`, `take stack`, `order qa`.
3. Docstrings: `autostart.py` (module and function), `hub/__init__.py:24-27`, `hub/lines.py:30-32`, `seat.py` `_own_watch_line`.
4. Cards: `skills/chief-of-staff/SKILL.md:23`, `R/topics/reload.md`, `watcher.md`, `watcher-lines.md:6`, `foreman-start.md:6`, `R/foreman.md:16`.
5. `evals/kit/audit.py` `claim_call`: alternation of the recorded id and each suffix after a `:`, each `re.escape`d. Used in direct mode only (:577, :727). It matches no quoted id (`foreman transcript "mcp:..."`), today too.
6. `AGENTS.md`: the sentence "which `status`, `open`, `take`, `order` and the switch to direct mode read to print the `watch: not running` line, which names...".
7. `scenario/run_scenario.py:5064-5068` (unit `direct`, `direct_batch`): that world records no seat, so the `take` now ends with the "take the seat first" line: this check fails unchanged. `scenario/README.md` ~315 follows. Read as unaffected: `forge_hub`'s `no_watcher` checks (seat `sess-a` held) and `remote_cli` (still a `watch:` line). Other absences are only provable by the long gate.

## 3. Risks

- Brief byte caps (measured now): `chief-of-staff` 9,394 of 9,400 (6 bytes: do not touch `R/chief-of-staff.md`; the SKILL.md is not in the brief), `foreman` 6,921 of 7,000 (the `foreman.md:16` edit must stay under 79 bytes). `griller` 5,638.
- Existing tests: a throwaway pytest plugin patching the area 2 table over `not_running_line` (`work/scratch/seat_rule_proto.py`), whole suite: 3617 passed, 39 skipped, 12 failed, all `test_watcher_autostart.py::test_the_outputs_end_with_the_line_when_no_watcher_of_this_session_runs` (`none`/`other` rows: no seat recorded there). `test_watch_foreman.py`, `test_rail_refusals.py`, `test_forge_hub.py` stayed green. The prototype did not include area 1 and its line wording is not the specification's.
- Cards outside area 3 that say to start the printed command: `R/topics/direct-mode-switch.md` step 7 ("Output ending `watch: not running…`: start the watcher now ... as is") does not mention the two new forms. Cheapest fix: a few words there; the specification does not list it.
- The "seat cannot be told" line points to `help seat`; `R/topics/seat.md` says nothing of a broken `seat.json` or a seat with no transcript, and area 3 does not edit it. The repair words go to `watcher.md` only; consider naming it, or one sentence in `seat.md`.
- `D/writer/lines.py:17-18` sends the reader to "the `watch: not running` line's command"; with another session's seat that line is now absent (the writer line is for the Chief of Staff, so tolerable).
- A record claimed with the bare id, then re-claimed by the same Foreman with its whole id (what the card now says), is still refused "stop now". Not corrected: specification, out of scope.
- Under the new rule a Foreman whose record does not match its key (wrong in another way than a prefix) gets no line at all while another holds the seat, so starts no watcher. Intended by the table.

## 4. Questions only the user can answer

None. The specification's one open point has its default written.

## 5. Evidence plan

Kind: CLI output and card text; nothing visual, no `hooks/`, `types/` or pane change (no `just mod`, no screenshot).
- Before: at 7831e885, the new tests fail (no seat: plain Chief of Staff line; `<uuid>` recorded bare under `mcp:<uuid>`; another's seat: a line).
- After: tests 1-4 of the specification, in-process, made-up ids. Test 1 in or beside `test_watcher_autostart.py`; test 3 with `CHANTIER_HOST=t3code`, `T3CODE_THREAD_ID`; test 4 in `test_eval_audit_readers.py` (`audit.Agent.claim_call` on a stub with `tools`, `when`, `since`).
- Adjust the 12 rows above: take the seat as `ME` for the plain-line cases, and keep rows for the new forms.
- Gates: `just check`; `just eval-dry-run`; CI `just scenario (ubuntu-latest)`; the Windows `scenario` gate only if the stack's shape makes this CR owe it.
- Cards: the Verifier reads the area 3 sentences at the head.
- Cannot be shown: a real T3 Code Foreman keeping its watcher; only a real run does, and it must prove the served build first (run 7 ran a stale `uvx` build).

## Checks run

At 7831e885, with the main checkout's venv and `PYTHONPATH` on the worktree's `src`, no worktree file written: 12 test files of the watcher, cards, brief bytes and audit readers, 323 passed; then the whole suite with the prototype (above). Not run: `just check`, `just eval-dry-run`, the scenario.
