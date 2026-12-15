# chore(deps)!: drop Python 3.10 and 3.11, clear dependency alerts

Code described: `origin/main` ced5465. Decisions: `02-answers.md` (dep-alerts-Q1 to Q4).
Short name: `dep-alerts`. Destination: running batch batch-02.

## Goal

Close the 9 dependency alerts that GitHub reports on `main`. To do that, the project stops
supporting Python 3.10 and 3.11, then updates `soupsieve` and `urllib3` in `uv.lock`.

The two go together because the fixed `soupsieve` versions need Python 3.11.5 or later. While the
project supports 3.10, the lock file must keep a vulnerable version for it, and 3 of the 9 alerts
stay open.

What users see:

- `okf-schema` needs Python 3.12 or later from the next release.
- On Python 3.10 or 3.11, installers keep offering 0.19.0, the last release that supports them.
- The alerts themselves never reached installed users. Both packages come only from the `dev`
  group, for the documentation build (`furo` → `beautifulsoup4` → `soupsieve`, and `sphinx` →
  `requests` → `urllib3`).

## Decisions

| Answer | Decision | Where |
|---|---|---|
| Q1 | Update `soupsieve` and `urllib3` with `uv lock --upgrade-package`; preflight green; the 9 alerts close. | Section 2 |
| Q2 | Only this fix: no new check. | Out of scope |
| Q3 | Stop supporting Python 3.10 and 3.11; require 3.12 or later; one `soupsieve` version in the lock. | Sections 1 and 2 |
| Q4 | One CR for both, naming every surface to change. | Sections 1 to 7 |

## The alerts

Open alerts read on 2026-12-15, all on `uv.lock`. The target versions are `soupsieve` 4.1.5 and
`urllib3` 2.8.1.

| Alert | Package | Severity | Vulnerable versions |
|---|---|---|---|
| 1, GHSA-j934-xhv5-fg8f | soupsieve | moderate | < 2.9.0 |
| 2, GHSA-gjv8-xp57-g29c | soupsieve | moderate | < 2.9.0 |
| 3, GHSA-8988-9cw3-xx77 | urllib3 | high | >= 1.26.0, < 2.8.0 |
| 4, GHSA-vxq7-64xx-v4gw | urllib3 | high | >= 1.10.3, < 2.8.0 |
| 5, GHSA-gh4c-6fx4-qh6g | urllib3 | moderate | >= 2.6.2, < 2.8.0 |
| 7, GHSA-4j63-6c4x-wfg4 | soupsieve | moderate | <= 2.9.2 |
| 8, GHSA-mmhr-3c5m-f64f | soupsieve | high | < 4.0.0 |
| 9, GHSA-7g44-g9rc-x53w | soupsieve | moderate | >= 0.4, <= 2.10 |
| 10, GHSA-6655-6qjp-jx7x | soupsieve | high | <= 2.10 |

## What changes

Sections 1 to 4 were tried on a disposable copy of ced5465 (Windows, Python 3.12.10, uv 0.13.6).
With sections 1, 2 and the `datetime.UTC` rewrites of section 3, `just preflight` passed: 1584
tests passed, 12 skipped, coverage 95.77%. After the fraction workaround was also removed, the two
test files that cover it passed (218 tests).

### 1. `pyproject.toml`

- `requires-python = ">=3.12"`.
- Remove the classifiers `Programming Language :: Python :: 3.10` and `:: 3.11`.
- `[tool.ruff]`: `target-version = "py312"`.
- `[tool.mypy]`: `python_version = "3.12"`.

### 2. `uv.lock`

After section 1, from the root of the CR's worktree:

```bash
uv lock --upgrade-package soupsieve --upgrade-package urllib3
```

Expected result:

- `soupsieve` 2.8.4 becomes 4.1.5 and `urllib3` 2.7.0 becomes 2.8.1, one entry each. Newer versions
  on the day are fine; `soupsieve` must be at least 4.0.0 and `urllib3` at least 2.8.0. The
  hand-back gives the versions obtained.
- Entries that served only Python 3.10 or 3.11 disappear: `exceptiongroup`, `tomli`, and the older
  duplicates of `docutils`, `markdown-it-py`, `myst-parser`, `rpds-py`, `sphinx`,
  `sphinx-autodoc-typehints` and `sphinx-design`. Many wheel lines go too. This is expected.
- No other package gets a new version.

Do not edit `uv.lock` by hand, and do not use `just update`, which upgrades every package.

### 3. Code and tests (`src/okf_schema/`, `tests/`)

With the `py312` target, ruff rule UP017 reports 13 uses of `timezone.utc`. Replace them with
`datetime.UTC`, which `just style` does, in:

- `src/okf_schema/okfkb/finding.py`, `src/okf_schema/okfreq/core.py` and
  `src/okf_schema/validator.py`;
- `tests/test_okf03_rules.py` and `tests/test_okf2_compliance.py`.

**Run `just style` a second time.** The recipe formats before it fixes, so after one run
`tests/test_okf2_compliance.py` is left badly formatted. Local preflight does not notice, but CI
runs `just style-check` and would fail.

In `_parse_instant` (`src/okf_schema/validator.py`), remove the workaround written for Python 3.10:
the comment, the `_FRACTION_RE.sub(...)` line and the `_FRACTION_RE` constant. Python 3.12 reads any
number of fractional digits by itself. On 660 date texts, with 0 to 10 digits and several offsets,
results with and without the line were identical. The existing `fraction` and `past_fraction` test
cases keep covering this. Leave the handling of `Z` and of offsets without a colon as it is.

No command, message or output changes. The comment in `src/okf_schema/api.py` about "Python 3.12
and older" is still true and stays.

### 4. CI (`.github/workflows/ci.yml`)

The `preflight` matrix becomes `["3.12", "3.13"]`. The `cross-platform` job already uses 3.12 and
does not change, nor do `publish.yml`, `release-notes.yml` and `.readthedocs.yaml` (3.13).

No branch setting needs a change: `main` requires no check by name.

### 5. Human and contributor documentation

| File | Change |
|---|---|
| `docs/source/installation.md` | State near the top that Python 3.12 or later is required, and that 0.19.0 is the last release for 3.10 and 3.11 |
| `README.md`, installation section | State that Python 3.12 or later is required |
| `docs/source/tutorials/okfkb-workflow.md`, line 53 | "Python 3.10+" becomes "Python 3.12+" |
| `docs/source/tutorials/okfreq-traceability.md`, line 39 | The same |
| `docs/source/how-to/validate-standalone-files.md`, lines 263 and 278 | `python-version: '3.12'` and `image: python:3.12`; with 3.10 these examples would install 0.19.0 |
| `AGENTS.md`, lines 9, 130 and 172 | "3.10+" becomes "3.12+" |
| `CONTRIBUTING.md`, line 55 | "3.10+" becomes "3.12+" |

`.github/guidelines/python-module-documentation.guidelines.md` line 46 also says "Python 3.10+
typing". It is not changed here: see question 1.

### 6. Agent skills (`skills/`)

Skills are used without this repository's documentation, so they must give the requirement
themselves.

- `okf-schema/SKILL.md`, `okfkb/SKILL.md` and `okfreq/SKILL.md`, section "Installation": state that
  Python 3.12 or later is required.
- `okfreq-setup/SKILL.md`, table "Fixed defaults", row "Install, Python project": add that
  `okf-schema` needs Python 3.12 or later, and that in a project which still supports an older
  Python, uv locks 0.19.0 for those versions beside the current release. A trial with a project on
  `>=3.10` gave exactly that, so the requirements commands should run on 3.12 or later there.

### 7. The other product surfaces

`AGENTS.md` asks for a review of its six surfaces. The pull request gives this result:

| Surface | Result |
|---|---|
| Human documentation | Changed, section 5 |
| Standalone agent skills | Changed, section 6 |
| Scaffold guidance, `src/okf_schema/data/` | Unaffected: nothing there names a Python version |
| Own requirements, `requirements/` | Unaffected: no requirement states a Python version and no observable behavior changes. Past entries of `tiers/log.md` that name a Python version are history and stay |
| Concrete examples, `examples/` | Unaffected: nothing there names a Python version |
| Verification: tests, packaging, CI | Changed, sections 1 to 4; `justfile` does not change |

`docs/source/explanation/project-feature-coverage.md` does not change: no feature is added or
removed. The archives in `.github/changes/` are history and stay.

### 8. Release notes: the commit message

The release notes and `CHANGELOG.md` are built from the commits and the diff, so the breaking change
must be announced in the commit that lands on `main`. It follows
`.github/guidelines/git-commit-message.guidelines.md`, which asks for the `!`, a `BREAKING CHANGE:`
section and migration steps. Subject: this specification's title. The section says, in lines of at
most 79 characters:

- Python 3.10 and 3.11 are no longer supported; Python 3.12 or later is required;
- to migrate, install Python 3.12 or later, then reinstall, for example with
  `uv tool install --python 3.12 --upgrade okf-schema`;
- to stay on Python 3.10 or 3.11, pin `okf-schema==0.19.0`.

`cz changelog` was tried with a commit of this form: the text appears under "BREAKING CHANGE" of the
unreleased version. Do not edit `CHANGELOG.md` by hand, and leave its preflight regeneration out of
the CR, as the previous change (ced5465) did.

The `!` calls for a major version at the next release. This adds nothing new: ced5465, already on
`main`, is a breaking change too.

The pull request description lists the alerts expected to close after the merge, and the surface
table of section 7.

## Beside the other CRs of the batch

Changes 107, 108, 109 and 110 were specified while the project supported Python 3.10.

- 107, read at bdf7de3, adds no mention of Python 3.10 or 3.11, and ruff with the `py312` target
  reports the same 13 uses there as on `main`. 108 and 110 had no pushed code to read.
- After each rebase, run check 2 again, since another CR may have added a mention of Python 3.10 or
  3.11, and `just style-check`, since new code may use `timezone.utc`. 110 is the likely one: it
  writes the current UTC time in new files.
- The specification of 109 expects CI on Python 3.10 to 3.13. That holds while 109 merges before
  this CR. If this CR is below it in the stack, its CI runs on 3.12 and 3.13 only.

## Out of scope

- A new check, audit step, recipe or Dependabot configuration (Q2).
- Upgrading any other package.
- Adding Python 3.14 or later to CI or to the classifiers.
- Rewriting code with other Python 3.12 features: only what ruff reports, and the workaround of
  section 3.
- Publishing a release.

## Evidence

Checks 1 to 8 hold the hand-back. They read the files at the pull request's head, `<head>`.

1. `git show <head>:pyproject.toml` has the four values of section 1, and
   `git show <head>:.github/workflows/ci.yml` has the matrix `["3.12", "3.13"]`.
2. No mention of the old versions is left by mistake:

   ```bash
   git grep -nE "3\.1[01]([^0-9]|$)|py31[01]" <head> -- . ':!uv.lock' ':!CHANGELOG.md' ':!.github/changes'
   ```

   Each line printed is either the new text about 0.19.0 and older Pythons, the guideline of
   question 1, or unrelated to Python versions. The hand-back lists them.
3. `uv lock --check` succeeds. `git show <head>:uv.lock` has `requires-python = ">=3.12"`, one
   `soupsieve` entry at 4.0.0 or later and one `urllib3` entry at 2.8.0 or later. Compared with the
   base, those two are the only new `name` and `version` pairs.
4. `just style-check` passes on a clean checkout of `<head>`, and `just preflight` passes after
   `uv sync --all-groups`. Preflight ends with the documentation build, which uses both updated
   packages and treats warnings as errors.
5. `uv build --wheel`, then read the wheel's `METADATA`: `Requires-Python: >=3.12`, and no
   classifier for 3.10 or 3.11.
6. That wheel installs in a Python 3.12 environment, where `okf-schema --version` runs. In a
   Python 3.11 environment `uv pip install <wheel>` refuses it, and the message names
   `Python>=3.12`.
7. `cz changelog --dry-run`, run on the CR's commit, shows the Python change under "BREAKING CHANGE".
8. The pull request's CI is green, with exactly these preflight jobs:

   | Job | System | Python |
   |---|---|---|
   | `preflight` | Ubuntu | 3.12 |
   | `preflight` | Ubuntu | 3.13 |
   | `cross-platform` | macOS | 3.12 |
   | `cross-platform` | Windows | 3.12 |

   Only CI proves Ubuntu, macOS and Python 3.13 when the local run is on another pair.

After the merge, once GitHub has read the new lock file:

9. `gh api "repos/gsemet/okf-schema/dependabot/alerts?state=open" --jq '.[].number'` lists none of
   1, 2, 3, 4, 5, 7, 8, 9 and 10. This cannot hold the hand-back, because GitHub computes alerts on
   the default branch. An alert with another number is new and is reported, not fixed here.

## Questions for the Chief of Staff

1. **Should the shared Python guideline also say 3.12?**
   `.github/guidelines/python-module-documentation.guidelines.md` is a copy from
   `gsemet/ai-guidelines-registry`, where it also says "Python 3.10+ typing".
   `guidelines.lock.json` records its checksum, and `just update-guidelines` would overwrite a local
   edit.
   - **A (recommended, and what this specification assumes): leave it.** The typing style it asks
     for is still right on Python 3.12.
   - **B: change it in the registry**, then update the copy here. That is a change in another
     repository, so a CR of its own.
