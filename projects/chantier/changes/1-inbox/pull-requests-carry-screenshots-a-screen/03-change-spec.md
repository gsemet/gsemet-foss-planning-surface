# Pull requests show before and after screenshots of what they change

## Goal

A pull request of chantier that changes something the user can see carries screenshots of it, before and after, taken by the PR's Verifier with a technique the project names. When nothing shows, the PR says so in one line. The owner (2026-12-09) wants the good-looking screenshots they have in markdown-okf-schema-studio.

Scope (answer Q4b): the general rule already exists in the distributed cards (`pr-template.md`: "Screenshots are attached with the forge's own CLI"). This CR does not add a capture tool to the plugin. It writes down, in chantier's own repository, which technique takes the screenshots here, makes the Verifier take them, and retires the old "pane screenshot from a real session" rule.

## What changes, area by area

### 1. A screenshot guideline in the repository (Q5, Q11, Q15)

- One new rules file in the repository (working name `docs/screenshots.md`; see question 1), cited by a line of `AGENTS.md`, so every agent of the project (Verifier, QA Driver, demo-explorer, and the Coder who changes the docs images) reads it through the project's rules.
- It names the technique by need, never one tool for everything:
  - web board and web pages: `scripts/docs_screenshots.py` (Chromium driven by Playwright; see area 2);
  - a terminal interface (`chantier live`) or a command's coloured output: a still image of the terminal, taken with VHS when a terminal must be driven to a state first; when VHS is not needed it is not used (Q15, which corrects Q13). A short clip only when the change moves; the Verifier chooses (Q13);
  - the docs diagrams (SVG): rendered as the docs already do; the guideline says so in one line, nothing new.
- It says what a PR shows (Q1, Q2, Q6): a visible change (a board page, a docs diagram, a command's coloured output) gets a before and an after; the before is taken on the base (main, or the PR below in a stack), the after at the PR's head; variants (light and dark; phone and desktop) only when the change touches them, otherwise one capture; the Verifier judges.
- It says every capture is made on the fictional demo folder (`docs/demo/`) or made-up paths, with the clock fixed, so no image shows the username or the home folder (the existing `help pr-images` look still applies; Q3).
- It says where the images are kept: `<work folder>/verifier/evidence/` of the CR, with the pairs listed in `before-after.md` (the existing Verifier layout).
- It says how an image reaches the PR: as an attachment of the PR on the forge, not a side branch (Q4). The means of attaching is the guideline's to name (Q4b); see question 2.
- The distributed cards do not name Playwright or VHS. They change only to say "read the project's screenshot guideline" (area 4).

### 2. `scripts/docs_screenshots.py` takes a PR's before and after (Q9, Q14)

- The script today starts the board of the checkout it lives in, on a copy of `docs/demo/`, and writes `docs/web-board/<view>-pc.png` and `<view>-phone.png` (laptop 1400x860, phone 375x812, clock fixed at `2026-06-18T10:30:00Z`, light theme).
- It gains, with the current no-argument behaviour unchanged (`just docs-screenshots` keeps writing `docs/web-board/`): a way to choose the output folder, a way to take only the views the change touches, and a way to run against the board of another checkout (the detached worktree of the base for the before, the PR's worktree for the after), so one run gives a before folder and an after folder with the same file names. The exact option names are the Coder's to choose.
- A dark variant (and any other variant the guideline allows) is a choice of the call, off by default; the default output stays what the docs use.
- `justfile`: a recipe for the PR use beside `docs-screenshots` (not part of `check`), documented in the guideline. `docs/web-board.md`'s "Retaking the pictures" and `docs/demo/README.md` say the script now also serves the PRs.

### 3. Terminal captures (Q13, Q15)

- The guideline names VHS as the means to drive a terminal to a state and capture it (`chantier live`, a command's coloured output), on the demo folder, before and after, with no username or home folder in the image. VHS is not a dependency of the plugin nor of `just check`; the guideline says where it is fetched and how it is run. A capture that needs no driven state does not use it.
- No terminal capture script is written by this CR unless the guideline cannot be followed without one (question 4).

### 4. Cards and rules (distributed text)

- `verifier.md` and `topics/verifier-before-after.md`: when the CR changes what is seen, the Verifier takes the before (detached base worktree, as today) and the after (pushed head) of what the change shows, with the project's screenshot guideline (found through the project's rules), keeps them in `verifier/evidence/`, lists them in `before-after.md`, and checks that the PR's description carries them or the line `No visual change: <reason>`.
- A change that shows nothing: the PR body says `No visual change: <reason>` (Q1). The line goes in the PR's Impacts, or, where the PR body has no such section, in its Deliverables; `pr-template.md` says so in its existing screenshots bullet, and keeps "attached with the forge's own CLI" for the generic rule.
- Missing screenshot (Q7): a PR that changes what is seen and carries neither screenshots nor the `No visual change` line is flagged by the Verifier (`NOT VERIFIED`, with a `Failed:` line naming it); the PR stays in draft. The Driver gets the reason and the way to fix it (what to take, with which guideline entry): guide, do not block. The CLI refuses nothing new for this.
- `investigator.md`'s evidence plan already asks for the kind of change and the technique: it reads the project's guideline for the technique; no other change.
- `demo-explorer.md` and `qa-driver.md` / `topics/qa-results.md` (Q8): their screenshots follow the same guideline (same means, same demo folder, same look at an image); no new duty beyond naming the guideline.
- `topics/merge-gaps.md` (its line about a project's rule asking a pane screenshot) and `topics/orders.md` (`evidence:` note "the user's screenshot of the board pane"): check them against area 5; where they only describe a project rule in general they stay, where they name the pane they are reworded to a generic example.
- The CLI is unchanged. `help` topics that change keep their `review_by` as the repository's check demands.

### 5. The pane rule is removed (Q10, Q12)

- `AGENTS.md`: delete the bullet "A change to what the CR board pane draws ... carries ... one screenshot of the pane from a real Claude Code session ... Known gaps names it ("no screenshot of the pane from a real session") ...". In its place, one bullet that cites the new guideline (area 1).
- `CONTRIBUTING.md` ("The Claude Code mod" part around "A change to the pane therefore carries one screenshot..."): remove the sentences about the screenshot, running the PR's head with `claude --plugin-dir <worktree>`, and the unproved points that only served that screenshot (replacement of the installed copy, pane drawn from it, Desktop, `/reload-plugins`). Keep what describes how the hooks' tests stand in for the file system, the process and the session's folder, and say that the tests are the proof of the pane (Q12).
- No screenshot of the Claude mod pane is taken by this system: too complex (Q10). The guideline says so in one line.

### 6. Existing docs images redone once (Q14)

- When the work above is done, run the script once and commit the retaken `docs/web-board/*.png` (for instance `config-pc.png`, which predates the editor), by the script, not by hand. Also check the images with the look of `help pr-images`.
- The other docs images (`docs/*.png`: `board-mod-*.png`, `direct-mode-session.png`, `status-report-done.png`) are not retaken: they show the pane or a session, which this CR leaves out (Q10). See question 5.

## Decisions of the grill, kept

Q1 when a PR carries screenshots; Q2 before and after; Q3 the PR's Verifier takes them, images with the username or home folder refused; Q4 the images are attachments of the PR on the forge, not a side branch; Q4b the means of attaching on GitHub is left to the guideline; Q5 two parts (generic rules distributed, technique in the project's guideline); Q6 variants only when the change touches them; Q7 missing screenshot flagged, PR stays in draft; Q8 the demo-explorer, the QA Driver and the docs use the same system; Q9 the web board by `docs_screenshots.py`; Q10 no screenshot of the Claude mod pane; Q11 the guideline is a rules file cited by AGENTS.md; Q12 the pane rule removed; Q13 terminal interfaces by still image, clip only if it moves (corrected by Q15); Q14 existing docs images redone once; Q15 VHS is a means used only when needed.

## Out of scope

- The screenshot of the Claude Code mod's CR board pane (Q10).
- A side branch of assets (markdown-okf-schema-studio's `<branch>-assets`) and a site gallery with stable capture ids.
- A new CLI command, a new rail or a check that reads images; the plugin gains no capture dependency.
- Release notes' images (`help release-evidence`) and the release driver: unchanged.
- The French page of the board, and the dark variants of the docs' own pictures (the docs images stay light).
- Retaking `docs/*.png` that show the pane or a session.

## Evidence that proves it

- A PR that changes a board page: the Verifier's `verifier/evidence/` holds a before and an after (same view, same size, same fixed clock) produced by the script from the detached base worktree and the head; the PR's description shows them; `before-after.md` lists the pair and both SHAs.
- A PR that changes nothing visible: its description carries `No visual change: <reason>`; the same PR without the line, or with no image, gets `NOT VERIFIED` and stays in draft.
- `just docs-screenshots` with no argument produces the same files at the same paths as before this CR (a second run gives the same bytes, as `docs/web-board.md` says today); the new options are exercised once in the Verifier's evidence for this CR (the CR's own PR changes docs images, so its own PR shows before and after of `config-pc.png`).
- A search of `AGENTS.md`, `CONTRIBUTING.md` and the cards finds no remaining rule that asks a pane screenshot "from a real session"; AGENTS.md cites the guideline; `just check` passes (the repository's tests of structure, cards and topics).
- A look at every image kept or attached (`help pr-images`) finds no username or home folder.
- A check that guards a shipped file reads that file at the head under test, not a copy: the check that AGENTS.md cites the guideline, if one is added, reads `AGENTS.md` and the guideline at the head. The Coder adds no such check unless the repository's existing structure tests already hold a place for it.

## Questions for the Chief of Staff

1. Where does the guideline live and what is it called? Working name `docs/screenshots.md`, but `docs/` holds the user docs; `CONTRIBUTING.md` is the other candidate (a section), or a root file. Q11 says "a rules file in the repository, cited by AGENTS.md" and leaves the name open.
2. How does an image reach a GitHub PR (Q4, Q4b)? `gh` has no image upload to a PR body, and the answers leave the means to the guideline. The guideline must name one that works here; the answers do not say which (candidates: a draft release asset, an issue comment attachment through the web, GitLab's API only). Until the owner picks, the guideline would name none and the Verifier's rule "attached on the forge" would have no working means on GitHub. Should the Coder find and prove one, or does the owner choose?
3. Q7: "the PR stays in draft". Today, does a `NOT VERIFIED` already keep the PR in draft by the Driver's rails, so that the Verifier's `Failed:` line is enough? If not, which step marks it draft, and is it in this CR's scope?
4. VHS: is it acceptable that this CR names it in the guideline without adding a script or a `.tape` file, the first terminal capture being done by the agent that needs it? Or does the owner want one demo `.tape` for `chantier live` in this CR?
5. Q14 keeps the existing images "redone once"; the board-mod PNGs and `direct-mode-session.png` show the pane and sessions (left out by Q10). Confirm they stay as they are, or say that they are removed from the docs.
6. A dark variant of the board for a PR (Q6: light and dark when a theme changes): the script has a light scheme only. Should the script's option for the dark variant be part of this CR, as the spec says (off by default), or left until a change needs it?
