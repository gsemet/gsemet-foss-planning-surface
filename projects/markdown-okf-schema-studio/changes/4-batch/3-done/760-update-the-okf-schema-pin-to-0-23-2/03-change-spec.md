# Update the okf-schema pin to 0.23.2

## Goal

The project checks its requirements with okf-schema 0.23.2, the current release, instead of 0.23.1. It is a [bug-fix release](https://github.com/gsemet/okf-schema/releases/tag/v0.23.2) with no change of command, option or report format. The requirement checks and the requirements report give the same results as before.

One pull request, type `build` with no scope, in the running batch batch-16.

## What changes

1. `pyproject.toml`, group `requirements`: `okf-schema[diagrams]>=0.23.1` becomes `okf-schema[diagrams]>=0.23.2`.
2. `uv.lock`: updated with `uv lock --upgrade-package okf-schema==0.23.2`, never by hand. Expected difference, tried on a copy of `main` e1b587186: four lines, which are the minimum version the project asks for, and the version, the sdist and the wheel of okf-schema. Both releases have the same dependencies, so no other package moves; if one does, stop and report.

Then install the locked version with `just dev` and run `just requirements-update`. It is expected to change no file; if it changes one, stop and report.

Nothing else changes:

- **Fixtures and tests**: the request warns about a fixture that compares the exact `index.md` of a fresh `okfkb init`, which now holds the `okf:index` zone. There is none: no test, script, recipe or CI job of this repository runs `okfkb`, or `init` of `okf-schema`. The word `okfkb` in `test/` is only sample text.
- **`CONTRIBUTING.md`**, "Dependency Updates", names "okf-schema 0.23": still right.
- **`CHANGELOG.md`**: no line. okf-schema is a development tool and is not in what ships.
- **`requirements/`**, `requirements/tiers/log.md` included: no requirement changes.

## What 0.23.2 fixes, and its effect here

| Fix in 0.23.2 | Effect on this project |
| --- | --- |
| A new knowledge base from `okfkb init` or `okf-schema init --pattern kb` passes `okfkb update --check` at once | None: neither command is used here |
| `okfkb update` and `okf-schema index` no longer crash on a file or folder name that is not valid Unicode, nor do link moves and path suggestions | None seen: the results on this bundle are the same |

Both versions were run on `main` e1b587186, without changing a file:

| Command | 0.23.1 | 0.23.2 |
| --- | --- | --- |
| `okfreq validate requirements --check-links` | passes | passes |
| `okfreq lint requirements --check --check-links` | passes, nothing to change | the same |
| `okfreq update-coverage requirements --check` | passes, nothing to change | the same |
| `okfreq generate-report` (JSON and Markdown) | reference | the same, except the date and the tool version |
| `okfreq trace --json` | reference | the same file |

The pages of the requirements site were not compared; C4 covers them.

## Decisions of the owner

- No grill question was asked. The owner's words: "Fini les CR, les dependabot etc fini tout".
- Destination: the running batch batch-16.
- Behaviour follows what the shipped product already does; a point that needs a product decision is an open question. There is none here.
- From the request: not urgent, and after 1.19.0. The v1.19.0 release was published on GitHub on 2027-01-01.

## Out of scope

- Any other dependency. The change request "Update the dependencies Dependabot cannot update by itself" also changes `pyproject.toml` and `uv.lock`: whichever of the two is rebased second runs its lock command again instead of merging the lock by hand.
- Any change under `src/`, `test/` or `requirements/`.
- The copies of the okfreq skills and guidelines in `.agents/skills/` and `requirements/guidelines/`: no skill or guideline file changed between the two releases.

## Evidence

- **C1**: the pull request changes `pyproject.toml` and `uv.lock` only, and in `uv.lock` only the four lines named above. `uv lock --check` passes.
- **C2**: `just requirements-lint` passes with 0.23.2 installed, and `just requirements-update` leaves the working tree unchanged.
- **C3**: the JSON report of `just requirements-report`, made with 0.23.1 and then with 0.23.2 on the same base, differs only by its date and the version of the tool, which reads 0.23.2.
- **C4**: the CI job `viewer-graph` of the pull request passes: it builds the pages of the requirements site with the new version and tests them in Chromium.
- **C5**: `just check` passes once on the rebased head, and the pull request CI is green at that commit. The visual jobs run too, because `pyproject.toml` and `uv.lock` are in `scripts/visual-scope-paths.txt`.

## Questions for the Site Manager

None.
