## Release v0.18.0

Prepares chantier 0.18.0: the release folder `docs/release-notes/2026-12-12-v0.18.0/`, the claims file `evals/results/claims-v0.18.0.md` and the version commit `release: v0.18.0`.

**Why 0.18.0 and not 0.17.1.** 41 changes since v0.17.0, 20 of them `feat:` (a Pruning Driver, the study Driver, issue-driven grilling, cost shares, board views). Nothing is removed, so it is a minor and not a major.

**Eval.** Run 12 of the closing cost eval did not count: its audit failed on one check (526/527, J6 on one Driver), like v0.16.0's runs. The owner accepted it and asked for the release. It brought none of this release's changes to the test; the claims file says so (29 `scenario only`, 1 `not exercised`). Its report is already on `main`.

**Checks.** `just release minor` passed `just check` locally. The long gate `just scenario` passed at the release commit before the push (a first run at the notes commit failed one timing check of the `surface-board` unit with every unit over budget; the re-run passed). The rebase onto `main` after that run's report merged added only that report.

**CI** at `71ccd59`, `gh pr checks 662`: `just check` on ubuntu, macOS and Windows (shards included), `just eval-dry-run` on ubuntu and Windows and `just scenario (ubuntu-latest)` all pass. The long gate `just scenario` also passed locally on Windows at this head.

## Known gaps

- no picture for the Pruning Driver: nothing in the sources shows it, and it has no visible surface to capture.
- no picture for the issue-driven Griller: its output needs a GitHub repository with labelled issues.

Merge, tag and publication are yours, each on your word.

---

<h1 align="center">chantier 0.18.0</h1>

<p align="center"><b>A feature release: a Pruning Driver, issue-driven grilling and cost shares</b></p>

<p align="center"><sub>41 changes since 0.17.0 · Claude Code, GitHub Copilot and T3 Code · MIT</sub></p>

<p align="center">
<a href="https://github.com/gsemet/chantier#install">Install</a> ·
<a href="https://github.com/gsemet/chantier/blob/v0.18.0/docs/tutorial-claude-code.md">Tutorial</a> ·
<a href="https://github.com/gsemet/chantier/blob/v0.18.0/docs/use-cases.md">Use cases</a> ·
<a href="https://github.com/gsemet/chantier/compare/v0.17.0...v0.18.0">Full changes</a>
</p>

---

Changed: a release Driver no longer waits for your go to push its release branch, open its pull request or attach its images; publishing still waits.

## 🌿 Prune a test suite with a Pruning Driver

A pruning change removes redundant tests and adds the obvious ones for what mutation testing shows is missed. It keeps the mutation score and coverage threshold, and a Verifier proves each lot.

## 💬 Let your GitHub issues start a grill

Turn on `chantier issues` and your `/chantier` comments on issues labelled `chantier` reach a Griller of their own. Each issue gets its own budget, its `P` label and a state comment.

## 💸 See who spends what

`chantier cost` now shows the share of the batch spent on orchestration and on the Chief of Staff, with a trend across batches.

<img src="https://github.com/gsemet/chantier/raw/71ccd59acc7543208c0d2bb0cef5036f27d9d4bc/docs/release-notes/2026-12-12-v0.18.0/cost-shares.png" alt="chantier cost listing each agent's share, then the orchestration and Chief of Staff shares">

## 🛠 Smaller changes

- **Study Driver and reviewer.** A study answers a question with prototypes and can end with a pull request.
- **Timeline and Gantt.** Rows are denser, bars take the agent's colour, and a button collapses the change column.
- **Batch views fill the window.** Pan and zoom them, and on a phone or touch tablet they take the whole screen.
- **Phone language button.** The phone's top bar now has one.
- **Open a pull request in one click** from the board's Home pages, which are reordered.
- **Recent activity.** A live card on the Notifications page.
- **Go to latest.** The batch navigator's pill now says so.
- **Newer data.** The board warns about data from a newer chantier and turns read-only.
- **A Griller with no writer.** An isolated Griller can file and grill unpublished, and start its own board.
- **A long gate shows as owed** until it has really run.
- **A factory alias** for the Chief of Staff.

The folded sections (all fixes, for contributors) are in `release-notes.md` in the release folder.

---

### Announcement thread (a draft you post)

**1/** I kept wondering how much of a batch's bill went to the agents steering it rather than the ones doing the work. Now chantier cost says so, a GitHub issue can start its own grill, and a new Pruning Driver trims a test suite. That is chantier 0.18.

Image: cost-shares.png

**2/** What changed, and the one release step that no longer waits for you:
https://github.com/gsemet/chantier/releases/tag/v0.18.0

**3/** chantier is a free Claude Code, GitHub Copilot and T3 Code plugin, MIT licensed. Install it, or update it from its marketplace:
https://github.com/gsemet/chantier#install
