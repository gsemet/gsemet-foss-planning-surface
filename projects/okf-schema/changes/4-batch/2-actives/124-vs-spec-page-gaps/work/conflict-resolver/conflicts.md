# CR-124 restack onto CR-123

rebase: done, 6740cb9 (on 5bfe42a) -> d9831ec9fe14455d98fd0980f8fa3b0f4c8015f8 (on c3f2234); one commit, no merge commit, tree clean
fast gate: the rules name none (the long gate `just preflight` was not run)
also run at d9831ec: `.venv/Scripts/python.exe -m pytest tests/test_public_specs.py -q -p no:cacheprovider`: 212 passed (exit status not captured; the 95% coverage threshold fails on a single-file run)
also run at d9831ec: `.venv/Scripts/python.exe -m sphinx -q -W -b html docs/source docs/_build/html`: exit 0, no output
open: none

## docs/source/reference/okf-schema-vs-spec.md (one hunk)

- Base (CR-123, c3f2234): added to the bullet "A link that leaves the bundle stops the command", under "Differences kept on purpose": "The `okfreq` commands that load the requirements do the same for a link that leaves `tiers/`."
- CR-124: moves "Differences kept on purpose", "Summary of differences" and "What the linter does" below the `links` section, drops the heading number, and moves that bullet into "Rules stricter than OKF 0.3" as "A link to the outside stops the command".
- Choice: CR-124's order and headings; the base's sentence, same words, added to the moved bullet after "read nothing outside it." The rest of that bullet keeps CR-124's words, rewrapped.
- Check: `git range-diff` shows that this sentence is the only change to the page compared with 6740cb9; the base's only change to the page since 5bfe42a is that sentence.

## Merged by git without conflict

- docs/source/explanation/project-feature-coverage.md, docs/spec/okf-rec.md, tests/test_public_specs.py: changed by both sides; not reviewed line by line beyond the range-diff's first part and the test run above.

## To know for the next checks

- Check C9 of the specification (`origin/main...HEAD` empty under src, skills, examples, requirements) now also shows CR-123's files; compare with the CR's base c3f2234 instead.
