## Description

Depends on #107: merge it first. Until it merges, the diff of this pull request against `main` also shows its changes; this description covers only the changes added on top of it.

After requirements were renumbered or merged, one command now shows that no trace evidence was lost. Keep the output of `okfreq trace --json` from before and from after, write which old ID became which new ID, and run:

```console
okfreq trace-compare BEFORE AFTER --mapping FILE
```

It compares, for each requirement, the implementing, testing and accepting files, the number of markers per verb and the scenario fragments (`#S<n>`), and lists the requirements that came or went outside the mapping. The command writes no file.

| Exit code | Meaning |
|---|---|
| 0 | Nothing is lost or gained |
| 1 | Differences, one line each |
| 2 | Unusable input, one `Error:` line |

- The mapping is a flat JSON or YAML file, `old ID: new ID`. Several old IDs may map to one new ID; `null` is a requirement purged with no replacement.
- `okfreq trace --json` gains one key, `marker_counts`, written last, with an entry for every requirement. The other keys do not change.
- A trace made by an older version has no counts and is refused: check out the earlier commit and trace it again with this version.
- Docs, the `okfreq` skills, a new requirement and the showcase cover the command.

The scaffold guidance and default configuration, `README.md` and the two `okf-rec` pages do not change: this is a check run when needed, not an authoring rule, and what those pages say about `trace` stays true.

## Type of Change

- [ ] Bug fix
- [x] New feature
- [ ] Breaking change
- [ ] Documentation update
- [ ] Refactoring

## Checklist

- [x] I have run `just preflight` and all checks pass (at 10f3141)
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [x] My changes generate no new warnings (at 10f3141)

## Test plan

- [x] New tests in `tests/test_okfreq_trace_compare.py`; the command and `marker_counts` do not exist without this change
- [x] Local gate at `10f3141`: `just preflight`: pass
- [x] Review: approved at `10f3141`
- [x] Verified at `10f3141`: real `okfreq trace --json` outputs from before and after this change, each result line and error case, and the shells available on Windows
- [x] CI at `10f3141`: `preflight` 3.12 and 3.13, `macos` and `cross-platform (windows-latest)` pass; the two publishing jobs are skipped

## Blast radius

One new command and one added JSON key. A plain revert restores the previous behaviour.

Grade: 1

## Autonomous decisions

- The counts are kept per verb and per fragment, so two tests moved from `#S1` to `#S2` are seen although the total is the same. A gain is a difference as much as a loss.
- An old ID still in the bundle afterwards is accepted while it has no marker left.
- A mapping that names an ID absent from the before file is unusable input (exit 2).
- The `N mapped` of the OK line counts the entries of the mapping, `null` ones included.
- A character the output encoding lacks is printed escaped instead of failing the command.

## Known gaps

- Links are compared, not test results, nor the text, lifecycle or relations of requirements.
- Markers that name an unknown ID are not compared, and a folder missing from both scans is not seen.
- A merge that renumbers scenarios shows differences.
- The local `just preflight` ran on Windows only; Linux and macOS are covered by CI alone.
- No Linux, macOS or PowerShell 7 shell was used to save a trace by hand: reading the UTF-8 file they save is tested from written bytes.
- The version history in the docstring of `marker_scan` has several 0.22.0 entries, one from this change and the others from earlier changes.

## Internal references

- CR-125, batch-03.
