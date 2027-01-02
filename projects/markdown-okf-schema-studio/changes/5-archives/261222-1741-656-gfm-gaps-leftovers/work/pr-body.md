## Summary

The Strikethrough button did nothing useful on `5~10~20` with the caret in `10`: it inserted an empty pair of tildes inside the word, or wrapped the selection in three tildes, and `10` was never struck. A single tilde glued to text opens and closes nothing, so the writer's intent (strike `10`) was lost. This change makes the button strike it, and closes the other loose ends of the GitHub Flavored Markdown gap work: the CFM page now shows that a real address such as `ana@163.com` is not a link, and three behaviours that already held are pinned by tests and by the requirements.

## Deliverables

The button, with the caret in `|` and a selection in `[ ]`:

| Before the press | After |
| --- | --- |
| `5~1\|0~20` | `5~~1\|0~~20` (`10` struck) |
| `5~[10]~20` | `5~~[10]~~20` |
| `~x\|~y` (only the closing tilde glued) | `~~x\|~~y` |
| `a~[x]~ b` (only the opening tilde glued) | `a~~[x]~~ b` |
| `say ~fo\|o~ now` (a pair that already strikes) | `say fo\|o now` (unchanged: the press removes it) |

A second press on `5~~1|0~~20` removes the pair, as for any `~~` pair. The cell editor's button uses the same function.

- CFM page, "Where CFM 0.1 differs from GFM": the address row now gives `ana@163.com` and `x@1password.com` as examples of addresses that are text, since the part after the `@` starts with a digit. CFM stays 0.1 and the numbered examples do not change.
- A real VS Code window scenario proves Ctrl+E (Cmd+E on macOS) turns the selected text of an open table cell into inline code, keeps the cell open and focused, and does not open Quick Open.

## Changes

- `src/page/modules/inlineEditActions.ts`: `toggleStrikethrough` turns the two single tildes around the word or selection into pairs when at least one of them is glued to text.
- Tests: the button rows in block and cell scope (each result rendered to one `del`), rendering of a tilde glued on one side of a pair on both parser paths, the cell editor and the raw copy, the nine disallowed tags inside removed containers written in a sentence or across a blank line, and the real-window table cell scenario with its capture registration.
- Requirements: SwRS EDIT-129 (S4 rows), GFM-014 (S3 row and criteria), PREVIEW-012 (S7 limit stated and pinned), TABLE-012 (verification note); dated entry in the requirements log.
- `docs/cfm/0.1/index.md` address row, and the Unreleased changelog line.

## Impacts

No visual change besides the button's result. A tilde glued on one side of a pair still renders as written; the renderer is unchanged.

## Blast radius

Grade: 1. The only code change is one function of the page's edit actions; the rest is tests, requirements and a documentation row. A plain `git revert` restores the previous behaviour.

## Autonomous decisions

- Where one of the nine disallowed tags sits inside a removed container written in a sentence or cut by a blank line, the container's tags go and the nine tags show as text. The requirement states it as a limit and a test pins it, with no code change.

## Known gaps

- **UNVERIFIED:** macOS Cmd+E in a table cell is proven by the simulated runtime test only; the real-window scenario runs on Windows locally and on Linux in CI.

<details>
<summary>Details</summary>

## Human decisions

- Real addresses with a digit after the `@` stay text, declared on the CFM page.
- A glued single tilde around a word becomes a pair when the button is pressed; a press always strikes.
- The limit of the disallowed tags inside removed containers is kept and declared.

## Test plan

- [x] New or changed tests (they fail on the previous code): the button test fails on the previous code at `e4516b2`; the rendering and container rows pin behaviour main already gives
- [x] Requirements: SwRS updated, `just requirements-update` and `just requirements-lint` pass
- [x] Changelog: one `fix:` line under `## Unreleased`, naming PR #764
- [x] Local gates at `37b676d` (carried over the rebase, no source change since): `just check` ran: every step passes except `release-tests` (10 failures, scoop shim of the machine, files this change does not touch) and the `test/site` part of `unit`, which needs the web host bundle; the targeted unit tests of the change (120) pass; the Ctrl+E scenario passes on Windows. Both failing parts are green in CI at `ebe3b5e`.
- [x] Review: approved at `37b676d` (recorded before the rebase as `b878a68`), `596125a` (changelog line) and `ebe3b5e` (log blank line)
- [x] Verified at `ebe3b5e`: the changed file (the requirements log) and the forge's checks re-checked there, the rest carried from `596125a`
- [x] CI green at `ebe3b5e`: every non-skipped check of the pull request, and the heavy run (integration, acceptance, perf, stress)

</details>

## Internal references

CR-656 gfm-gaps-leftovers, batch-16.
