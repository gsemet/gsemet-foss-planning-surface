# PRs show before and after screenshots of what they change

## Goal

A pull request of chantier that changes something the user can see carries screenshots of it, before and after, taken by the PR's Verifier with the technique the project names. The owner (2026-12-09) wants the good-looking screenshots they have in markdown-okf-schema-studio. A PR whose change cannot be seen says nothing about screenshots and is not refused for it.

Scope (Q4b): the generic rule already exists in the distributed cards (`pr-template.md`: "Screenshots are attached with the forge's own CLI"). This CR adds no capture tool to the plugin. It writes down, in chantier's own repository, which technique takes the screenshots here, makes the Verifier take them, and retires the "pane screenshot from a real session" rule.

## What changes, area by area

### 1. A screenshot guideline in the repository (Q5, Q11, Q15, Q16.1, Q16.4, Q17, Q18)

- New rules file `.agents/guidelines/screenshots.guidelines.md` (the owner's name; the folder `.agents/guidelines/` does not exist yet and is created by this CR). `AGENTS.md` cites it in one bullet, so every agent of the project (Verifier, QA Driver, demo-explorer, the Coder who retakes docs images) reads it through the project's rules.
- It names the technique by need, never one tool for everything (Q15):
  - web board: `scripts/docs_screenshots.py` (Chromium driven by Playwright; area 2);
  - a terminal interface (`chantier live`) or a command's coloured output: a still image of the terminal; VHS is named as the means to bring a terminal to a state before the capture, and when VHS is not needed it is not used. A short clip only when the change moves; the Verifier chooses (Q13). The guideline only names VHS and says when to use it: no demo `.tape` file (Q16.4);
  - docs SVG diagrams: turned into images by a means the Coder finds (Q18, area 3).
- What a PR shows (Q1, Q2, Q6, Q17.3, Q18): the rule applies only to a PR whose change can be seen (a board page, a docs diagram, a command's coloured output). Such a PR carries a before and an after: the before taken on the base (main, or the PR below in a stack), the after at the PR's head. Variants (phone and desktop) only when the change touches them, otherwise one capture; the Verifier judges whether the change can be seen and which variants matter.
- Where the screenshots and the line go in the PR (Q18): in the PR's Deliverables section, not Impacts. Each pair is captioned with its before and after SHAs (seven characters) (Q19).
- When a visible change cannot be captured (the Claude mod's pane, a tool missing), the PR carries one line `No screenshot: <reason>` in Deliverables, accepted by the Verifier (Q17.4). The guideline lists the mod pane as the example and says no screenshot of it is taken (Q10).
- Every capture is made on the fictional demo folder (`docs/demo/`) or made-up paths, clock fixed, so no image shows the username or home folder (Q3; the look of `help pr-images` applies).
- Where the images are kept: `<work folder>/verifier/evidence/` of the CR, pairs listed in `before-after.md` (the Verifier's existing layout).
- How an image reaches a GitHub PR (Q17.1-2, reversing Q16.2): the images are uploaded as attachments to the forge with the forge's own means; no role pushes a side or assets branch, and none is named. `gh` has no image upload command, so the Coder must find and prove a means that really attaches an image to a PR on GitHub, and write the proof in the guideline. Where none works the Coder says so (guide, do not block). On GitLab, `glab`'s upload through the API is the generic route. The distributed cards do not name the means (Q4b).
- The guideline says the dark variant is added to the script with the first dark theme of the board, which has none today (Q18).

### 2. `scripts/docs_screenshots.py` takes a PR's before and after (Q9, Q14)

- Today it starts the board of the checkout it lives in on a copy of `docs/demo/` and writes `docs/web-board/<view>-pc.png` and `<view>-phone.png` (laptop 1400x860, phone 375x812, clock fixed at `2026-06-18T10:30:00Z`, light).
- It gains, with the no-argument behaviour unchanged: a way to choose the output folder, a way to take only the views the change touches, and a way to run against the board of another checkout (the detached base worktree for the before, the PR's worktree for the after), so one run gives a before and an after folder with the same file names. Option names are the Coder's.
- No dark variant in this CR (Q18, replacing Q16.6).
- `justfile`: a recipe for the PR use beside `docs-screenshots`, not part of `check`. `docs/web-board.md` ("Retaking the pictures") and `docs/demo/README.md` say the script also serves PRs.

### 3. Terminal and diagram captures tried for real (Q13, Q15, Q18)

- The Coder really tries, in this CR: one VHS capture on Windows, and one docs SVG diagram turned into a before and after image pair. It records in the guideline what worked, how it is run and where it is fetched, or that it did not work and what to use instead.
- VHS is not a dependency of the plugin or of `just check`. An agent asks the user before installing VHS (Q18).

### 4. Cards and rules (distributed text)

- `verifier.md` and `topics/verifier-before-after.md`: when the change can be seen, the Verifier, at its proof pass, takes the before (detached base worktree, as today) and the after (pushed head) following the project's screenshot guideline, keeps them in `verifier/evidence/` and lists them in `before-after.md` (Q19). The check that the PR's description carries them, or a `No screenshot: <reason>` line, belongs to the description pass. A visible change with neither is `NOT VERIFIED`, with a `Failed:` line telling the Driver what to attach or which line to write (guide, do not block). A PR whose change cannot be seen is not checked for screenshots and gets no line about them (Q18, replacing `No visual change: <reason>` of Q1 and Q7). The PR stays in draft because a PR without a VERIFIED verdict cannot be marked ready: no new rule (Q16.3).
- `pr-template.md`: its screenshots bullet says they go in Deliverables, captioned with SHAs, with the `No screenshot: <reason>` line where a visible change cannot be captured; "attached with the forge's own CLI" stays as the generic rule. `ship`'s image check stays as it is: the images are forge attachments, never links naming a commit (Q19).
- `investigator.md`: its evidence plan reads the project's guideline for the technique.
- `demo-explorer.md`, `qa-driver.md`, `topics/qa-results.md` (Q8): their screenshots follow the same guideline; no new duty beyond naming it.
- Cards that carry the user's-own-pane-screenshot route (`topics/pr-extras.md`, `pr-images.md`, `ask-lines.md`, `merge-stack-ready.md`, `merge-gaps.md`, `orders.md`'s `evidence:` note, `topics.json`'s "a screenshot gap") stay as a generic project-rule case, reworded where they name the pane (Q19). Rows A17 and D4 of `docs/protective-rules.md` stay true to the reworded text.
- The CLI is unchanged. Changed `help` topics keep their `review_by` as the repository's check demands.

### 5. The pane rule is removed (Q10, Q12)

- `AGENTS.md`: delete the bullet beginning "A change to what the CR board pane draws" (one screenshot from a real session, the "no screenshot of the pane from a real session" known gap). Replace it with one bullet citing `.agents/guidelines/screenshots.guidelines.md`.
- `CONTRIBUTING.md` ("The Claude Code mod", around lines 322-332): remove the sentences about the pane screenshot, running the head with `claude --plugin-dir <worktree>`, and the unproved points that only served it. Keep the account of how the hooks' tests stand in for the file system, process and session folder, and say the hooks' tests are the proof of the pane.
- The pending inbox item `1-inbox/pane-screenshots-as-permalinks-off-the-c` is superseded by this CR; the Chief of Staff trashes it at the merge (Q19).

### 6. Existing docs images redone once (Q14, Q16.5)

- When the work above is done, run the script once and commit the retaken `docs/web-board/*.png` (for instance `config-pc.png`, which predates the editor), by the script, not by hand; check each with the look of `help pr-images`.
- `docs/board-mod-*.png`, `direct-mode-session.png` and `status-report-done.png` stay as they are.

## Decisions of the grill, kept

Q1 the rule applies to a visible change (its "No visual change" line replaced by Q18); Q2 before and after; Q3 the PR's Verifier takes them, images with the username or home folder refused; Q4 attachments on the forge, never a side branch (Q16.2 reversed by Q17); Q4b the means of attaching on GitHub is the guideline's, proved by the Coder; Q5 generic rules distributed, technique in the project's guideline; Q6 variants only when touched; Q7 a visible change without screenshots or the line is flagged and the PR stays draft; Q8 demo-explorer, QA Driver and docs use the same system; Q9 web board by `docs_screenshots.py`; Q10 no screenshot of the mod pane; Q11 the guideline is a rules file cited by AGENTS.md; Q12 the pane rule removed; Q13 terminals: still image, clip only if it moves; Q14 docs images redone once; Q15 VHS is a means, not a rule; Q16 file name, draft by the VERIFIED rule, no `.tape`, pane and session images kept; Q17 no external branch, the rule applies only to a visible change, `No screenshot: <reason>` for one that cannot be captured; Q18 no line when nothing can be seen, screenshots in Deliverables, dark variant dropped, VHS and a docs diagram tried for real, ask before installing VHS; Q19 corrections listed in areas 4 and 5 and in the evidence.

## Out of scope

- A screenshot of the Claude mod's CR board pane (Q10).
- A site gallery with stable capture ids; any side or assets branch (Q17).
- A new CLI command, rail or check that reads images; a capture dependency in the plugin.
- A demo `.tape` file or terminal capture script (Q16.4).
- A dark variant of the script or of the docs images (Q18).
- Release notes' images (`help release-evidence`) and the release driver.
- Retaking `docs/*.png` that show the pane or a session (Q16.5).

## Evidence that proves it

- A PR that changes a board page: the Verifier's `verifier/evidence/` holds a before and an after (same view, size and fixed clock) produced by the script from the detached base worktree and the head; the PR's Deliverables show them, each pair captioned with its two seven-character SHAs; `before-after.md` lists them.
- A PR whose visible change carries neither screenshots nor `No screenshot: <reason>` gets `NOT VERIFIED` with a `Failed:` line and stays in draft; a PR with nothing to see is not failed for lacking them.
- This CR's own PR (it retakes docs images) shows before and after of `config-pc.png` as forge attachments, and the Verifier sees them render in the PR; the guideline records the proved attachment means, or says that none works.
- One VHS capture on Windows and one docs diagram's before and after exist as evidence of this CR, and the guideline records what each proved.
- `just docs-screenshots` with no argument writes the same set of file names as before; two runs in a row on one machine give the same bytes (Q19). The new options are exercised once in the Verifier's evidence.
- A search of `AGENTS.md`, `CONTRIBUTING.md` and the cards finds no rule that still asks a pane screenshot "from a real session" as chantier's own; AGENTS.md cites the guideline; `just check` passes.
- A look at every image kept or attached (`help pr-images`) finds no username or home folder.
- Any check added that guards a shipped file (for instance that AGENTS.md cites the guideline) reads `AGENTS.md` and the guideline at the head under test, not a copy; none is added unless the existing structure tests already hold a place for it.

## Questions for the Chief of Staff

None open for the spec. One point for the Coder to report, not a decision: whether any means really attaches an image to a GitHub PR given `gh` has no upload command (the owner was told, Q17); where none works the Coder says so and the guideline records it.
