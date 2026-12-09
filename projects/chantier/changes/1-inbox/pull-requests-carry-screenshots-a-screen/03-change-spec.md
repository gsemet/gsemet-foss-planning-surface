# Pull requests show before and after screenshots of what they change

## Goal

A pull request of chantier that changes something the user can see carries screenshots of it, before and after, taken by the PR's Verifier with a technique the project names. When nothing shows, the PR says so in one line. The owner (2026-12-09) wants the good-looking screenshots they have in markdown-okf-schema-studio.

Scope (answer Q4b): the general rule already exists in the distributed cards (`pr-template.md`: "Screenshots are attached with the forge's own CLI"). This CR does not add a capture tool to the plugin. It writes down, in chantier's own repository, which technique takes the screenshots here, makes the Verifier take them, and retires the old "pane screenshot from a real session" rule.

## What changes, area by area

### 1. A screenshot guideline in the repository (Q5, Q11, Q15, Q16.1)

- One new rules file, `.agents/guidelines/screenshots.guidelines.md` (the owner's name, Q16.1; the folder `.agents/guidelines/` does not exist yet in the repository and is created by this CR). `AGENTS.md` cites it in one bullet, so every agent of the project (Verifier, QA Driver, demo-explorer, and the Coder who changes the docs images) reads it through the project's rules.
- It names the technique by need, never one tool for everything:
  - web board and web pages: `scripts/docs_screenshots.py` (Chromium driven by Playwright; see area 2);
  - a terminal interface (`chantier live`) or a command's coloured output: a still image of the terminal. VHS is named as the means to bring a terminal to a state before the capture; when VHS is not needed it is not used (Q15, which corrects Q13). A short clip only when the change moves; the Verifier chooses (Q13). The guideline only names VHS and says when to use it: no demo `.tape` file for `chantier live` (Q16.4);
  - the docs diagrams (SVG): rendered as the docs already do; the guideline says so in one line, nothing new.
- It says what a PR shows (Q1, Q2, Q6): a visible change (a board page, a docs diagram, a command's coloured output) gets a before and an after; the before is taken on the base (main, or the PR below in a stack), the after at the PR's head; variants (light and dark; phone and desktop) only when the change touches them, otherwise one capture; the Verifier judges.
- It says every capture is made on the fictional demo folder (`docs/demo/`) or made-up paths, with the clock fixed, so no image shows the username or the home folder (the existing `help pr-images` look still applies; Q3).
- It says where the images are kept: `<work folder>/verifier/evidence/` of the CR, with the pairs listed in `before-after.md` (the existing Verifier layout).
- It says how an image reaches a GitHub PR (Q4, Q16.2): the owner left the choice to the Chief of Staff, who chose a side branch of raw blobs named after the change branch with `-assets` added (`<change branch>-assets`), the way markdown-okf-schema-studio does it: kept after the merge, it survives a restack, and its raw links go in the PR body. This is a means named by the project's guideline, as Q4b says; the distributed cards do not promise it. The Coder proves that these images render in a PR on this repository's visibility and writes the proof into the guideline. Where the means does not render, the Coder says so and proposes the next one (guide, do not block). On GitLab the forge's own upload stays the generic rule.
- It says no screenshot of the Claude mod's CR board pane is taken: too complex (Q10), in one line.
- The distributed cards do not name Playwright, VHS or the side branch. They change only to say "read the project's screenshot guideline" (area 4).

### 2. `scripts/docs_screenshots.py` takes a PR's before and after (Q9, Q14, Q16.6)

- The script today starts the board of the checkout it lives in, on a copy of `docs/demo/`, and writes `docs/web-board/<view>-pc.png` and `<view>-phone.png` (laptop 1400x860, phone 375x812, clock fixed at `2026-06-18T10:30:00Z`, light theme).
- It gains, with the current no-argument behaviour unchanged (`just docs-screenshots` keeps writing `docs/web-board/`): a way to choose the output folder, a way to take only the views the change touches, and a way to run against the board of another checkout (the detached worktree of the base for the before, the PR's worktree for the after), so one run gives a before folder and an after folder with the same file names. The exact option names are the Coder's to choose.
- A dark variant is built into the script in this CR, off by default, switched on only by a call whose change touches themes (Q16.6); the default output stays what the docs use (light).
- `justfile`: a recipe for the PR use beside `docs-screenshots` (not part of `check`), documented in the guideline. `docs/web-board.md`'s "Retaking the pictures" and `docs/demo/README.md` say the script now also serves the PRs.

### 3. Terminal captures (Q13, Q15, Q16.4)

- The guideline names VHS as a means to drive a terminal to a state and capture it (`chantier live`, a command's coloured output), on the demo folder, before and after, with no username or home folder in the image. VHS is not a dependency of the plugin nor of `just check`; the guideline says where it is fetched and how it is run. A capture that needs no driven state does not use it.
- No terminal capture script and no `.tape` file is written by this CR (Q16.4): the first terminal capture is done by the agent that needs it, following the guideline.

### 4. Cards and rules (distributed text)

- `verifier.md` and `topics/verifier-before-after.md`: when the CR changes what is seen, the Verifier takes the before (detached base worktree, as today) and the after (pushed head) of what the change shows, with the project's screenshot guideline (found through the project's rules), keeps them in `verifier/evidence/`, lists them in `before-after.md`, and checks that the PR's description carries them or the line `No visual change: <reason>`.
- A change that shows nothing: the PR body says `No visual change: <reason>` (Q1). The line goes in the PR's Impacts, or, where the PR body has no such section, in its Deliverables; `pr-template.md` says so in its existing screenshots bullet, and keeps "attached with the forge's own CLI" for the generic rule.
- Missing screenshot (Q7, Q16.3): a PR that changes what is seen and carries neither screenshots nor the `No visual change` line is flagged by the Verifier (`NOT VERIFIED`, with a `Failed:` line naming it). The PR stays in draft because a PR without a VERIFIED verdict cannot be marked ready; no new rule or rail for this. The Driver gets the reason and the way to fix it (what to take, with which guideline entry): guide, do not block. The CLI refuses nothing new.
- `investigator.md`'s evidence plan already asks for the kind of change and the technique: it reads the project's guideline for the technique; no other change.
- `demo-explorer.md` and `qa-driver.md` / `topics/qa-results.md` (Q8): their screenshots follow the same guideline (same means, same demo folder, same look at an image); no new duty beyond naming the guideline.
- `topics/merge-gaps.md` (its line about a project's rule asking a pane screenshot) and `topics/orders.md` (`evidence:` note "the user's screenshot of the board pane"): where they only describe a project rule in general they stay; where they name the pane they are reworded to a generic example.
- The CLI is unchanged. `help` topics that change keep their `review_by` as the repository's check demands.

### 5. The pane rule is removed (Q10, Q12)

- `AGENTS.md`: delete the bullet "A change to what the CR board pane draws ... carries ... one screenshot of the pane from a real Claude Code session ... Known gaps names it ("no screenshot of the pane from a real session") ...". In its place, one bullet that cites the new guideline (area 1).
- `CONTRIBUTING.md` ("The Claude Code mod" part, lines about "A change to the pane therefore carries one screenshot..."): remove the sentences about the screenshot, running the PR's head with `claude --plugin-dir <worktree>`, and the unproved points that only served that screenshot (replacement of the installed copy, pane drawn from it, Desktop, `/reload-plugins`). Keep what describes how the hooks' tests stand in for the file system, the process and the session's folder, and say that the hooks' tests are the proof of the pane (Q12).
- No screenshot of the Claude mod pane is taken by this system (Q10).

### 6. Existing docs images redone once (Q14, Q16.5)

- When the work above is done, run the script once and commit the retaken `docs/web-board/*.png` (for instance `config-pc.png`, which predates the editor), by the script, not by hand. Also check the images with the look of `help pr-images`.
- The other docs images (`docs/*.png`: `board-mod-*.png`, `direct-mode-session.png`, `status-report-done.png`) stay as they are (Q16.5): they show the pane or a session, which this CR leaves out.

## Decisions of the grill, kept

Q1 when a PR carries screenshots; Q2 before and after; Q3 the PR's Verifier takes them, images with the username or home folder refused; Q4 the images are attachments of the PR on the forge, not a side branch (read with Q16.2, which names the means for GitHub); Q4b the means of attaching on GitHub is left to the guideline; Q5 two parts (generic rules distributed, technique in the project's guideline); Q6 variants only when the change touches them; Q7 missing screenshot flagged, PR stays in draft; Q8 the demo-explorer, the QA Driver and the docs use the same system; Q9 the web board by `docs_screenshots.py`; Q10 no screenshot of the Claude mod pane; Q11 the guideline is a rules file cited by AGENTS.md; Q12 the pane rule removed; Q13 terminal interfaces by still image, clip only if it moves (corrected by Q15); Q14 existing docs images redone once; Q15 VHS is a means used only when needed; Q16 the guideline's file name, the side branch `<change branch>-assets` as the GitHub means (the Coder proves it renders), draft by the existing VERIFIED rule, VHS named without a `.tape`, pane and session images kept, dark variant built in the script and off by default.

## Out of scope

- The screenshot of the Claude Code mod's CR board pane (Q10).
- A site gallery with stable capture ids (the side branch itself is now the means for GitHub, Q16.2).
- A new CLI command, a new rail or a check that reads images; the plugin gains no capture dependency.
- A demo `.tape` file or terminal capture script (Q16.4).
- Release notes' images (`help release-evidence`) and the release driver: unchanged.
- The French page of the board, and the dark variants of the docs' own pictures (the docs images stay light).
- Retaking `docs/*.png` that show the pane or a session (Q16.5).

## Evidence that proves it

- A PR that changes a board page: the Verifier's `verifier/evidence/` holds a before and an after (same view, same size, same fixed clock) produced by the script from the detached base worktree and the head; the PR's description shows them; `before-after.md` lists the pair and both SHAs.
- A PR that changes nothing visible: its description carries `No visual change: <reason>`; the same PR without the line, or with no image, gets `NOT VERIFIED` and stays in draft.
- The side-branch means is proved: this CR's own PR (it changes docs images) shows before and after of `config-pc.png` through `<change branch>-assets` raw links, and the Verifier sees them render in the PR on this repository's visibility; the guideline records that proof, or says where it did not render and names the next means.
- `just docs-screenshots` with no argument produces the same files at the same paths as before this CR (a second run gives the same bytes, as `docs/web-board.md` says today); the new options, the dark variant included, are exercised once in the Verifier's evidence for this CR.
- A search of `AGENTS.md`, `CONTRIBUTING.md` and the cards finds no remaining rule that asks a pane screenshot "from a real session"; AGENTS.md cites `.agents/guidelines/screenshots.guidelines.md`; `just check` passes (the repository's tests of structure, cards and topics).
- A look at every image kept or attached (`help pr-images`) finds no username or home folder.
- A check that guards a shipped file reads that file at the head under test, not a copy: the check that AGENTS.md cites the guideline, if one is added, reads `AGENTS.md` and the guideline at the head. The Coder adds no such check unless the repository's existing structure tests already hold a place for it.

## Questions for the Chief of Staff

None open: the six earlier questions are answered by Q16. One point for the Coder to report, not a decision: whether the side-branch images render in a PR on this repository's visibility (area 1); if not, the Coder proposes the next means.
