# CR 592: how to replay the complex-document performance campaign

## Place the files

Check out commit `c0d08b2fbf665b5f54eb7c2d3c3d2ddf57bacdfa`, then copy:

| File here | Path in the checkout |
|---|---|
| `01-perfComplexDocument.ts` | `test/probe/perfComplexDocument.ts` |
| `02-perfComplexMeasure.ts` | `test/probe/perfComplexMeasure.ts` |
| `03-perfComplex.ts` | `test/integration/perfComplex.ts` |
| `04-perf-complex.mjs` | `scripts/perf-complex.mjs` |

Two existing files need a small edit.

`test/integration/realInput/run.ts`: import the scenario beside the other `perf` imports and add it to
the scenario table, beside `"perf-547"`:

```ts
import { scenarioPerfComplex } from "../perfComplex";
// ...
      "perf-complex": () => scenarioPerfComplex(browser, page),
```

`test/shared/hangWatchdog.ts`, `stepBudgetMs`: give the scenario the long step budget.

```ts
["stress", "toc-loop", "perf-complex"].includes(environment.STUDIO_REAL_INPUT_SCENARIO ?? "")
```

## Needs

- Windows with an unlocked, unused screen: the journeys use the real mouse and keyboard of a
  VS Code window (the process tree is read with `Get-CimInstance`).
- `just dev` once in the checkout (Node 24, dependencies, the test VS Code).
- A quiet machine. The runner waits before each launch until the processor load stays under 20 %
  (at most 30 minutes) and records the wait and the load in `launches.jsonl`.

## Commands

```sh
node scripts/perf-complex.mjs                    # compile, bundle, 3 x 500 kB, 3 x 2 MB, session
node scripts/perf-complex.mjs journeys 2m        # the three launches of one size
node scripts/perf-complex.mjs one 2m-nesting-1 '{"size":"2m","variant":"nesting","journeys":["open","comment","type","live"]}'
node scripts/perf-complex.mjs one 2m-profile '{"size":"2m","variant":"mix","journeys":["open","comment","type","live"],"profile":true}'
node scripts/perf-complex.mjs one session '{"size":"500k","variant":"mix","journeys":[],"session":true,"sessionMinutes":10,"restSeconds":120}'
```

`size` is `500k` or `2m`; `variant` is `mix`, `diagrams`, `nesting` or `comments`; `journeys` takes
`open`, `scroll`, `select`, `comment`, `type`, `live`. All but the first command need
`npm run compile` and `npm run bundle` first.

## Outputs

`out/reports/perf-complex/<name>.json` (samples, median, p95, memory, CPU, document counts and
SHA-256) and `<name>.log` (one line per sample), plus `launches.jsonl` (load before and after,
duration, exit code of every launch).

## Pooled figures

Copy `06-aggregate.py` to `scripts/perf-complex-aggregate.py` and run
`python -I scripts/perf-complex-aggregate.py`: median and p95 of the samples of the launches of each
group. The launch names it expects are those of the campaign (2 MB editing: `2m-mix-edit-4` to `-6`,
run with `"journeys":["type","live"]`; variants: `2m-<variant>-1` to `-3`).

## The documents alone

`node out/test/probe/perfComplexDocument.js <folder>` writes the five documents and prints their
counts and SHA-256. The generator is seeded: a second call writes the same bytes.
