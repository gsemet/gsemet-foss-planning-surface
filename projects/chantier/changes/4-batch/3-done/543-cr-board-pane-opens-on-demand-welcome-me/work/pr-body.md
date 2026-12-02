## Summary

Loading the `chantier` or `chief-of-staff` skill opened the CR board pane by itself. In a folder with no `STATUS.json` (a planning surface's project, for instance) it then showed "No chantier status here: STATUS.json not found.", a pane nobody asked for. After this change the pane opens only when the user runs `/chantier-board` (the same command closes it, as before), and the first-turn welcome of every role now ends with the ways to reach the board, so the user knows how to open it.

## Deliverables

The pane no longer opens on a skill load. The hook that reads a skill load keeps only what is not the pane: it returns the prompt unchanged and records the role skill so the reload line after a compaction still works.

```mermaid
flowchart LR
  A[skill load] --> B[skill.prompt hook]
  B --> C[prompt returned unchanged]
  B --> D[role recorded for the reload after a compaction]
  E[/chantier-board/] --> F[command.run]
  F --> G[pane opens, or closes when shown]
```

The welcome (the first-turn topic of the Chief of Staff and the Griller) and the router's question about the role now end with the board's entry points:

| Entry point | What the welcome says | Where |
| --- | --- | --- |
| `/chantier-board` | shows or hides the board pane | Claude Code only; the line is left out on other hosts |
| `chantier live` | the terminal client of the surface server, with the address read from `STATUS.json`'s `services.server.url` (it holds no key), or "no server running" and that `chantier webui` starts one | every host |
| `chantier webui` | prints the web board's link with its key and starts the server when none runs | every host |

Choices: the welcome names the command that prints the private link and never writes the link or the key (a welcome goes into the transcript), and the agent does not run `webui` to fill the welcome in, since that command starts a server and prints the key. The pane's drawing, its "No chantier status here" view (still shown to a user who runs `/chantier-board` there), the CLI and the other cards are unchanged.

**No screenshot of the pane from a real session yet** (see Known gaps).

## Blast radius

Grade: 1

A mod hook, two card lines, two doc sentences and tests; a `git revert` restores the previous behaviour. Nothing in the CLI changes.

## Autonomous decisions

- The `/chantier-board` line is given for Claude Code only; T3 Code, which runs the same harness, is not claimed because the pane there was never tried.
- The welcome keeps its skip rule (the user knows chantier, or their first request is `init`): the entry points follow the welcome and are skipped with it.
- The address of the server comes from `STATUS.json` only; with no planning folder the welcome says no server runs. No new command prints it.
- The first-turn topic is a single file in this tree (`topics/first-turn.md`), so the entry points are its last bullet; no new topic is added and the topic wiring is unchanged.
- In the hook tests, the helper that opened the pane through a skill load now opens it through `/chantier-board` (it runs the command again if the first run closed a shown pane), so every board test still starts from an open pane.

## Known gaps

- No screenshot of the pane from a real session: the user is asked for one, running this PR's head, showing `/chantier-board` opening the pane in a session where no skill was loaded for it.
- The `/chantier-board` line is not given on T3 Code (see Autonomous decisions), and a one-line change to the card adds it once the pane is tried there.

<details>
<summary>Details</summary>

## Changes

- `hooks/register.tsx`: the `PANE_SKILLS` constant and the pane opening in the `skill.prompt` hook are removed; the hook still records `chantier`, `chief-of-staff` and `griller` for the compaction reload line; its comment is rewritten. `/chantier-board` is untouched.
- `hooks/register.test.tsx`: the two tests that expected a skill load to open the pane become one parametrized test over five skills (prompt unchanged, no pane opened); the other board tests open the pane through `/chantier-board`; the two tests that still called `skill($)` now call `openBoard($)` (amended at `b2cfdf3`, after `just mod` was red).
- `clients/web/js/i18n/en-help.js`, `clients/web/js/i18n/fr-help.js`: the web Help strings now say the pane opens with `/chantier-board` only (they still said "or by loading the Chief of Staff"); amended at `3613d64`. The shipped-text test is renamed `test_no_shipped_text_says_a_skill_load_opens_the_pane` (renamed from its earlier `_card_` name) and now scans `*.js` as well as `*.md`.
- `skills/chantier/references/topics/first-turn.md` and `skills/chantier/SKILL.md`: the entry points close the welcome and the router's role question.
- `docs/boards.md`, `README.md`: the sentences that said a skill load opens the pane now say the command opens it.
- `skills/chantier/scripts/cli/tests/test_help_topics.py`: two parametrized tests on the shipped files: the welcome and the router's question name the three entry points and hold no key or `?k=`, nor ask for `webui` to be run; no shipped card, agent file or web Help string says a skill load opens the pane (`test_no_shipped_text_says_a_skill_load_opens_the_pane`, which scans `*.md` and `*.js`).

## Human decisions

- The pane opens only on the board command, and the first-turn welcome of every role (router, Chief of Staff, Griller) ends with the entry points: the pane's command under Claude Code, the surface server's address for `chantier live`, and the web board's link with its key through `chantier webui`.

## Impacts

Users no longer get a pane when a chantier skill loads; they open it with `/chantier-board`, and the first-turn welcome tells them how. No visual change to the pane itself.

## Test plan

- [x] New or changed tests (they fail on the previous code; two of the five skill-load cases fail on the base `55f9b45`, shown at `1c5ec2a`): the hook's parametrized skill-load test, the card test for the welcome's entry points, the shipped-text test for the pane-on-load sentence, renamed and widened to `*.js` at `3613d64` (`test_help_topics.py`: 31 passed at `3613d64`)
- [x] Local gates at `3613d64`: `just check` (3297 passed, 39 skipped), `just mod` (126 pass, 0 fail), `test_help_topics.py` (31 passed) (record: CR-543's notes)
- [ ] Evidence: before at `55f9b45`, after at `1c5ec2a` (carried from `1c5ec2a`: restacks since): no screenshot yet (Known gaps)
- [x] Review: approved at `1c5ec2a` (reviewed at `55f9b45` plus the working tree, committed as `1c5ec2a`; carried from `1c5ec2a`: restacks, the two-call test fix and the help-string fix since)
- [ ] Verified: carried from `1c5ec2a`; re-verification pending at `3613d64`
- [ ] CI at `3613d64`: pending (`gh pr checks 521`: all five jobs pending when read); green at `1c5ec2a` (carried from `1c5ec2a`)

## Internal references

CR-543 board-pane-opens-on-demand-welcome-me, batch batch-33 (a stack, on top of CR-540's branch). Work files: `work/r1.md`.

</details>
