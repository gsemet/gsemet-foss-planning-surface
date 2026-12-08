# CR-580 experiments: where a CR's time goes from the go to ready

Read [04-program.md](04-program.md) first. Then [01-timeline.md](01-timeline.md) (steps and
baseline), [02-gates.md](02-gates.md) (lead A and the split) and [03-agents.md](03-agents.md)
(lead D). Raw logs and data are in `../work/gates/`.

No script changes a tracked file of the repository or writes on the forge (`gh` GET calls only):
each writes its own report and data files. Placeholders: `<changes>` the project's changes folder
in the planning surface, `<code>` a chantier checkout, `<data>` this CR's `work/gates`, `<here>`
this folder, `<surface git>` the planning surface's git folder.

Which CRs count: the records' merged CRs. batch-32's dropped CRs reached no PR; the two merged
ones left out of the median are named under the first tables of `01-timeline.md`.

## The timeline, and the D6 proof on a later batch

```text
python 01-measure.py --changes <changes> --code <code> --out <here> --data <data> \
    --batches 32,33 --earlier 24-31
```

Reads the batch records and the archived CRs' `STATUS.json` and gate logs under `<changes>`, an
`events.jsonl` when `--events` is given, and the forge through `gh`, cached in `<data>`
(`--refresh` reads it again). Writes `01-timeline.md` and `measure.json`. The three `--note`
sentences under the header of `01-timeline.md` were passed on the command line.

For the proof: once the later batch is closed, run it with `--batches <n> --refresh` into another
report folder and another log folder, and without `--events`, so that its go is told by the same
rule as the baseline (the first dated STATUS step). Compare the median and the three guards with
the baseline in `04-program.md`.

## The other figures, in the order they depend on each other

| command | reads | writes in `<data>` |
| --- | --- | --- |
| `python 02-forge-ci.py --code <code> --data <data> --batches 24-33` (`--files-only`: the file lists alone) | the forge; the PR and run lists and `measure.json` of 01 | `forge-jobs.json`, `forge-red.json`, `forge-files.json` (the lists `gh pr list` cuts or leaves out are read page by page) |
| `python 02-time-check.py <code> <data>` | `<code>`; runs each part of `just check`, then the dry run | one log per step, `check-parts-<sha>.tsv` |
| `python 02-analyse.py --code <code> --data <data> --test-log <data>/test-<sha>.log` | the above, the kept gate logs, `<code>`'s tests | `gates-figures.md`, `test-files.tsv` |
| `python 02-gate-records.py --changes <changes> --data <data>` | the batch records, the CRs' `STATUS.json` steps, `measure.json` | `gate-records.md`, `gate-records.tsv` |
| `python 02-scenario-units.py <code> <data>` | `scenario/run_scenario.py`, `gates-figures.md` | `scenario-units.md` |
| `uv run --locked --project <code> python 02-time-dry-run.py <code> <data>/dry-run-cases-<sha>.tsv` | `evals/kit/dry_run.py`, which it runs | `dry-run-cases-<sha>.tsv` |
| `uv run --no-sync --project <code> python 03-agents.py --root <main checkout> --data <data> --record <changes>/5-archives/batches/batch-33.json --briefs <surface git>/chantier/briefs/chantier/batch-33` | `measure.json`; T3 Code's store (read-only) and the agents' transcripts on this machine; the batch's briefs | `agents-figures.md`, `agents.json`, `partition.json` |
| `python 04-whatif.py <data>` | `measure.json`, `partition.json`, `forge-jobs.json`, `forge-runs.json`, `forge-files.json`, `dry-run-cases-*.tsv` | `whatif.md` (the levers, how far the first set holds, the split and its share of a CR's gate and CI time) |
| `python 04-split-misses.py --code <code> --data <data> --test-log <data>/test-<sha>.log` | `measure.json`, `forge-red.json`, `forge-files.json`, `<code>`'s tests (through `02-analyse.py`) | `split-misses.md` (the split's precision cost: the past reds a CR would no longer have met) |

`02-time-check.py` empties `<code>`'s mypy cache to time a cold run. It replaces the checkout and
home folders in its logs; the kept test and dry-run logs were also cleared, after the run, of the
ids and paths that test fixtures hold and of the owner's handle (times and results untouched). A
new run's logs need the same search before they are published. `03-agents.py` only works on
the machine that ran the batch, while the host keeps its records: its figures cannot be rebuilt
from the planning folder alone.
