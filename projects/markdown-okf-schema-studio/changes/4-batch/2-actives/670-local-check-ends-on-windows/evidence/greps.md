# The gate reads the same everywhere (uncommitted edits on `ea6babe6`, 2026-12-23)

`git grep -n preflight -- AGENTS.md CONTRIBUTING.md .agents`, whole output, each line cut at 200 characters.
No line requires `just preflight` when the pull request CI is green, except for the version pull request
of a release; the other lines describe the target.

```
.agents/constitution.md:58:  `just preflight` passes, or when the pull request CI is green at the same commit; a push after that
.agents/constitution.md:60:  `just preflight`, and its green CI does not replace it.
.agents/guidelines/change-requests-lifecycle.guidelines.md:109:  heavy stages. On Windows, `just preflight` runs only the static stage, so visual and real VS Code
.agents/guidelines/change-requests-lifecycle.guidelines.md:121:     - Push the branch without the long gate (`just preflight`).
.agents/guidelines/change-requests-lifecycle.guidelines.md:139:  bullet says. The green pull request CI at the pushed head counts as `just preflight` (the
.agents/guidelines/change-requests-lifecycle.guidelines.md:140:  constitution, section 4), so no local `just preflight` is asked before ready, except on the version
.agents/guidelines/ci.guidelines.md:30:7. **The local full gate stays one command** (`just preflight`) running the same `ci-*`
.agents/guidelines/ci.guidelines.md:31:   targets in sequence. CI parallelises them, it never adds steps that preflight lacks.
.agents/guidelines/ci.guidelines.md:32:   `visual-scope` only decides and runs no check; preflight runs the visual stage every time.
.agents/guidelines/ci.guidelines.md:36:   The pull request CI green at the same commit counts as `just preflight` (constitution,
.agents/guidelines/ci.guidelines.md:87:      that comes from that is a flake to fix at its cause, never a reason to change the sharding. It is the one CI-only job: it repeats scenarios that preflight 
.agents/guidelines/release-process.guidelines.md:103:   Run `just preflight` locally on the version pull request. The general rule of section 4 of the
.agents/guidelines/release-process.guidelines.md:105:   If the local `just preflight` stops at `ci-integration` because the screen is locked, do not
.agents/skills/okfreq-gardening/SKILL.md:273:Run the project-prescribed preflight after all approved changes. At minimum,
.agents/skills/okfreq/references/operations.md:358:Adapt the example bundle path. Run normal tests in the same preflight and keep
AGENTS.md:89:- Feature clip (manual, a real VS Code window, not in `check` or `preflight`; its storyboard parser's tests are, as `just clip-kit-test`): `just clip NAME [STEP]`
AGENTS.md:90:- Mutation campaign on `src/core` (manual, hours, not in `check` or `preflight`): `just mutation-core [SAMPLE]`; see "Mutation testing of src/core" in CONTRIBUTING.md
AGENTS.md:92:  VS Code windows, Linux, macOS and Windows, not in `check` or `preflight`): `just perf-kpi`
AGENTS.md:94:  VS Code windows, proven on Windows only, not in `check` or `preflight`): `just perf-campaign`,
AGENTS.md:100:- End-to-end tests: `just e2e`; full validation and site generation: `just preflight` (on Windows,
AGENTS.md:103:- CI jobs (in parallel in `.github/workflows/ci.yml`, in sequence in `just preflight`):
AGENTS.md:111:  `enforce` in CI, `compare` in `just preflight`), then `just ci-report` and `just ci-gallery`. A pull request runs only the simulated jobs
AGENTS.md:180:`just preflight` passes, or when the pull request CI is green at the same commit; a push after that
AGENTS.md:182:`just preflight`, and its green CI does not replace it
CONTRIBUTING.md:31:`just check`, `just ci-static` and `just ci-security` run on Windows. `just preflight` runs only
CONTRIBUTING.md:67:Run `just check` before pushing an update. `just preflight` and the longer targets stay available;
CONTRIBUTING.md:481:commit, which counts as `just preflight` ([constitution](.agents/constitution.md), section 4). The
CONTRIBUTING.md:482:version pull request of a release is the exception: it keeps its local `just preflight` (see "How to
CONTRIBUTING.md:490:just preflight
CONTRIBUTING.md:515:`out/site/`. `just preflight` runs every stage and returns a failure if any stage fails.
CONTRIBUTING.md:517:`preflight` skips report and gallery.
CONTRIBUTING.md:601:`just preflight` calls these targets in sequence. Each stage records its own start time and they share
CONTRIBUTING.md:689:`just mutation-core [SAMPLE]` runs a mutation campaign (StrykerJS 10.1.1, a pinned devDependency) on `src/core` against the `test/core` unit tests. It is a manual campaign, not par
CONTRIBUTING.md:805:just ci-perf compare    # the same, the maximums are printed but not enforced; what preflight runs
CONTRIBUTING.md:846:manual, in no CI job, and not in `check` or `preflight`. A figure over its threshold never fails it:
CONTRIBUTING.md:1004:`just preflight`; `just site` also runs the E2E campaign before generating the gallery and site.
CONTRIBUTING.md:1265:	`just preflight`. Then validate:
CONTRIBUTING.md:1268:	just preflight
CONTRIBUTING.md:1272:	If `just preflight` stops at `ci-integration` because the screen is locked, do not wait:
```

`git grep -n "PR #" -- .agents CONTRIBUTING.md` (no line asks the author for the number):

```
.agents/guidelines/pull-request.guidelines.md:53:3. The pull request in the forge's notation: `PR #476` on GitHub, `MR !476` on GitLab. Like the
.agents/guidelines/pull-request.guidelines.md:54:   commit, `PR #476` is added by the release, not by the author.
.agents/guidelines/pull-request.guidelines.md:61:  `(commit 1a5b98b, CR-463 change-bar-tooltip, PR #476, issue #413)`.
.agents/guidelines/pull-request.guidelines.md:63:- Jira issue, no change request: `(commit 1a5b98b, PR #476, issue PROJ-12)`.
.agents/guidelines/pull-request.guidelines.md:64:- Minimum: no group as the author writes it, then `(commit 1a5b98b, PR #476)`.
.agents/skills/markdown-studio-exploratory-qa-claude/references/charters.md:39:- New feature: PR #NNN <title> (omit when the charter is not about a merged PR).
```
