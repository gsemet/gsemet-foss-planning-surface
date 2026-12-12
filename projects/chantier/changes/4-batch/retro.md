## 2026-12-10: CR-601, CR-602, CR-603, CR-604, CR-605, CR-606, CR-607, CR-608, CR-609, CR-610, CR-611, CR-612, CR-613, CR-614, CR-615, CR-616, CR-617, CR-618 (critic: kept 1, dropped 7)

- [project] The long `scenario` gate fails on a loaded machine for reasons unrelated to the change (`gates` units E2/E5, lease hold timing): make those units independent of timing and of event order read after a release, in `scenario/run_scenario.py`.
  evidence: events.jsonl 755 (CR-609), 790 (CR-611), 1242 (CR-617); 3-done/611-add-a-factory-alias-to-chief-of-staff/work/debugger/diagnosis.md; message #388
  home: project tests
  count: 3 CRs
  why not code: it is a code fix

## 2026-12-11: CR-619, CR-620, CR-621, CR-622, CR-623, CR-624, CR-625 (critic: kept 1, dropped 2)

- [chantier] Each 30 minute expiry of the Foreman's watcher costs wakes that carry no news at a large context: the expiry notice, then three start lines of the re-armed watcher. A watcher started with `--after` for the same session could print nothing until it has an event.
  evidence: Foreman T3 thread of batch-35, six "Routine start lines" turns between 14:02 and 16:32 on 2026-12-11; STATUS.md: Foreman 205 wakes, 166,780 tokens of context on average
  home: CLI
  count: every T3 Code Foreman session
  why not code: it is a code fix

## 2026-12-12: CR-626 to CR-633 (critic: kept 0, dropped 2)

(no point kept)
