# CR-706 stacked on CR-705 (`git rebase --onto f4e8ea80 1b846272`)
- Result: done, head adc47a6e8eb0a5b0ab9cdafba5e4a1f1b1e0ebde (a7cc9ca3, 2186874f, adc47a6e); messages kept, no merge commit, tree clean, not pushed.
- Fast gate: not run, on the launching agent's instruction (no `just check`, no tests). AGENTS.md still asks `just check` on this head before the push.
- Passed: `npx tsc --noEmit -p .`; `uv run --no-sync --group requirements python scripts/requirements_log.py --check requirements/tiers/log.md`; `git grep` finds no conflict marker.
- Checked: same file list and same added log lines as before the rebase (1b846272..4d441ba4).
- Not run: tests, walks, `just requirements-ids-check`, CI. The table walks have not run over CR-704's and CR-705's `src/` changes.
open: none

## Commit 1 (was c8534e31, now a7cc9ca3)
### .github/workflows/ci.yml, job `acceptance`
`matrix.group`: all nine groups, table-editing added in e2eGroups.ts order (before lifecycle-sync).
Limits: CR-705's side kept (`diagrams` own limit, 5 min otherwise); its comment gains run 52155229422 and table-editing.

### docs/how-we-test.md, acceptance groups
Both sides' paragraphs kept; the list of groups holds all nine, same order.

### requirements/guidelines/project.guidelines.md, acceptance groups
Same union, same order.

### test/walks/bench.ts
CR-705's structure (`openPreview`, `reopen`, undo, settings) kept. `documentChanges()` added to it: the store listener counts
the opened document's edits and still marks an undo as `reason: "undo"`. An undo counts as a change too.

### requirements/tiers/log.md (no marker: union merge)
The CR-706 heading was joined to CR-705's entry: one blank line added, the check then passes.

## Commit 2 (was 8791dabc, now 2186874f)
### .github/workflows/ci.yml, comment of the `acceptance` limits
This commit's measures (lifecycle-sync 96/56 s, table-editing 77/31 s) merged with CR-705's `diagrams` text and limit expression.

## Commit 3 (was 4d441ba4, now adc47a6e)
No conflict.
