## Release v0.19.0

Version: **0.19.0**, a minor bump: the batch ships new features (a DAG tab, a Demo driver, free-slot handling and a surface-wide Driver cap) and many board changes, and no breaking change. 55 changes since v0.18.0.

- Long gate `scenario` passed at b5912499 (the first run failed three checks of `surface-board` under load, the unit passed 413/413 alone, the second full run passed).
- `just check`: 4877 passed.
- Claims: `evals/results/claims-v0.19.0.md`; closing cost eval run 13 (passed, 436/436, $10.96).

Known gaps: the CR folder's `report.md` and `conversation.md` were not written when this PR was prepared; the single picture is the repository's own DAG screenshot, cropped.

---

<h1 align="center">chantier 0.19.0</h1>

<p align="center"><b>A feature release: a DAG view of a batch, a Demo driver and Drivers that never leave a slot idle</b></p>

<p align="center"><sub>55 changes since 0.18.0 · Claude Code, GitHub Copilot and T3 Code · MIT</sub></p>

<p align="center">
<a href="https://github.com/gsemet/chantier#install">Install</a> ·
<a href="https://github.com/gsemet/chantier/blob/v0.19.0/docs/tutorial-claude-code.md">Tutorial</a> ·
<a href="https://github.com/gsemet/chantier/blob/v0.19.0/docs/use-cases.md">Use cases</a> ·
<a href="https://github.com/gsemet/chantier/compare/v0.18.0...v0.19.0">Full changes</a>
</p>

---

## 🗺 See a batch as a DAG

The Batch page has a new DAG tab. Changes are small cards laid out in layers from top to bottom, with an arrow wherever one must finish before another can start. The Batch views also open on a full page, and the zoom now lives in the address, so you can share what you see.

<img src="https://github.com/gsemet/chantier/blob/6a5685b43fc50390458f0f666d1fc629000781ec/docs/release-notes/2026-12-18-v0.19.0/batch-dag.png?raw=true" alt="The Batch page's DAG tab: small change cards in layers, joined by dependency arrows, beside the pull requests to review">

## 🎬 Let a Demo driver prepare your visit

Before you review what a stack or a batch delivers, a Demo driver puts the environment on the right commit and writes the visit file the Chief of Staff guides you from. It writes no code.

## 🚦 No free slot left idle

The Foreman now fills free slots at once, and a slot left idle raises an alarm. You can also cap the Drivers running across a whole planning surface, and the batch Timeline shows the project's slots over time.

## 🛠 Smaller changes

- **One Batch Graph** for one or many projects, in aligned bands, and a Batches page under All projects with one graph column per running batch.
- **Closed batches** draw their Timeline, Gantt and Time cards from their record, which now keeps each change's times.
- **Timeline.** The hours and lead line stay on top, and a click keeps runs lit.
- **Gantt.** Arrow origins are shown.
- **Sidebar.** It collapses to a strip of icons, and the menu moves to the bottom on narrow windows.
- **Kanban.** A soft shadow shows where a column still scrolls, and cards zoom down to very small.
- **Pull requests** show as one capped block.
- **Grill state.** A change is marked at any grill stage, and a paused batch shows as a banner.
- **Costs.** A green READY TO CLOSE stamp shows on a paused batch whose changes have all ended.
- **Links** take the theme colour, and change or pull request numbers stay on one line.
- **Status for one change**, and a bare `context: not measured` line on T3 Code and Copilot.
- **Repeat passes.** A verdict carries over a clean move, a repeat pass is briefed with its delta, and a drifted description is noted.
- **The Griller** shows its mocks in the current look, recaps each round and ends clearly.

<details><summary><b>🐞 All fixes</b></summary>

- Fixed: the DAG card keeps its number and badge on one row.
- Fixed: the Gantt spreads arrow-origin pills that would meet.
- Fixed: Ctrl or Cmd+Enter on a Timeline block adds its run to the selection.
- Fixed: the dashed arrows for met dependencies are drawn, and narrow cards stay whole.
- Fixed: the sidebar fold button keeps its own size.
- Fixed: a never-taken change's closed Time card reads as live, and the closed Gantt's labels are tidier.
- Fixed: the slot box keeps its text in view and its width equal to its stretch.
- Fixed: change identifiers and figures stay whole in narrow lists.
- Fixed: every board page is laid out by the width it really has.

</details>

<details><summary><b>🛠 For contributors</b></summary>

- **Not exercised by an eval.**
  - The DAG tab, the Batch Graph, the Batches page, the closed batch views, the Timeline, Gantt, sidebar, Kanban and Costs changes, and the board's link, layout and narrow-list fixes. (proved by the scripted scenario, except the DAG card's row, the slot box's text and the narrow lists' identifiers, which no check covers)
  - The Demo driver. (proved by the scripted scenario)
  - The Foreman filling free slots, the idle slot alarm, the surface-wide cap on Drivers and the slots over time. (proved by the scripted scenario)
  - Status for one change, and the bare `context` line on T3 Code and Copilot. (proved by the scripted scenario)
  - A verdict carried over a clean move, repeat passes briefed with their delta, and a drifted description noted. (proved by the scripted scenario)
  - The Griller's current-look mocks, recaps and clear ending. (proved by the scripted scenario)
  - The grill stage mark and the paused batch banner. (proved by the scripted scenario)
  - The quiz boots of a role with brief options and the file names in the forge's comments, which no check covers.
- Run 13 of the closing cost eval passed (436 of 436 checks, $10.96) but brought none of these changes to the test; its stack of five sandbox changes met no board page, Demo driver or slot cap.
- The CLI's scope moved from `AGENTS.md` to a root `CONSTITUTION.md`.
- The server is now named Chantier Board and its clients Chantier Web and Live; the docs pictures of the web board are retaken.
- The cards' size figures are raised to the cards' exact size, and the worker cards fit their byte figures.
- Worker notes now open with a verdict block the Driver reads first, and a Driver verifies once.
- Test fixes: the surface slots tests' clocks are fixed in 2030, the pan drag's Node harness gets an `Element` global for Node 24, and the scenario follows the take stack words and the unhold order.

</details>

---

## Announcement thread (draft, the user posts it)

# Announcement thread for 0.19.0

## 1/

I used to read a stack's order out of a list and hope I had the dependencies right. The Batch page now has a DAG tab that draws it, layered, with an arrow wherever one change waits for another. The Foreman also fills free slots at once now, and a Demo driver sets up my visit before I review. That is chantier 0.19.

Image: batch-dag.png (see the notes above)

## 2/

What changed, in detail:
https://github.com/gsemet/chantier/releases/tag/v0.19.0

## 3/

chantier is a free Claude Code, GitHub Copilot and T3 Code plugin, MIT licensed. Install it, or update it from its marketplace:
https://github.com/gsemet/chantier#install
