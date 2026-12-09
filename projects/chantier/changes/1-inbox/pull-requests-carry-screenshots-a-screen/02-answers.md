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
