# CR-640 round 1, coder C (cards, docs, evals, scenario, pinned-phrase tests)

## Bytes (blob size at HEAD, LF, vs worktree now; `git show HEAD:<f> | wc -c` / `wc -c`)
| file | before | after |
| --- | --- | --- |
| references/verifier.md | 6084 | 6078 |
| references/inspector.md | 3242 | 2841 |
| references/topics/cr-path.md | 10290 | 10150 |
(The investigation's 6136/3271/10358 were CRLF working-copy sizes.)

## Checklist
- inspector.md: pr-body audit, `pr-body.md:` item prefix go; repeat-pass delta rule: done
- verifier.md: discipline (never run suite/fast gate/CI-owed check, way out), images once, delta pass, description only in its pass: done
- cr-path.md (A round, FIX-REQUIRED, record line, Commit/push/PR, closing step 2, last bullet): done. Uses `--pass matrix|description|image`; the inspector reply is saved "in `<work folder>/inspector/`" (generic; B's brief names the exact path: align if it differs)
- review-step.md, pr-audit.md (item 10, Driver only), pr-template.md (no drifting figure): done
- topics: conflicts (both bullets), handback-refused, retake (clean move + Q18 line), retake-notes (folded), stack-record, stack-changes, verifier-delta-matrix (base-only change no longer touches a claim), study-pr, pr-extras, pr-images, verifier-before-after: done
- docs/gates.md, SCORECARD C7 and J8, scenario/README.md carry line, docs/use-cases.md: done
- J8 quiz replaced: `J8-cr-driver-fix-required-code.json` (git mv + new case)
- CONTRIBUTING.md: one place found (pr-pr-audit.md line, "the list the Driver audits it against"); the "two places" did not turn up a second one by grep for pr-audit/Inspector/pr-body/description: open point
- scenario/run_scenario.py: no text states the old rule (its `closing: description pass VERIFIED at <sha7>` check still holds); no change
- cr-driver.md, pruning-driver.md, ci-*, lost-context, restart, dry_run.py: read, old rule not stated; no change
- tests: test_cr_path.py, test_help_topics.py pinned phrases updated. test_handback_text.py needed none.

## Gates
- pytest tests/test_cr_path.py test_help_topics.py test_handback_text.py: 73 passed
- plus test_card_homes, card_names, driver_prompt, help_pages, plugin_files, rebase_rules, step_folds, roles_data, eval_audit_readers, host_rows, reload_rules, playbook_layers, brief_bytes: 383 passed, 1 failed:
  test_brief_bytes[verifier]: 9189 > 8900. My card shrank (6084 -> 6078), so the growth is from the brief code (B: the "checks not its own" facts / delta block). B must trim or raise the figure.

## Open
- verifier brief over its byte figure (B's part).
- CONTRIBUTING.md second place not found.
