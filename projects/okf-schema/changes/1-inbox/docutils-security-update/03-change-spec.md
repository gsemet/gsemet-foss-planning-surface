# chore(deps): build the documentation with docutils 0.23.1 or later

Code described: `main` 6d01bc2 (v0.22.0). Decisions: `02-answers.md`.
Destination: running batch batch-04.

**Not ready to start: question Q1, at the end, must be answered first.** The current Sphinx needs
Python 3.13, and this project supports 3.12. A plain lock update therefore keeps docutils 0.22.4
for Python 3.12, which misses the agreed "done when".

## Goal

Close the two dependency alerts that GitHub reports on `uv.lock`, by moving docutils to 0.23.1 or
later, with a documentation site that looks the same as before.

| Alert | Severity | Problem | Vulnerable | Fixed in |
|---|---|---|---|---|
| 11 | high | TeX injection in the LaTeX writer, through image URIs | < 0.23.1 | 0.23.1 |
| 12 | medium | XSS in the HTML writers, through unescaped image alt text | < 0.23.1 | 0.23.1 |

Installed users are not exposed: docutils comes only from the `dev` group (`sphinx`, `myst-parser`,
`sphinx-click`), never from the installed package. GitHub labels both alerts "runtime", but the lock
file shows no path from a runtime dependency to docutils.

## What blocks a plain update

Read on PyPI and tried with `uv lock --dry-run` (uv 0.13.6) on 2026-12-27; no file was changed.

| Package | Python | docutils accepted |
|---|---|---|
| Sphinx 9.1.0 (locked today) and 9.1.1 | 3.12 or later | below 0.23 |
| Sphinx 9.2.0 (latest) | **3.13 or later** | below 0.24 |
| myst-parser 5.2.1 (latest) | 3.11 or later | below 0.24 |

- Upgrading docutils alone changes nothing: it stays at 0.22.4, as `02-answers.md` says.
- Upgrading docutils, Sphinx and myst-parser gives two versions of docutils and Sphinx: docutils
  0.23.2 with Sphinx 9.2.0 on Python 3.13 and later, docutils 0.22.4 with Sphinx 9.1.1 on 3.12.
- Requiring `docutils>=0.23.1` on every Python version has no solution, because of Python 3.12.

While 0.22.4 stays in `uv.lock`, the alerts are expected to stay open. The same thing happened with
`soupsieve` in CR 111, where the user chose to drop Python 3.10 and 3.11.

## Decisions

| Decision of `02-answers.md` | Where |
|---|---|
| Update docutils, now, in batch-04 | Goal |
| Sphinx and myst-parser move too | Section 1 |
| In `uv.lock`, only docutils and the documentation tools it needs | Section 1, C2 |
| No runtime dependency changes | Section 1, C3 |
| No lower bound for docutils in `pyproject.toml` unless the lock needs one | Section 2, Q1 |
| Done when docutils is 0.23.1 or later, `just docs` builds with warnings as errors, and the pages look the same, the okfreq report page included | C1, C4, C5 |
| No spec-critic: small, no behaviour change | No check of this specification is planned |
| The user grants the merge of the verified pull requests of the batch, with Linux and Windows green, and of its version pull request | C7 |

## What changes

### 1. `uv.lock`

From the root of the CR's worktree, once the answer to Q1 is applied:

```bash
uv lock --upgrade-package docutils --upgrade-package sphinx --upgrade-package myst-parser
```

The dry run of this command on today's `pyproject.toml` moves five packages and no other:

| Package | From | To |
|---|---|---|
| docutils | 0.22.4 | 0.23.2 on Python 3.13 and later; Python 3.12 depends on Q1 |
| sphinx | 9.1.0 | 9.2.0 on Python 3.13 and later; 9.1.1 on Python 3.12 |
| myst-parser | 5.1.0 | 5.2.1 |
| markdown-it-py | 4.2.0 | 4.4.0 (myst-parser 5.2.1 needs 4.4) |
| mdit-py-plugins | 0.6.1 | 0.8.0 (myst-parser 5.2.1 needs 0.8) |

The last two are used only by myst-parser and by each other. Newer versions on the day are fine; the
hand-back lists the versions obtained.

Do not edit `uv.lock` by hand. Do not use `just update`, which deletes the lock and upgrades
everything.

### 2. `pyproject.toml`

`[project]`, its `dependencies` and `requires-python` do not change, unless Q1 is answered D. What
else changes here, if anything, is the answer to Q1.

### 3. The documentation sources

No change is planned in `docs/source/`. If the new versions raise a warning, `just docs` fails,
because it runs `sphinx-build -W`. Correct the source the warning names, in this CR, without
changing what the page says or shows. Do not silence a warning (`suppress_warnings`, removing `-W`):
if one cannot be corrected in the source, bring it back as a question.

### 4. The product surfaces

`AGENTS.md` asks for a review of its six surfaces. The pull request gives this result, corrected if
Q1 or section 3 changes a file:

| Surface | Result |
|---|---|
| Human documentation | Unaffected: same pages, built with newer tools |
| Standalone agent skills | Unaffected: they do not use the documentation tools |
| Scaffold guidance, `src/okf_schema/data/` | Unaffected: no default changes |
| Own requirements | Unaffected: no observable behaviour changes |
| Concrete examples | Unaffected: no command or output changes |
| Verification: tests, packaging, CI | `uv.lock` changes. `tests/test_docs_okfreq_report.py` already builds a small Sphinx site with the project's extension and Furo, so it covers the new versions; no test is added |

### 5. Commit

The title of this specification is the subject. The commit follows
`.github/guidelines/git-commit-message.guidelines.md`: the body says that the documentation tools no
longer carry the two vulnerabilities and that installed users were never exposed. Do not edit
`CHANGELOG.md` by hand, and leave out the version `just docs` and `just preflight` regenerate.

## Out of scope

- Upgrading any other package, including the other Sphinx extensions and Furo.
- A runtime dependency, a command, a message or an exit code.
- A new check or a Dependabot configuration.
- A change in the look or the text of the documentation.
- The release itself, which is the batch's version pull request.

## Evidence

Checks read the files at the pull request's head, `<head>`. `<base>` is its base commit.

The result depends on the Python version, since Sphinx differs. The matrix:

| Python | Documentation tools | Proved by |
|---|---|---|
| 3.12 | Sphinx 9.1.1, docutils according to Q1 | Local build; CI on Ubuntu and Windows |
| 3.13 | Sphinx 9.2.0, docutils 0.23.1 or later | Local build; CI on Ubuntu. Read the Docs also uses 3.13 |

On Windows, name the Python version (`uv sync --python 3.12 --all-groups --all-extras`):
`CONTRIBUTING.md` warns that another default interpreter may find no wheel for some packages. The
report also needs Chromium (`uv run --no-sync -- playwright install chromium`).

- **C1**: `git show <head>:uv.lock` holds no `docutils` entry below 0.23.1. This is the agreed
  target; answer A to Q1 would change it.
- **C2**: comparing the `name` and `version` pairs of `uv.lock` between `<base>` and `<head>`, only
  the packages of section 1 differ, and `uv lock --check` succeeds. Answer B or D to Q1 may also
  remove entries; the hand-back lists them.
- **C3**: `git diff <base> <head> -- pyproject.toml` shows no change to `dependencies` or
  `optional-dependencies` of `[project]`. In `uv.lock`, the `okf-schema` entry keeps the same
  runtime dependencies (`click`, `jsonschema`, `pygments`, `pyjson5`, `ruamel-yaml`).
- **C4**: `just docs` exits 0 on Python 3.12 and on Python 3.13, each from an empty `docs/_build`,
  with `-W` still in the recipe. The hand-back gives the docutils and Sphinx versions imported in
  each environment. Answer B to Q1 would remove the 3.12 half.
- **C5**: the pages look the same. Build `<base>` and `<head>` on the same system and the same
  Python 3.13, and compare these pages of `docs/_build/html`, by their HTML and by a screenshot of
  each in the light theme:
  - `index.html` (cards of sphinx-design);
  - `reference/api.html` (autodoc and type hints);
  - `reference/cli.html` (tables and code);
  - `tutorials/okfreq-traceability.html` (images with alt text, which one of the fixes touches);
  - `explanation/okfreq-coverage-boundaries.html` (Mermaid diagram);
  - `requirements-report/index.html` and one requirement page under it, also in the dark theme.

  With answer C to Q1, make the same comparison on Python 3.12 too.

  Every HTML difference is listed and explained; tool version numbers and build dates are expected.
  Text, images, links and layout are the same. Serve the pages over `http://localhost`: no
  screenshot shows the username or the home folder.
- **C6**: `just preflight` passes on `<head>` on Python 3.12, the version of the Windows CI job.
- **C7**: the pull request's CI is green on `preflight` (Ubuntu, 3.12 and 3.13) and
  `cross-platform` (Windows, 3.12). The `macos` job may fail and is not waited for.
- **C8**: after the merge, once GitHub has read the new lock file,
  `gh api "repos/gsemet/okf-schema/dependabot/alerts?state=open" --jq '.[].number'` lists neither 11
  nor 12. This cannot hold the hand-back, since GitHub computes alerts on the default branch. An
  alert with another number is new: report it, do not fix it here.

## Questions for the Chief of Staff

**Q1. What do we do for Python 3.12, where no Sphinx release accepts docutils 0.23.1?**

`02-answers.md` relies on Sphinx 9.2.0 accepting it. That is true, but only from Python 3.13.

| Answer | What it adds to this CR | Alerts 11 and 12 | Cost |
|---|---|---|---|
| **A. Fix 3.13 and later only** | Nothing: section 1 as it is | Expected to stay open | The published site is fixed (Read the Docs uses 3.13), but "done when" is not met |
| **B. Build the documentation on 3.13 and later only** | Markers `python_version >= '3.13'` on the documentation tools of the `dev` group. `just preflight`, the type checks and the tests that import Sphinx or Furo must then work without them on 3.12, or the Windows CI job must move to 3.13 | Expected to close | The largest change without a break for users; the CI jobs on 3.12 no longer check the documentation |
| **C. Force docutils on 3.12 too** | In `pyproject.toml`, `[tool.uv]` with `override-dependencies = ["docutils>=0.23.1"]` and a comment: remove it when Python 3.12 support ends | Expected to close | Sphinx 9.1.1 does not declare support for this docutils. Not tried: C4 on Python 3.12 is the proof |
| **D. Drop Python 3.12** | `requires-python = ">=3.13"` and every surface that names the version, as in CR 111 | Expected to close | A breaking change for users, for a tool they never install |

Recommendation: C, and if the documentation does not build or look the same on Python 3.12, come
back with A or B rather than patching Sphinx. C is the smallest change that meets the agreed "done
when", it does not reach the published package, and it keeps every CI job as it is. It is the
"bound the lock needs" case of `02-answers.md`, but it overrides a limit Sphinx declares, which that
file did not foresee. D is the user's decision alone.
