# Move the requirements tooling to okf-schema 0.19.0

The project checks its requirements bundle with `okfreq`, a command of the Python package
okf-schema. This change moves that package from 0.18.1 to 0.19.0, the latest release on PyPI at the
start of batch-11, and changes nothing else in the dependency set. The bundle, its schemas, the
vendored okfreq skills and the extension's code stay as they are.

Base: `origin/main` at `0e7bcf5f` (2026-12-01). Every file below is described as it is there.

## Goal

- `pyproject.toml` asks `okf-schema>=0.19.0`, and `uv.lock` pins okf-schema 0.19.0
  (`02-answers.md`, item 1 and the 2026-12-01 note: "the latest release at the start of the next
  batch, at least 0.19.0"; 0.19.0 is that release).
- `just requirements-lint`, `just requirements-update`, `just requirements-report` and the gate
  pass on 0.19.0 with no change to `requirements/` other than the log entry below.

## Where okf-schema is pinned

- `pyproject.toml`, `[dependency-groups]`, line 10: `requirements = ["okf-schema>=0.18.1"]`. It is
  the only declaration. No other group, script or workflow names okf-schema.
- `uv.lock`: the `[[package]] name = "okf-schema"` entry (version 0.18.1, its sdist and wheel
  hashes) and, under the project's `[package.metadata.requires-dev]`, the line
  `requirements = [{ name = "okf-schema", specifier = ">=0.18.1" }]`.
- The `justfile` reaches it only through `okfreq := env("STUDIO_OKFREQ", "uv run --no-sync --group
  requirements okfreq")` (line 5), used by `requirements-lint`, `requirements-update`,
  `requirements-report-json` and `requirements-report`. `check` runs `requirements-lint`;
  `ci-static` runs `check` and `requirements-report`; `site-assemble` runs `requirements-report`.
- Not involved: `sphinx/` (no okf_schema import), `scripts/` and `test/` (no okf_schema import;
  `scripts/check_main_paths.py` runs in the `requirements` group but reads the files itself),
  `.github/workflows/` (they call the just targets), and `src/` (the extension reads schemas from
  the bundle it opens, not from the Python package).

## What 0.19.0 changes compared with 0.18.1

From the GitHub release v0.19.0 of gsemet/okf-schema and the compare `v0.18.1...v0.19.0`
(8 commits). Its dependencies are unchanged (`click>=8.0`, `jsonschema>=4.23.0`, `pyjson5>=1.6.0`,
`ruamel-yaml>=0.18.0`, Python `>=3.10`), so the lock needs no other package moved.

- New command `okf-schema trust`; `show_bundle` gains `raw`. Not used here.
- Breaking: `okf-schema show` prints the file byte for byte, drops its `trust:` and `stale:` lines,
  and no longer parses the file. Not used here (no `okf-schema show` in the repository).
- Breaking: validation reports broken links in `index.md` and `log.md` as W2, so
  `validate --strict` can start failing; `okfreq validate` reports them too. This one reaches the
  bundle (see below). The project never passes `--strict`.
- Fixes: `okf-schema index` subdirectory summaries, links with an anchor or percent-encoding no
  longer reported as broken, the trust tier counts every OKF 0.2 actor form, W10 wording. The
  bundle's 17 `verified.by` values are all `human:<id>`, so their tier is unchanged.
- The packaged okfreq material is unchanged: `okfreq install-skills` (`okfreq`, `okfreq-gardening`,
  `okfreq-setup`) and `okfreq init` write identical files from 0.18.1 and 0.19.0. Only the
  packaged `okf-schema` and `okfkb-record-findings` skills and the okfkb `Base.schema.yaml`
  description text changed; the project vendors none of them.

## Measured effect on the bundle

The Spec-writer ran okfreq 0.18.1 and 0.19.0 (`uvx --isolated --python 3.12`, the dependency
versions of `uv.lock`) on an export of `0e7bcf5f`, read-only:

| Command (as in the `justfile`) | 0.18.1 | 0.19.0 |
| --- | --- | --- |
| `okfreq validate requirements --check-links --project-root .` | exit 0, 1231 requirements, 0 errors, 26 warnings | exit 0, 0 errors, 35 warnings |
| `okfreq lint requirements --check --check-links --project-root .` | exit 0 | exit 0, same 9 extra W2 |
| `okfreq update-coverage requirements --check` | exit 0, nothing would change | exit 0, "0 indexes would change", "0 requirement OKF projections would change" |
| `okfreq lint requirements --prose --check-links --project-root .` | exit 0 | exit 0, same 9 extra W2 |
| `okfreq generate-report` (JSON and Markdown) | | identical apart from `generated_at` and the tool `version` field |
| `okfreq trace requirements --json`, `okfreq status requirements` | | byte-identical |

The 9 new warnings are all W2 on the two file kinds 0.19.0 now checks, and all are link examples
written inside inline code, the same pattern that already gives the 26 W2 warnings of 0.18.1 on
SwRS bodies (PALETTE-004, -092, -109, -203, -264 and others):

- `requirements/tiers/log.md`: 2 x `path`, 1 x `url` (the image, title and text link examples of
  older entries, around lines 2138 and 2201).
- `requirements/tiers/swrs/palette-slash/index.md`: 2 x `path`, 3 x `url`, 1 x `name`, the
  generated summaries of SwRS-MDOKFSTUDIO-PALETTE-004, -092, -203 and -264.

No just target fails on a warning, so the gate stays green with no change to the bundle.

## What changes

### `pyproject.toml`

- Line 10: `requirements = ["okf-schema>=0.19.0"]`. Nothing else.

### `uv.lock`

- Regenerated by the project's own target, not by hand and not by a bare `uv sync` or `uv lock` in
  the session: after editing `pyproject.toml`, the Coder runs `just dev` in the worktree. Its
  `uv sync --group docs --group release --group requirements` sees the new specifier and re-locks,
  keeping every other locked version.
- The resulting diff of `uv.lock` holds only the okf-schema entry (0.19.0, its sdist and wheel URLs
  and hashes) and the `requires-dev` specifier `>=0.19.0`. If it changes more than these lines, the Coder
  does not edit the lock by hand: it stops and reports the extra diff to the Chief of Staff.
- `just update` is not used: it upgrades every npm and Python dependency (`ncu --upgrade`,
  `uv sync --upgrade`), which this change does not ask for.

### `requirements/`

- No requirement, schema (`requirements/tiers/_schema/`), `config.yml` or guideline changes. The
  version mentions in `requirements/guidelines/project.guidelines.md` ("okf-schema 0.17 or later",
  "okfreq 0.18 declares the scenarios") stay true and stay.
- `requirements/tiers/log.md` gets a dated entry under `## <the commit's date>`, in the form of the
  2026-11-25 entry of CR-504's first layer, for example:

  `### okf-schema 0.19.0 for the requirement checks (CR-<n>)`

  Reason: CR-<n>, the owner asked for the latest okf-schema release at the start of batch-11. No
  requirement changes.

  - Bumped okf-schema to 0.19.0 (`pyproject.toml` `>=0.19.0`, `uv.lock` 0.19.0). No requirement,
    schema or `config.yml` change; the packaged okfreq skills and `okfreq init` output are
    unchanged, so `.agents/skills/okfreq*` and `requirements/guidelines/requirements.guidelines.md`
    are not refreshed.
  - 0.19.0 also checks the links of `index.md` and `log.md` (W2): 9 new warnings, all link
    examples in inline code (`log.md`; the `palette-slash/index.md` summaries of PALETTE-004, -092,
    -203, -264), like the existing W2 on SwRS bodies. No target runs `--strict`; nothing fails.

  The entry quotes no Markdown link example, in inline code or not: `log.md` is now link-checked,
  and such an example would add a W2 and change the count of evidence 3.
  `just requirements-update` after the entry must leave the bundle otherwise unchanged.

### Skills, `justfile`, CI, Sphinx, `src/`

- None changes. `.agents/skills/okfreq` and `.agents/skills/okfreq-gardening` stay as they are
  (the packaged copies did not change; their local "Studio benches" note stays).
- No `CHANGELOG.md` line: this is a `build` change, and the `## Unreleased` line is for `feat` and
  `fix` pull requests (pull-request guideline, "CHANGELOG line").
- The writing skill `skills/writing-for-markdown-okf-schema-studio/` is not touched: no rendered
  syntax changes.

### Commit

One commit, type `build`, no scope (allowed-scopes guideline), for example
`build: move the requirement checks to okf-schema 0.19.0`, with the project's trailer form.

## Out of scope

- Removing the 35 W2 warnings (the 26 old ones or the 9 new ones). They do not fail any gate,
  stay in this CR and are explained in the pull request; no follow-up is filed now (`02-answers.md`,
  2026-12-01 rulings, item 1).
- Adding `--strict` to any okfreq call.
- Any other dependency upgrade, npm or Python.
- Using the new `okf-schema trust` command or `show_bundle().raw`.

## Evidence

The Coder records each command and its output in the CR's evidence:

1. `git diff origin/main -- pyproject.toml uv.lock` shows only the specifier and the okf-schema
   entry (0.19.0).
2. `uv run --no-sync --group requirements python -c "import importlib.metadata as m;
   print(m.version('okf-schema'))"` prints 0.19.0 in the worktree (okfreq has no `--version`).
3. `just requirements-lint`: exit 0; its `okfreq validate` line reads `1231 requirements, 0
   errors, 35 warnings` (or the count at the head under test), and every new warning is a W2 in
   `index.md` or `log.md` as listed above. A W2 or any other finding not explained by the list is
   reported, not hidden.
4. `just requirements-update`: exit 0, then `git status --short requirements/` shows only
   `requirements/tiers/log.md`.
5. `just requirements-report`: exit 0; `out/reports/requirements/requirements-report.json` has
   `generated_by.version` 0.19.0; `okfreq status requirements` output matches the one on `origin/main`.
6. `just preflight` passes (on Windows the static stage); the pull request's CI is green, with
   `ci-static` on Linux and Windows.

## Rulings of 2026-12-01 (`02-answers.md`)

1. The W2 warnings (26 old, 9 new) stay in this CR. The pull request body explains them (link
   examples in inline code, now also read in `index.md` and `log.md`); no follow-up is filed now.
2. The dated entry in `requirements/tiers/log.md` stays, as for the 0.18.1 bump.
