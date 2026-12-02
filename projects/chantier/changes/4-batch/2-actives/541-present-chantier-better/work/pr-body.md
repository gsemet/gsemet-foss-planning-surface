## Summary

A reader who opened the README had to read a long list of bullets before learning what chantier is, who they talk to and how to watch it work. The board, which shows the whole system from outside, sat near the bottom of the README and promised a Grill button that is not shown in this version. Some documentation pages also described the web board's Configuration page and the models' setup as they were before the latest changes.

This PR opens the README with a short overview, presents the board as the way to see chantier from outside, and checks every documentation page against the code, fixing only what was false or stale. A test now fails when a page names a `chantier` command or a `/chantier:` skill that does not exist.

## Deliverables

The README now reads in this order: overview, "How Chantier works", then the board.

```text
README.md
  title, tagline
  overview (10 lines)             <- new: what, who does what, the board
  How Chantier works
  Seeing it from outside          <- moved up from near the end, rewritten
    what you see with no question asked of an agent
    four ways: web board, Claude Code pane, `chantier live`, `/chantier:status`
    a window: reads the forge, writes only the backlog and the configuration
  ...
```

| Page | What changed |
| --- | --- |
| README | overview; board section moved up; the false Grill sentence replaced by "the Grill button is not shown in this version"; `/chantier:configure` and the fallback list named |
| docs/web-board.md | Configuration has three tabs (Models, Timing, Limits), with the models' rows per host as the page shows them |
| docs/agents-and-models.md, use-cases, tutorial | how to choose a model, with `/chantier:configure` |
| docs/costs.md and others | T3 Code facts that were stale (cost not measured, roles, timing) |

```text
test_doc_pages_name_only_registered_commands_and_shipped_skills
  README + every docs/*.md  ->  each `chantier <cmd>` is a registered command
                                each `/chantier:<name>` is a shipped skill
```

The board is presented as a window: it reads, and writes only in the backlog and the project's configuration; you answer, approve and merge in your session. Choices made: the overview stays at 10 lines; the board's section keeps the existing screenshot and takes no new one; nothing in the pages talks of routing across projects or of report "cards" (chantier has neither).

## Blast radius

Grade: **1**. Markdown and one test; `git revert` restores the previous pages. The new test reads the pages at the head, so a later page that names an unknown command fails it, as intended.

## Autonomous decisions

- The README says the Grill button is not shown yet, as the code does, rather than promising it: the page must be true at the head.
- No page is added, renamed or moved, and no heading another file links to is renamed, so the documentation's later restructuring starts from the same paths.
- A statement already true is left as written; only false or stale statements are fixed.
- The new test sits in its own file, because adding it to `test_plugin_files.py` took that file past the repository's 400-line limit for a test file.

## Known gaps

- The batch budget on T3 Code (measuring a batch's spend there) is not in the branch this PR is based on, so no page says anything of it. `docs/costs.md` says that cost is not measured on T3 Code, which is true at this head; it is read again once that change lands below this one.
- `docs/web-board/config-pc.png` may predate the Configuration page's Timing tab; retaking it belongs to the change that reworks that page.
- The README says the project's `chantier.yaml` is among what chantier writes in the planning folder; with no external planning surface that file is at the repository root, not in the planning folder.
- The owner also supplied someone else's text about their own system, as inspiration. Its idea of five kinds of report has no counterpart in chantier, so none of it was reused; filing that idea as its own request is left to the owner.

<details>
<summary>Details</summary>

## Changes

- `README.md`: overview, board section, Grill sentence, configuration and fallback wording.
- `docs/web-board.md`, `docs/agents-and-models.md`, `docs/use-cases*.md`, `docs/tutorial-claude-code.md`, `docs/costs.md`, `docs/planning-folder.md`: facts fixed against the code.
- `skills/chantier/scripts/cli/tests/test_doc_pages.py` (new): the command and skill names test, reading the CLI's own parser for the command list.
- The README's "More" list also links the protective rules and the incidents pages; `docs/web-board.md` words the configuration events as the board writes them; `docs/agents-and-models.md` words the watcher's wake interval as the configuration reads it.

## Human decisions

- The owner asked for a better presentation of chantier in the README and the docs, with the board as the way to see the system from outside; the whole documentation, not only the README, is checked.
- The inspiration text is someone else's: nothing is copied or paraphrased, and ideas chantier does not have are not claimed.
- The Configuration page's rework is another change's; this one only keeps the text that names the page true.

## Impacts

README and docs read differently; no code or behaviour changes. No picture changes: the existing board screenshot stays.

## Test plan

- [x] New or changed tests (they fail on the previous code): the command and skill names test, `tests/test_doc_pages.py`
- [x] Local gates: `just check` pass at `2cbe911` (3359 passed, 39 skipped; earlier 3192 passed at `c04d068`); at `ebfecc6` carried from `2cbe911`: clean rebase, at `d54fc00` carried from `ebfecc6`: clean rebase
- [ ] Evidence: pages read against the code at `2cbe911` (table of pages in the work folder); at `ebfecc6` carried from `2cbe911`: clean rebase, at `d54fc00` carried from `ebfecc6`: clean rebase
- [x] Review: approved at `c04d068` (carried from `c04d068`: restacked to `2cbe911`, then to `ebfecc6`, then to `d54fc00`)
- [ ] Verified at `2cbe911` (second judgment, `work/verify.md`); at `ebfecc6` carried from `2cbe911`: clean rebase; re-verification pending at `d54fc00`
- [ ] CI at `d54fc00`: pending (`gh pr checks 526`: all five jobs pending when read); green at `c04d068`, carried from `c04d068`: restacked since, no record at the later heads


## Internal references

CR-541 chantier-presentation. Work files: work/docs-check-table.md, work/coder/r1.md, work/coder/r2.md, work/conflict-resolver/conflicts.md.

</details>
