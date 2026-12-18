## Description

Python 3.10 and 3.11 are no longer supported: `okf-schema` now requires Python 3.12 or later. With that done, `uv.lock` moves `soupsieve` to 4.1.5 and `urllib3` to 2.8.1, which closes the dependency alerts GitHub reports on `main`.

The two changes go together: the fixed `soupsieve` versions need Python 3.11.5 or later, so while 3.10 is supported the lock file must keep a vulnerable version and part of the alerts stay open. Both packages come only from the `dev` group (documentation build), so installed users were never exposed.

What changes:

- `pyproject.toml`: `requires-python = ">=3.12"`, the 3.10 and 3.11 classifiers removed, ruff `py312`, mypy 3.12.
- `uv.lock`: refreshed with `uv lock --upgrade-package soupsieve --upgrade-package urllib3`. No other package gets a new version; entries that served only 3.10 or 3.11 (`exceptiongroup`, `tomli`, older duplicates of `docutils`, `sphinx` and others) disappear.
- Code: `timezone.utc` becomes `datetime.UTC` where ruff (UP017) reports it, and the Python 3.10 fractional-seconds workaround in `_parse_instant` is removed (Python 3.12 reads any number of fractional digits). No command, message or output changes.
- CI: the `preflight` matrix is `["3.12", "3.13"]`.
- Documentation and agent skills state the 3.12 requirement; 0.19.0 is named as the last release for 3.10 and 3.11.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [x] Breaking change
- [x] Documentation update
- [ ] Refactoring

## Alerts expected to close after the merge

1, 2, 3, 4, 5, 7, 8, 9 and 10 (`soupsieve` and `urllib3`). GitHub computes them on the default branch, so they close once it has read the new lock file; an alert with another number would be new and is not fixed here.

## Product surfaces

| Surface | Result |
|---|---|
| Human documentation | Changed: installation page, README, tutorials, how-to examples, `AGENTS.md`, `CONTRIBUTING.md` |
| Standalone agent skills | Changed: Installation sections of three skills and the `okfreq-setup` defaults table |
| Scaffold guidance, `src/okf_schema/data/` | Unaffected: nothing there names a Python version |
| Own requirements, `requirements/` | Unaffected: no requirement states a Python version and no observable behavior changes |
| Concrete examples, `examples/` | Unaffected: nothing there names a Python version |
| Verification: tests, packaging, CI | Changed: classifiers, lint and type targets, CI matrix; `justfile` unchanged |

## Checklist

- [x] I have run `just preflight` and all checks pass (at 272e3a0, on Windows with Python 3.12)
- [x] I have added tests that prove my fix is effective or my feature works: no behaviour change; the existing `fraction` and `past_fraction` cases still cover the removed workaround
- [x] I have updated the documentation accordingly
- [x] My changes generate no new warnings

## Known gaps

- **UNVERIFIED:** CI did not run on this head (the base is not `main`), so Ubuntu, macOS and Python 3.13 are not proven; the local runs were on Windows with Python 3.12.
- `.github/guidelines/python-module-documentation.guidelines.md` still says "Python 3.10+ typing": it is a checksummed copy from a shared registry and the typing style it asks for is still right on 3.12.
- `CHANGELOG.md` is not edited; the breaking change is announced in the commit message.

<details>
<summary>Internal references</summary>

Change request CR-111, batch-02, `dep-alerts`.

</details>
