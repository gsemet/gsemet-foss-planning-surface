# Conflicts: CR-548 rebased onto CR-541's head ebfecc67

`git rebase --onto ebfecc67 c04d0681` (already started) of cf72b793; resolved, `git add -- <paths>`,
`git rebase --continue` with the commit message kept: the branch's head is now **a37e562d**, parent
ebfecc67. No push. Each choice keeps the base's behaviour (HEAD) and adds this CR's two context
settings (`context.autocompact`, `context.maximum`).

| File | Hunk | Choice |
|---|---|---|
| AGENTS.md | the server edits "each role's agent ... and the two limits" | base's "each host's fallback list" kept; "the two limits" becomes "the limits (`specifying.parallel`, `batch.slots`, `context.autocompact`, `context.maximum`)" |
| AGENTS.md | the `config@1` line "changes (the two limits, ...)" | "the limits", with the base's "and each host's fallback list" kept |
| docs/server-api.md | `config.get`, `config.put` rows | base's `fallback` view and change shapes kept; CR's four limits, `context_warnings` and the save's `lines` (when a limit applies) added |
| docs/web-board.md | "The signal" paragraph | base's text kept whole (once per batch, CR and PR; the `prs.get` watcher sentence); CR's two keys added to the `config@1` list and its context-limit `status` line added |
| scenario/run_scenario.py | constants after `BACK_NOTES` | both kept: base's `STALE_CLAUSE` (CR-535) and CR's `SHIPPED_LIMITS` |
| topics/watcher-events.md | config and `board wrote` lines | base's wording kept ("said in the mini status's first sentence", no "no tool call"); CR's `context.autocompact`, `context.maximum` added beside `specifying.parallel` |
| board/config_api.py | module docstring | base's (fallback list) merged with CR's (the limits; `context_warnings` in a save's `lines`) |
| board/config_api.py | constants | both: base's `FALLBACK_APPLIES` and `_ids`, CR's `CONTEXT_APPLIES` |
| hub/schemas.py | `LIMITS`, `WAIT_ID`, `WaitId` | CR's four-key `LIMITS`; `WAIT_ID`/`WaitId` dropped, the base moved them to `schemas_base.py` (imported at line 35) |
| playbook/edit.py | module and `edit_surface_file` docstrings | base's fallback list text kept, CR's four limits and `context_warnings` added |
| playbook/edit_text.py | module docstring, `_path` | base's fallback list and its `hosts.<host>.fallback` branch kept; CR's limits named in the docstrings |
| tests/test_board_config.py | `SAVES` | both: base's `fallback` row and CR's `autocompact`, `maximum` rows (the auto-merged `change()` handles all three) |
| tests/test_brief_bytes.py | docstring | base's (CR-520's cut, CR-533) plus the CR's qa-driver clause (CR-548) |
| tests/test_brief_bytes.py | `BRIEF_BYTES` | base's lowered figures kept; qa-driver 3,300 -> 3,500 (measured 3,424; +200, within the +300 allowance of r1-C.md). Measured with `pytest -s tests/test_brief_bytes.py`: cr-driver 8,189 <= 8,200, release-driver 7,559 <= 7,600, stack-driver 7,373 <= 7,400, qa-driver 3,424 <= 3,500 |
| tests/test_board_config_fallback.py (no conflict) | the view's `limits` asserted as exactly two keys | updated to the four keys (not duplicated; the CR's own four-key test stays in test_board_config.py) |

`git grep -nE "115[,_]?000|130[,_]?000" -- skills/ scenario/ docs/ evals/ AGENTS.md` (without
docs/release-notes and evals/results): empty. No resolved file had a BOM, none got one.

## Fast gate

`just check` in the worktree at a37e562d (log: `work/scratch/cr-check-a37e562.log`): **FAIL**,
1 failed, 3394 passed, 39 skipped:

```
FAILED skills/chantier/scripts/cli/tests/test_code_targets.py::test_files_and_functions_are_small_and_the_imports_have_no_cycle
E       AssertionError: src\chantier\hub\schemas.py: over 400 lines
E         src\chantier\playbook\edit.py: over 400 lines
```

Both files sit at exactly 400 lines on the new base (their fallback and CR-535 additions); the CR's
docstrings and `LIMITS` bring them to 402 and 404. Not fixed here: that is a code change, not a
resolution, and this role does not commit. A coder round must shorten both files (for instance
the docstrings this resolution widened) and the fast gate run again.
