# Put the four open Dependabot pull requests in one green stack

Short name: `dependabot-stack`. Destination: running batch batch-16.

## Goal

The owner can merge the four open Dependabot updates of `gsemet/markdown-okf-schema-studio` from one
GitHub stack, bottom to top, each pull request rebased on current `main` and green at its head.
Today all four target `main` separately, are behind it, and three are red.

## State on 2026-12-25

`origin/main` is `ab2b3c5a`, its CI is green.

| PR | Branch (`dependabot/…`) | Head | Content | CI |
| --- | --- | --- | --- | --- |
| #759 | `github_actions/github-actions-minor-and-patch-937af48050` | `6f9d1f35` | `actions/upload-pages-artifact` 5.0.0 to 5.0.1 (`pages.yml`), `softprops/action-gh-release` 3.0.5 to 3.0.6 (`release.yml`) | red |
| #796 | `npm_and_yarn/examples/embed-vite/embed-sample-minor-and-patch-01e344a008` | `a0a80b28` | `vite` 8.4.2 to 8.4.5 in `examples/embed-vite/` | green |
| #797 | `uv/uv-minor-and-patch-1bdaa20870` | `f45c582c` | `commitizen`, `myst-parser`, `playwright` 1.66.0 to 1.66.1, `pytest-xdist`, `semgrep`, `plugin-scanner` (`pyproject.toml`, `uv.lock`) | red |
| #798 | `npm_and_yarn/npm-minor-and-patch-21eaf23669` | `334dbdc2` | `shiki`, `vega`, `vega-interpreter`, `@stryker-mutator/core`, `@types/node`, `ovsx`, `playwright-core` 1.66.0 to 1.66.1, `typescript` 7.0.2 to 7.1.2 (`package.json`, `package-lock.json`) | red |

Causes of the red checks, read in the job logs:

- **#759**: `check-no-merge-commits: FAILED` in `static` and `static-windows`. The branch carries the
  merge commit `6f9d1f35` ("Merge branch 'main' into …"). The rebase removes it.
- **#797 and #798**: the two halves of Playwright are split between them. `just dev-ci visual`
  installs Chromium with the Python package `playwright`; the tests launch it with the npm package
  `playwright-core`. Version 1.66.0 uses Chromium build 1259 and 1.66.1 uses build 1260. #797
  installs 1260 and looks for 1259; #798 installs 1259 and looks for 1260. Both stop on
  `browserType.launch: Executable doesn't exist at …/chromium_headless_shell-…`, which fails
  `viewer-graph`, `embed`, the four `visual` jobs and the four `equality` shards, then `report` and
  `checks`. A rebase alone does not fix this, and no order of the stack does: the lower of the two
  would stay red.

Because Chromium never started, these runs say nothing yet about whether the pages look the same with
the new Chromium, `shiki` or `vega`.

## What changes

### The stack

Bottom to top, least risky first:

1. **#759**, base `main`: two workflow action pins, no product code.
2. **#796**, base the branch of #759: the sample application only.
3. **#797**, base the branch of #796: Python development tools, and the Playwright pair (below).
4. **#798**, base the branch of #797: the npm packages, some of them shipped in the extension.

The four pull requests keep their numbers and branches, one per update group. They are not squashed
into a new one. The owner has authorized rebasing and force-pushing these four branches, and changing
their base.

- Rebase each branch on the one below it, `main` at the bottom. Never a merge commit. Push with
  `--force-with-lease`.
- Link them: `gh stack link --base main 759 796 797 798` (extension `github/gh-stack`), as in
  `.agents/guidelines/stacked-prs.guidelines.md`.
- Changing a base does not start CI by itself (`pull_request` in `ci.yml` has its default types). The
  CI run that counts is one at the final head with the final base.
- Resolve a lock file conflict by regenerating the lock with its own tool (`npm`, `uv`) for the
  versions the pull request proposes, never by hand and never with other upgrades.

### #797: both halves of Playwright move together

Add `playwright-core` 1.66.0 to 1.66.1 to #797, in `package.json` and `package-lock.json`, as a
separate commit above Dependabot's own, for example
`build: keep both Playwright packages on one version`. No other npm package moves in it.

### #798: the other seven npm updates

After the rebase on #797, `playwright-core` is no longer in this diff. Its title, its body and its
commit message say seven updates and no longer list `playwright-core`.

### Titles, bodies and commit messages

- No check enforces the commit message guideline (none in the `justfile`, the workflows or
  `scripts/`), so Dependabot's commits keep their messages, except for the correction in #798. A
  commit added by this change follows `git-commit-message.guidelines.md`.
- #797 and #798 get a short note at the top of their body saying what moved between them and why.
- A pull request that is not green is a draft; it is marked ready once it is mergeable
  (`pull-request.guidelines.md`).

### When an update breaks a check

- Fix it in the pull request of the update that causes it. Never weaken an assertion, raise a timeout
  or re-run until green.
- If it is not fixed there, leave that update out of the stack and report it with its exact error.
  Playwright is left out as a pair: both packages stay at 1.66.0.
- A branch that Dependabot has moved, closed or replaced since the table above is reported before
  anything is pushed to it.

## Out of scope

- Merging: the owner merges. No auto-merge.
- Any update not already proposed by these four pull requests.
- `.github/dependabot.yml`. Dependabot will split the two Playwright packages again at their next
  release (question 1).
- Requirements, `CHANGELOG.md` and the writing skill: no behaviour change is intended.

## Evidence

- **C1**: `gh pr view` shows #759 on `main`, and #796, #797 and #798 each on the branch of the one
  below; `gh stack view` shows one stack of these four in that order.
- **C2**: #759 contains the current `origin/main`, each other branch contains the head of the one
  below, and `just check-no-merge-commits` passes on the top branch.
- **C3**: at each of the four heads, the CI job `checks` is `success` in a run made with the final
  base. Give the head and the run URL of each. No job was re-run to turn green without a change.
- **C4**: #759 changes only the two `uses:` lines, and each pinned SHA is the commit of its tag
  (`gh api repos/<owner>/<action>/commits/<tag>`): `184611a9…` for v5.0.1, `76df9a0d…` for v3.0.6.
  The steps that use them run only when publishing the site or a release, so no pull request CI
  proves them: say so in the report.
- **C5**: #796 changes only `examples/embed-vite/package.json` and its lock file, and its `embed` job
  passes.
- **C6**: at the head of #797, `uv.lock` has `playwright` 1.66.1 and `package-lock.json` has
  `playwright-core` 1.66.1. The log of its `visual` job installs Chromium build 1260 and has no
  "Executable doesn't exist". The `viewer-graph`, `embed`, `visual` and `equality` jobs all ran and
  passed; a skipped one does not count.
- **C7**: #798 changes only `package.json` and `package-lock.json`, unless a fix was needed, without
  `playwright-core`; the same jobs as in C6 ran and passed.
- **C8**: compared with the four original diffs, every proposed version is in the stack, or is listed
  as left out with its error.
- **C9**: `just check` passes on the top branch, rebased, before the push (after `just dev` in the
  worktree).

## Questions for the Chief of Staff

1. Dependabot cannot group an npm and a Python package, so the red pair will come back. File a
   separate change request for it? Recommended: yes.
2. #798 updates packages shipped in the extension (`shiki`, `vega`), and a pull request never runs the
   real VS Code jobs. Run them once on the top branch before the owner merges
   (`gh workflow run ci.yml --ref <branch of #798> -f heavy=true`)? Recommended: yes; `ci.guidelines.md`
   (rule 13) asks for it when the extension host or the webview changes.
3. If the new Chromium, `shiki` or `vega` changes reference pictures, may they be updated in that pull
   request, or does the owner look first? Recommended: the owner sees before and after first.
4. `ci.guidelines.md` (rule 10) asks every pull request to use the template. Keep Dependabot's bodies
   with the short note, or rewrite all four? Recommended: keep them.
