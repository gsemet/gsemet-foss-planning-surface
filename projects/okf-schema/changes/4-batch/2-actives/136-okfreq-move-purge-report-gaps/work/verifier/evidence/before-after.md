# CR-136 before and after

Before is the base, `727a8bf7279c914ba8100b63242fa5dc6ace7e32`. After is the head,
`0223a196196ab1d926ce67d63a5361fba54610e8`. Each pair is the same commands on two copies of one
disposable project. Text only, no screenshot.

| Pair (`-before.txt` / `-after.txt`) | Commands | What it shows |
| --- | --- | --- |
| `c1-outside-folder` | `move` preview, `purge` preview | Head names each scope whose `source_dirs` has a folder outside the project; base says nothing. No path is printed. |
| `c2-move-other-case` | `move --yes`, `(?i)` pattern | Base leaves the lowercase marker and lists nothing; head rewrites the marker and lists the lowercase mention, which stays. |
| `c4-purge-other-case` | `purge` preview, `(?i)` pattern | Base lists no citation; head lists the marker and the mention written in another case. |
| `c5-w008` | `move` preview | Head announces the `W008` that the move adds. |
| `c6-definitions` | `move --yes` | Base leaves five definition paths broken without a word; head computes four and lists the one after a tab. |
| `c8-leading-commas` | `purge --yes` | Base leaves a line with only a comma; head does not. |

## Reproduce

1. In `work/scratch/verifier/`, make `base/` and `head/`: in each, `git archive <SHA> src tests
   pyproject.toml`, then a file `src/okf_schema-0.22.0.dist-info/METADATA` with the name
   `okf-schema` and the version `0.22.0`. Make an empty `tmp/` and `projects/`.
2. From `probe/`, run `uv run --no-project --python 3.12 --with ruamel.yaml --with jsonschema
   --with click --with pyjson5 --with pygments python evidence.py`.

The script rewrites the pairs here.
