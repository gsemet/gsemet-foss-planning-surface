## Description

Builds the documentation with docutils 0.23.2, closing two security alerts on `uv.lock`: TeX injection in the LaTeX writer and XSS in the HTML writers, both fixed in docutils 0.23.1. Installed users were never exposed: docutils is only used to build the documentation, not by the installed package.

- Sphinx 9.1, the last release for Python 3.12, asks for docutils below 0.23, so `pyproject.toml` now overrides that bound. The override can go when Python 3.12 support ends.
- The package index moves from `uv.toml` into `pyproject.toml`, and `uv.toml` is deleted.
- In `uv.lock`, only these move: docutils 0.22.4 to 0.23.2, Sphinx 9.1.0 to 9.2.0 (Python 3.13 and later) or 9.1.1 (Python 3.12), myst-parser 5.1.0 to 5.2.1, markdown-it-py 4.2.0 to 4.4.0, mdit-py-plugins 0.6.1 to 0.8.0.

- myst-parser 5.2.1 uses explicit labels as section anchors, so some in-page links point to new anchors. The previous anchors still exist.

Documentation, agent skills, scaffold defaults, requirements and examples are unchanged: the same pages are built with newer tools and no behaviour changes. The existing report test builds a small Sphinx site with the project's extension, so no test is added.

## Type of Change

- [x] Bug fix

## Checklist

- [x] I have run `just preflight` and all checks pass (at b4d4682, Python 3.12)
- [ ] I have added tests that prove my fix is effective or my feature works
- [ ] I have updated the documentation accordingly
- [ ] My changes generate no new warnings

## Human decisions

- Update docutils now.

## Autonomous decisions

- Sphinx and myst-parser move too; in `uv.lock`, only docutils and the documentation tools it needs.
- No runtime dependency changes.
- An override for docutils in `pyproject.toml`, rather than dropping Python 3.12.

## Blast radius

Low: only the tools that build the documentation move, and the package index setting changes file.

## Deliverables

- UNVERIFIED: the pages look the same before and after.

## Test plan

- [x] `uv.lock` holds no docutils below 0.23.1 (at b4d4682)
- [x] `just docs` passes with warnings as errors on Python 3.12 and 3.13 (at b4d4682)
- [ ] Pages compared before and after on both Python versions
- [ ] CI green on Ubuntu and Windows

## Known gaps

- The override also lifts the docutils upper bound that Sphinx 9.2.0 and myst-parser set (below 0.24), so a later lock upgrade can take a docutils they do not support.

## Review

- [x] Code review passed, committed as b4d4682

## Internal references

CR-132, batch-04.
