## Summary

Prepares chantier 0.21.0: the version bump, the release folder `docs/release-notes/2027-01-01-v0.21.0/` and the claims file `evals/results/claims-v0.21.0.md`, in one commit. It is a minor release because renaming the per-project Chief of Staff to Site Manager is a breaking change in a 0.x line.

**Do not merge yet.** The merge, the tag and the publication are on hold until the question of the `full` and `real-direct` eval campaigns is answered.

- `just release minor` ran `just lint` and `just test`: 5623 passed, 39 skipped.
- `just copilot-models` found no difference that touches an agent file's model, so its catalog change is not in this PR.
- No claim is marked `exercised`: cost eval run 15 failed its audit and does not count.
- At head 84d5459: the six CI checks pass (`gh pr checks 775`), the Windows `scenario` gate passes, and an independent check of the release against its specification answered `VERIFIED`.
- The first Windows `scenario` run at this head failed 1 check of 179 in the `gates` unit (the next merge's gate should run before an earlier waiter). We judge it a flaky check: the same head passed on the second run and in CI, the release commit changes no behaviour, and that machine was heavily loaded (the unit took 928 s, budget 610 s). A likely cause, read from the code and not reproduced: the check reads the order of the recorded results, and `gate` records its result after releasing the lock, so a later gate can record first.

## Known gaps

- No picture for the narrow-screen fixes, the progress link, the resume on another host, the machine name on a card or the cheaper waits.

---

<h1 align="center">chantier 0.21.0</h1>

<p align="center"><b>A breaking release: the Site Manager, a new Chief of Staff, fewer stalls</b></p>

<p align="center"><sub>24 changes since 0.20.0 · Claude Code, GitHub Copilot and T3 Code · MIT</sub></p>

<p align="center">
<a href="https://github.com/gsemet/chantier#install">Install</a> ·
<a href="https://github.com/gsemet/chantier/blob/v0.21.0/docs/tutorial-claude-code.md">Tutorial</a> ·
<a href="https://github.com/gsemet/chantier/blob/v0.21.0/docs/use-cases.md">Use cases</a> ·
<a href="https://github.com/gsemet/chantier/compare/v0.20.0...v0.21.0">Full changes</a>
</p>

---

## ✨ Highlights

### 🏷 The Chief of Staff of a project is now the Site Manager

The session you talk to for a project is renamed, and you start it with `/chantier:site-manager`; its session title ends in `· SM`. Start every session again, including the Foreman (the session that runs a batch) of a batch still running. On T3 Code, run `scripts/install_t3code_skills.py` again. In your own rules, and in the planning surface's `AGENTS.md`, reword Chief of Staff to Site Manager. What was recorded before is still read.

<img src="https://raw.githubusercontent.com/gsemet/chantier/84d545912c6045264cecae5498756da8e227a0c0/docs/release-notes/2027-01-01-v0.21.0/rename.png" alt="A question card of Chantier Web, before saying to answer in Chief of Staff and after saying to answer in Site Manager">

### 🧭 One Chief of Staff for all your projects

You can now follow every project of a planning surface (a repository that holds the plan of your projects) from one session. Start `/chantier:chief-of-staff` at the surface's root: it tells you what waits for you and passes your words to each Site Manager. It does not grill (question you about a change), start work or merge, and you do not need it.

<img src="https://raw.githubusercontent.com/gsemet/chantier/84d545912c6045264cecae5498756da8e227a0c0/docs/release-notes/2027-01-01-v0.21.0/chief.png" alt="The output of chantier surface read, listing two projects with what waits for the user, what is queued and what is blocked">

### ⏩ A batch keeps moving while a question waits

Previously, a batch could stop for hours on something only you could unblock. A change now gets up to 5 review rounds without asking, and a small fix that blocks delivery can be added if the Site Manager does not answer within 20 minutes. A change stacked on another starts without waiting for the lower one's tests.

<img src="https://raw.githubusercontent.com/gsemet/chantier/84d545912c6045264cecae5498756da8e227a0c0/docs/release-notes/2027-01-01-v0.21.0/rounds.png" alt="A change card of Chantier Web, showing round 2 of 3 before and round 2 of 5 after">

Changed: `/chantier:chief-of-staff` now starts the role over all your projects; use `/chantier:site-manager` for one project.

Changed: rounds 4 and 5 run on a stronger model and cost more, and you are no longer asked for them.

Changed: a fix that blocks delivery may be added without your yes.

## 🛠 Smaller changes

- **Other host.** A batch started on Claude Code or T3 Code can be resumed from the other.
- **Progress link.** On T3 Code, a session prints a read-only link to its batch's progress.
- **Machines.** A card names the machine its change runs on, and a guide adds one.
- **Orchestration share.** The Dashboard charts the part of the spend that goes to running the work.
- **Cheaper waits.** Agents wait for long commands in short slices, so they keep their cache.

<img src="https://raw.githubusercontent.com/gsemet/chantier/84d545912c6045264cecae5498756da8e227a0c0/docs/release-notes/2027-01-01-v0.21.0/share.png" alt="The Dashboard tile charting the orchestration share of the spend, one point per closed batch">

<details><summary><b>🐞 All fixes</b></summary>

- Fixed: an idle Chantier Web uses almost no CPU and stays reachable.
- Fixed: on a narrow screen, the Batches page opens with whole, readable columns.
- Fixed: on a narrow screen, the Batch view keeps its title and column head while you scroll.
- Fixed: a revoked Chantier Web key is refused even when replaced at once.
- Fixed: the machine guide's login fallback works.
- Fixed: a logged-in machine no longer sees folder paths of the Board's machine.
- Fixed: the command shown to a logged-in machine is complete.
- Fixed: the sliced wait stays under four minutes.
- Fixed: the Site Manager's command list includes the board command.
- Fixed: the multi-project watch only reports what still needs you.
- Fixed: an issue with no pull request links to its issue.

</details>

<details><summary><b>🛠 For contributors</b></summary>

- **Not exercised by an eval.**
  - The Site Manager rename. (proved by the scripted scenario)
  - The Chief of Staff over all projects, its watch and issue links. (proved by the scripted scenario)
  - The extra rounds, repair changes and earlier stacked starts. (proved by the scripted scenario)
  - Resuming on another host, the progress link, machine names and the orchestration chart. (proved by the scripted scenario)
  - The sliced waits, the idle Board, the narrow views and the other fixes. (proved by the scripted scenario)
  - The command list with the board command, which no check covers.
- Run 15 of the cost eval failed its audit (404 of 406 checks), so it proves none of these changes.
- A test that failed as time passed is fixed.

</details>

---

## Announcement thread (a draft you post)

# Announcement thread for 0.21.0

## 1/

I run several projects at once, and I hated finding a batch stopped overnight on one small question. Now one Chief of Staff tells me what waits for me across all of them, and batches keep moving. The old project role is renamed Site Manager. That is chantier 0.21.

Image: chief.png

## 2/

What changed, in detail:
https://github.com/gsemet/chantier/releases/tag/v0.21.0

## 3/

chantier is a free Claude Code, GitHub Copilot and T3 Code plugin, MIT licensed. Install it, or update it from its marketplace:
https://github.com/gsemet/chantier#install

🤖 Generated with [Claude Code](https://claude.com/claude-code)
