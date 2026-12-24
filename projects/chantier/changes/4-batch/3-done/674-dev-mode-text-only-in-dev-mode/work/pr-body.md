## Summary

`chantier help sync` printed the instructions for syncing chantier's own checkout to every project that asked for the topic. Those instructions are only useful in chantier's dev mode. They are now printed there only.

## Deliverables

| `help sync` | `topics/main-checkout.md` | `sync-checkout.md` |
|---|---|---|
| Dev mode (chantier's checkout, on the chantier project) | printed whole | printed whole |
| Plugin mode (any other session, or no project found) | printed whole | one line saying it is for dev mode only |

The plugin-mode output is about 4 KB smaller: 7,259 bytes in dev mode against 3,298 in plugin mode, measured on Windows at `c034d63`.

## Blast radius

One command's output changes. A plain `git revert` restores the previous behaviour. The new reading form in `topics.json` is used by one topic.

Grade: 1

## Autonomous decisions

- Only `sync-checkout.md` becomes dev-only. The short dev-mode sentences in shared pages stay: each states its own condition, and some also tell other projects what to do.
- `sync-checkout.md` keeps its path and its text, which skills and documents name.
- The mode is the one the CLI already applies, with no new flag or environment variable.
- Plugin mode prints one line rather than nothing, so a session in the wrong mode can see what it lacks.
- When the project cannot be found or read, or the choice is ambiguous, `help` takes plugin mode and does not fail.

<details>
<summary>Details</summary>

## Changes

- `commands/help.py`: a topic reading may be `{"dev": "<file>"}` or `{"dev": "<file>#<heading>"}`, checked at load like the others. The project is looked up read-only, once, and only when a requested topic has such a reading.
- `references/topics.json`: the second reading of `sync` takes that form.
- `CONSTITUTION.md`, `CONTRIBUTING.md` and the command's help text say the same.

## Impacts

A session of another project that runs `help sync` no longer reads the checkout sync instructions. `help` may now read the session's project and git, for a topic with a dev-only reading.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `c034d63`: None: the PR's CI is the pre-push gate
- [x] Evidence: before at `c1505b8` (the new tests fail there), after at `c034d63`
- [x] Review: approved at `c034d63`
- [x] Verified at `c034d63`
- [x] CI green at `c034d63`

</details>

## Internal references

CR-674.
