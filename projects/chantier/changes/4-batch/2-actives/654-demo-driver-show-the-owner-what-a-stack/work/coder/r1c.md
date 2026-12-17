# CR-654 round 1, coder C (integration)

Nothing committed.

- Card heading: `references/demo-driver.md` first line now `# Demo Driver` (matches `roles.yaml` reply and the other Driver cards).
- `test_card_homes.py` back to 395 lines: the demo block (DEMO pins, trigger/heading test, no-live-file test) moved unchanged to `tests/test_demo_driver.py` (316 lines); heading check now `startswith("# Demo Driver")`; `git`/`ROOT` use `PLUGIN_ROOT`. HOMES rows for topic `demo` and card `demo-driver.md` stay in test_card_homes.
- Quiz `evals/quiz/demo-driver/floor-8-demo-driver-capture.json`: id and role were already `demo-driver`; text says "Demo driver". Nothing left to rename.
- `git grep -i demo.explorer` outside release-notes, proofs, results: only `roles.yaml` `gone:` entry (tracked); the tests that name it (`test_demo_driver.py`, new, untracked, plus other tests) are the declared data's tests.
- AGENTS.md 16,810 bytes (cap 18,000 / 500 lines). TOPICS_TOTAL measured 381,269 (cap 381,300); REFERENCES_TOTAL cap 719,900 unchanged, test passes.
- Gates: `just roles` pass; `just lint` pass; `just check-changed chantier/batch-36/cr-652-griller-shows-more-mocks-in-the-current-`: 4686 passed, 39 skipped; release-notes ok.
