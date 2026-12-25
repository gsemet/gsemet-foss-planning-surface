## Summary

Every agent re-reads the project's `AGENTS.md` at each call. Two of its bullets ("no setup" and "one Python package") made up more than half of it, and few changes need their detail. That detail now lives in `CONSTITUTION.md`, which has the same rank and is read by section. No rule changes.

## Deliverables

The two bullets that stay in `AGENTS.md`:

> - The plugin must work with no setup. Before you add or change a configuration file or key, a file or setting that chantier (or an agent for it) writes, a use of the network or a tool to install, read `CONSTITUTION.md`, "No setup, the files written and the network".
> - The CLI is one Python package, run by one method, and stays portable (POSIX and Windows, UTF-8 everywhere). Before you sync the checkout, run chantier by any command but the `$CHANTIER` you were given, or change the launcher, the launch modes, `pyproject.toml`, `uv.lock` or a dependency, read `CONSTITUTION.md`, "The package and how it runs".

`AGENTS.md`, counted with LF line ends: 16,914 bytes before, 8,084 after.

## Blast radius

The project's own rules and the texts that pointed at them. An agent could change what the CLI writes, or how it runs, without opening the section; the review of the project's rules is what catches that. A plain `git revert` restores the previous files.

Grade: 1

## Autonomous decisions

- The size limit on `AGENTS.md` in the tests goes down from 18,000 to 10,000 bytes, so the file cannot grow back unnoticed.
- `docs/protective-rules.md` quoted `AGENTS.md` for a moved sentence, so it now names the new section.
- The new test has its own file: `test_help_topics.py` is close to its line limit.

## Known gaps

- The introduction of `CONSTITUTION.md` sums up when to read the package section in fewer words than the bullet in `AGENTS.md`, which lists every case, syncing the checkout included.

<details>
<summary>Details</summary>

## Changes

- `CONSTITUTION.md`: two new sections, "No setup, the files written and the network" and "The package and how it runs", in the index too, and named in the introduction. The text is moved word for word; the only wording edits are three "see `CONSTITUTION.md`", which now name the section of that file.
- `AGENTS.md`: the two short bullets above, and the pointer in "The CLI's scope" now names the new section.
- `evals/README.md`, `CONTRIBUTING.md`, `launcher.py` (docstring) and `docs/protective-rules.md` point at the new home.
- Tests: the ones that read the moved words now read them in `CONSTITUTION.md`; a new test checks that each section name in `AGENTS.md` is a heading and an index line of `CONSTITUTION.md`.

## Human decisions

- The detail moves to `CONSTITUTION.md` and two short lines stay, each saying when to read its section.

## Impacts

An agent that touches configuration, written files, the network or the way the CLI runs now reads a section of `CONSTITUTION.md`. No behaviour of the CLI changes.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `f9f9156` (carried from `59ecf6a`): `just scenario` on Windows, passed. The other checks are the PR's CI, which is the pre-push gate
- [x] Evidence: before at `35cb2da` (carried from `b0979ff`, same tree), after at `f9f9156` (carried from `59ecf6a`)
- [x] Review: approved, at `f9f9156` (carried from `59ecf6a`)
- [x] Verified at `f9f9156` (carried from `59ecf6a`)
- [x] CI green at `f9f9156`

</details>

## Internal references

CR-680, batch-37, at the bottom of its stack. Study `study-fuse-command-sequences`, proposal 4.
