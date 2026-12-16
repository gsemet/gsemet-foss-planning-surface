# Diagnosis: scenario "stack (github)" steps 1-4 (CR-637 at 8f867cd4)

Cause: this CR's rename. The class `Hub` in `chantier/forge/cycle.py` became `ForgeReader`, but `hub_cycle()` in
`scenario/run_scenario.py` (lines 8789-8790) still runs a subprocess with
`from chantier.forge.cycle import Hub` / `Hub(Repo.find()).cycle(...)`.
Evidence: transcript line 5063: `ImportError: cannot import name 'Hub' from 'chantier.forge.cycle'`
(check "the forge reader's cycle ran against the fake forge" fails). No `merged@1` line is then written, so the
later `take`/`handoff` steps (1, 1, 2, 4) print the branch of a, and step 3 follows. Not environmental, not pre-existing.

Fix: in `scenario/run_scenario.py` `hub_cycle`, replace
  "from chantier.forge.cycle import Hub\n" -> "from chantier.forge.cycle import ForgeReader\n"
  "Hub(Repo.find()).cycle(time.monotonic())\n" -> "ForgeReader(Repo.find()).cycle(time.monotonic())\n"
(optionally rename `hub_cycle` to `forge_cycle`). No other `Hub` import of the package remains in scenario/ or src/.
