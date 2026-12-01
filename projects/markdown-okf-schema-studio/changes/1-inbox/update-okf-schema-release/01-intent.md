# Move the requirements tooling to okf-schema 0.19.0

The owner released okf-schema 0.18 and then 0.19.0 (2026-11-26). The project still asks
`okf-schema>=0.18.1` in the `requirements` dependency group of `pyproject.toml`, and `uv.lock` pins
0.18.1. See `intake/request.md`.

Wanted: the project runs its requirement checks (`okfreq` through `just requirements-*`) on the
latest okf-schema release at the start of batch-11, 0.19.0 (`02-answers.md`), with nothing else in
the dependency set moved. The owner expects no particular impact; the change confirms this with the
project's own gates and states what 0.19.0 does to the requirements bundle.
