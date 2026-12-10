# Answers

## Q1 When a PR carries screenshots
As soon as the change can be seen (a board page, the CR board pane, a docs diagram, a command's coloured output). When nothing shows, the PR says so in one line with the reason ("No visual change: ..."), as in markdown-okf-schema-studio. (The owner chose the recommended option, 2026-12-09.)

## Q2 What the screenshots show
Before and after: before taken on the base (main, or the PR below in a stack), after at the PR's head. (The owner chose the recommended option, 2026-12-09.)

## Q3 Who takes them
The PR's Verifier, as in markdown-okf-schema-studio: it already proves the change at the pushed head, it takes the images too and keeps them in the CR's folder. The existing rule stands: an image that shows the username or the home folder is refused. (The owner chose the recommended option, 2026-12-09.)

## Q4 Where the images live
Chosen by the owner: attachments of the PR on the forge (the forge's own tool), not a side branch. Open point raised by the Chief of Staff, to confirm: on GitHub `gh` has no command that uploads an image to a PR body; GitLab's `glab` can upload through its API. See Q4b.

## Q5 How a screenshot is taken: two parts
The owner: there are two parts. The skill and the CLI that are distributed give the general rules (any project); and, in a project (chantier itself here), a guideline written in the project says which technologies to use to take the screenshots there. So no capture tool is baked into the distributed plugin; the project's guideline names the means.

## Q6 Variants
Only when the change touches them: light and dark when a colour or theme changes, phone and desktop when a layout changes; otherwise one capture. The Verifier judges. (The owner chose the recommended option.)

## Q4b Attachment means, and the scope of this CR
The owner (2026-12-09): the generic part should already be the case (the general rule exists: pr-template.md, "Screenshots are attached with the forge's own CLI"), so this CR concentrates on the chantier project itself: which capture technique to use there. The means of attaching on GitHub (where `gh` has no image upload) is left to the project's guideline, not promised by the cards.

## Q7 Missing screenshot
When a PR changes what is seen and carries no screenshot and no "No visual change: <reason>" line, the Verifier flags it and the PR stays in draft; the Driver gets the reason and the way to fix it (guide, do not block).

## Q8 Other users of the system (besides PRs)
The end-of-stack demo (demo-explorer), the QA Driver's findings, and the docs (docs/ screenshots such as config-pc.png, redone by the same means instead of by hand).

## Q9 Web board
Reuse and extend `scripts/docs_screenshots.py` (Chromium driven by Playwright, on the fictional demo folder `docs/demo/`, laptop and phone sizes, fixed clock): for a PR it takes the "before" (on the base) and the "after" (at the PR's head) of the views the change touches. (The owner chose the recommended option, 2026-12-09.)

## Q10 The CR board pane (the Claude Code mod)
No screenshot for the Claude mod: too complex (owner, 2026-12-09). The owner suggests: for a terminal UI, capture it easily, perhaps even with VHS (a tool that records a terminal session as images or a clip); for the web UI, it is web, so it can be captured. Consequence to settle in the spec: the AGENTS.md rule that a change to the CR board pane carries one screenshot from a real session (and the "no screenshot of the pane from a real session" known gap, and CONTRIBUTING.md's section on running the head) no longer applies.

## Q11 Where the project's guideline lives
A rules file in the repository, cited by AGENTS.md (like markdown-okf-schema-studio's guidelines); every agent of the project (Verifier, QA Driver, demo-explorer) reads it through AGENTS.md; the distributed cards only change to say "read the project's screenshot guideline". (The owner chose the recommended option, 2026-12-09.)

## Q12 The pane rule
Removed (owner, 2026-12-09, recommended option): AGENTS.md's rule that a change to the CR board pane carries one screenshot from a real session, the "no screenshot of the pane from a real session" known gap it implies, and the part of CONTRIBUTING.md about running the PR's head in a real session for it are dropped. The hooks' tests stay the proof of the pane.

## Q13 Terminal interfaces
VHS for `chantier live` and the coloured output of commands: a still image, and a short clip only when the change moves (the Verifier chooses). Before and after, on the demo folder, with no username or home folder in the image.

## Q14 Existing docs images
Redone once, with the new means, when this CR is done (for instance `docs/web-board/config-pc.png`, which predates the editor), by the script, not by hand.

## Q15 VHS is a means, not a rule (owner, 2026-12-09)
VHS may be used to bring a terminal to the desired state before the capture, but the agent uses the right tool for the need: when VHS is not needed, it is not used. This corrects Q13: the project's guideline names the tools by need (Playwright for the web board, VHS where a terminal must be driven to a state), never VHS as the default for everything.

## Q16 Answers to the spec writer's open questions (owner, 2026-12-09)
1. The guideline's file: `.agents/guidelines/screenshots.guidelines.md` (the owner's own name; the repository's guidelines folder, cited by AGENTS.md).
2. The means of getting an image into a GitHub PR: the owner left the choice to the Chief of Staff: a side branch of raw blobs named after the change branch with `-assets` added (the way markdown-okf-schema-studio does it, proved there; kept after the merge; survives a restack), its raw links in the PR body. The Coder proves it renders in the PR on this repository's visibility and writes the proof into the guideline; where the means does not render, the Coder says so and proposes the next one (guide, do not block).
3. Draft: a PR without a VERIFIED verdict cannot be marked ready, so it stays in draft; no new rule.
4. The guideline only names VHS and when to use it; no demo `.tape` file for `chantier live`.
5. The docs images that show the pane or a session (`board-mod-*.png`, `direct-mode-session.png`, `status-report-done.png`) stay as they are.
6. The dark variant is built in the script, off by default, switched on only when a change touches themes.

## Q17 Answers to the spec critic's behaviour questions, first four (owner, 2026-12-09)
1-2. No external branch: this reverses Q16.2. The images are uploaded as attachments to the forge with the forge's own means, never through a side branch, and no role pushes any assets branch. Open (told to the owner): `gh` has no image upload; the Coder must find and prove a means that really attaches an image on GitHub, write the proof in the guideline, and where none works say so (guide, do not block).
3. "Not every PR will have a screenshot" (owner): the rule lives in chantier's project guideline, and applies only to a PR whose change can be seen. A PR with nothing to show carries no screenshot and is not failed for it. How the PR says so is asked again (Q18).
4. A PR whose visible change cannot be captured (the mod pane, a tool missing) carries one line `No screenshot: <reason>`, accepted by the Verifier; the guideline lists the mod pane as an example.

## Q18 Answers to the spec critic's other behaviour questions (owner, 2026-12-09)
- Nothing to show: a PR whose change cannot be seen carries no line about screenshots ("no screenshot, no mention") and is not refused for it; the Verifier judges whether the change can be seen, and a PR that shows a visible change with neither screenshots nor a `No screenshot: <reason>` line is NOT VERIFIED. This replaces the `No visual change: <reason>` line of Q1 and Q7.
- The screenshots, and the `No screenshot: <reason>` line, go in the PR's Deliverables section (visible), not in Impacts.
- The dark variant is dropped from this CR: the board has no dark theme today; the guideline says to add the option with the first dark theme. This replaces Q16.6.
- VHS and the docs SVG diagrams: the Coder really tries them in this CR (one VHS capture on Windows, and one docs diagram turned into before and after images) and records the proof in the guideline; an agent asks before installing VHS.

## Q19 Corrections the spec writer makes with no question (the critic's points 9 to 13)
- The capture is the Verifier's at its proof pass; the check "the PR's description carries them or the line" is the description pass's; the `Failed:` line tells the Driver what to attach or which line to write.
- The cards that carry the user's-own-pane-screenshot route (`pr-extras.md`, `pr-images.md`, `ask-lines.md`, `merge-stack-ready.md`, `topics.json`'s "a screenshot gap") stay as a generic project-rule case, reworded where they name the pane; rows A17 and D4 of `docs/protective-rules.md` stay true to the reworded text.
- The pending inbox item `1-inbox/pane-screenshots-as-permalinks-off-the-c` is named in the spec as superseded by this CR (the Chief of Staff trashes it at the merge).
- The Evidence about `just docs-screenshots` reads "the same set of file names as before; two runs in a row on one machine give the same bytes".
- Each pair of images in the PR is captioned with its before and after SHAs (seven characters).
- `ship`'s image check and the cards' "attached with the forge's own CLI": the images are attachments of the forge, never links naming a commit, so `ship`'s check stays as it is.
