## 2026-12-10: CR-601, CR-602, CR-603, CR-604, CR-605, CR-606, CR-607, CR-608, CR-609, CR-610, CR-611, CR-612, CR-613, CR-614, CR-615, CR-616, CR-617, CR-618 (critic: kept 1, dropped 7)

- [project] The long `scenario` gate fails on a loaded machine for reasons unrelated to the change (`gates` units E2/E5, lease hold timing): make those units independent of timing and of event order read after a release, in `scenario/run_scenario.py`.
  evidence: events.jsonl 755 (CR-609), 790 (CR-611), 1242 (CR-617); 3-done/611-add-a-factory-alias-to-chief-of-staff/work/debugger/diagnosis.md; message #388
  home: project tests
  count: 3 CRs
  why not code: it is a code fix
