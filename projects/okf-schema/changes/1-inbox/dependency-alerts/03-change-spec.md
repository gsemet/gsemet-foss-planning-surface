# chore(deps): update soupsieve and urllib3 in the lock file

Code described: `origin/main` ced5465. Decisions: `02-answers.md` (dep-alerts-Q1, Q2).
Short name: `dep-alerts`. Destination: running batch batch-02.

**Read first.** The update decided in Q1 closes 6 of the 9 alerts, not 9. The other 3, two of them
high, stay open because no patched `soupsieve` runs on Python 3.10. Question 1 asks what to do
about them; it needs an answer before this CR starts.

## Goal

Clear the dependency alerts that GitHub reports on `main` by moving `soupsieve` and `urllib3` to
newer versions in `uv.lock`.

Users who install `okf-schema` are not affected by these alerts. Both packages come only from the
`dev` group, through the documentation build:

- `furo` → `beautifulsoup4` → `soupsieve`
- `sphinx` → `requests` → `urllib3`

GitHub labels all 9 alerts `runtime`. The dependency tree says otherwise: neither package appears
in `uv tree --frozen --no-dev --universal`.

## The alerts, and what the update does to each

Open alerts read on 2026-12-15. All are on `uv.lock`, which today holds `soupsieve` 2.8.4 and
`urllib3` 2.7.0.

| Alert | Package | Severity | Vulnerable versions | After the update |
|---|---|---|---|---|
| 1, GHSA-j934-xhv5-fg8f | soupsieve | moderate | < 2.9.0 | closes |
| 2, GHSA-gjv8-xp57-g29c | soupsieve | moderate | < 2.9.0 | closes |
| 3, GHSA-8988-9cw3-xx77 | urllib3 | high | >= 1.26.0, < 2.8.0 | closes |
| 4, GHSA-vxq7-64xx-v4gw | urllib3 | high | >= 1.10.3, < 2.8.0 | closes |
| 5, GHSA-gh4c-6fx4-qh6g | urllib3 | moderate | >= 2.6.2, < 2.8.0 | closes |
| 7, GHSA-4j63-6c4x-wfg4 | soupsieve | moderate | <= 2.9.2 | closes |
| 8, GHSA-mmhr-3c5m-f64f | soupsieve | high | < 4.0.0 | **stays open**, on 2.10 |
| 9, GHSA-7g44-g9rc-x53w | soupsieve | moderate | >= 0.4, <= 2.10 | **stays open**, on 2.10 |
| 10, GHSA-6655-6qjp-jx7x | soupsieve | high | <= 2.10 | **stays open**, on 2.10 |

Why three stay open: the project supports Python 3.10 (`requires-python = ">=3.10"`), and every
`soupsieve` from 3.0.2 on requires Python 3.11.5 or later. The newest version for Python 3.10 is
2.10. uv therefore locks two versions: 2.10 below Python 3.11.5, and 4.1.5 from 3.11.5 on. The
2.10 entry keeps alerts 8, 9 and 10 open.

## What changes

### `uv.lock`, and no other file (Q1)

From the root of the CR's worktree:

```bash
uv lock --upgrade-package soupsieve --upgrade-package urllib3
```

Result of that command on a copy of ced5465, on 2026-12-15 with uv 0.13.6:

| Package | Before | After |
|---|---|---|
| `soupsieve`, Python below 3.11.5 | 2.8.4 | 2.10 |
| `soupsieve`, Python 3.11.5 and later | 2.8.4 | 4.1.5 |
| `urllib3` | 2.7.0 | 2.8.1 |

- No other package changes version. uv also splits its Python 3.11 `resolution-markers` at 3.11.5
  in several entries; that is expected.
- The command takes the newest versions on the day it runs. Later ones are fine if `urllib3` is at
  least 2.8.0 and `soupsieve` at least 2.10 below Python 3.11.5 and at least 4.0.0 above. The
  hand-back gives the versions obtained.
- Do not edit `uv.lock` by hand, and do not use `just update`: that recipe deletes the lock file
  and upgrades every package.
- `just preflight` may rewrite generated files (`CHANGELOG.md`, examples, requirements). None of
  that goes in this CR.

If the new versions make `just preflight` fail, stop and report it. Pinning another version or
changing the documentation setup is not decided here.

### Prevention (Q2)

Only this fix. No new check, audit step, recipe or Dependabot configuration.

### Commit and pull request description

- The commit type is `chore(deps)`, as for the earlier `certifi` update, and the message follows
  `.github/guidelines/git-commit-message.guidelines.md`.
- The description says which alerts close, which stay open and why. It does not claim that all 9
  close.
- `AGENTS.md` asks for a review of the six product surfaces. All six are unaffected: the file
  locks the development environment, no runtime dependency changes, and `uv.lock` is in neither
  the wheel nor the sdist include lists of `pyproject.toml`. So no documentation, skill, scaffold,
  requirement, example or test changes.

## Out of scope

- `pyproject.toml`: no new constraint, marker or Python version, unless question 1 changes that.
- Any other package in `uv.lock`.
- Dismissing an alert on GitHub, unless question 1 asks for it.
- A release: installed users get nothing from this change.

## Evidence

Checks 1 to 6 hold the hand-back. They read `uv.lock` at the pull request's head, `<head>`, in the
CR's worktree.

1. `git diff --name-status origin/main...<head>` prints one line: `M` and `uv.lock`.
2. `uv lock --check` succeeds: the lock file matches `pyproject.toml`.
3. `git show <head>:uv.lock` holds one `urllib3` entry and two `soupsieve` entries, at the minimum
   versions given above. Compared with the base, no other `name` and `version` pair differs.
4. `uv export --frozen --no-dev --no-emit-project --no-header` prints the same text at the base and
   at `<head>`: the runtime dependencies are unchanged. Check that the base output is not empty.
5. After `uv sync --all-groups`, the long gate `just preflight` passes. It ends with `just docs`,
   the Sphinx build that uses both packages and treats warnings as errors.
6. The pull request's CI is green. It covers both `soupsieve` versions:

   | CI job | `soupsieve` installed |
   |---|---|
   | `preflight` on Python 3.10 | 2.10 |
   | `preflight` on Python 3.11, 3.12 and 3.13 | 4.1.5 |
   | `cross-platform` on macOS and Windows, Python 3.12 | 4.1.5 |

   The versions are in each job's "Sync dependencies" log. One local run covers one Python version
   only, so CI is what proves the other.

After the merge, once GitHub has read the new lock file:

7. `gh api "repos/gsemet/okf-schema/dependabot/alerts?state=open" --jq '.[].number'` no longer
   lists 1, 2, 3, 4, 5 and 7. With the change as written, it still lists 8, 9 and 10.

Check 7 cannot hold the hand-back: alerts are computed on the default branch.

## Questions for the Chief of Staff

1. **What should happen to alerts 8, 9 and 10?** Q1 expected all 9 to close, and the agreed
   command cannot do it while the documentation tools are locked for Python 3.10.
   - **A (recommended): merge the update as written and leave the three alerts open.** They
     concern only the documentation build on Python below 3.11.5, which processes this
     repository's own pages. Nothing else changes.
   - **B: A, then dismiss the three alerts on GitHub**, with that reason. The list is empty, but
     someone has to do it by hand, with the user's yes.
   - **C: install `furo` only from Python 3.11.5 on**, with a marker in the `dev` group of
     `pyproject.toml`. Tested on a copy: `soupsieve` is then locked at 4.1.5 alone, outside the
     vulnerable range of all 9 alerts. But `docs/source/conf.py` uses the `furo` theme, so
     `just docs`, and with it `just preflight`, could no longer run as it is on Python 3.10. The
     CI job for 3.10 would need a change too.
   - **D: drop Python 3.10 support.** This affects users, so it would be a CR of its own.
