## Summary

The documentation diagrams had fallen behind how chantier works. None showed the retro critic, the read-only agent that judges each point of a retro before the user is offered it. Several roles, the T3 Code host, two things the surface server does and the Foreman's configured model were missing too.

## Deliverables

All diagrams under `docs/` were audited against the cards, configuration and docs of the base commit. Eleven changed, four did not.

| Diagram | What it now shows or says correctly |
| --- | --- |
| `cr-lifecycle` | the whole retro loop: draft points, the retro critic, the user's word, then the intake or a GitHub issue |
| `cr-lifecycle-simple` | the retro arrow passes the retro critic and the user's word |
| `release-driver` | the release's retro passes the critic; the owner's own remarks do not |
| `batch-lifecycle` | at the pause, kept points are offered with the Completion report, before any close; "every CR merged, cancelled or abandoned" |
| `cr-folder-lifecycle` | QA findings apart from kept retro points; two overflowing texts fixed |
| `how-chantier-works` | retro critic, demo explorer, conflict resolver, T3 Code, the Foreman's model; the words that invoke each mode |
| `how-chantier-works-simple-foreman` | the retro critic and the Foreman's model |
| `how-chantier-works-simple-direct` | the retro critic |
| `batch-flow` | the retro critic and the Debugger |
| `batch-flow-server` | the retro critic and the Debugger; Drivers run no watcher and the server sends them nothing |
| `surface-server` | the board's Griller and a logged-in client's command; the watcher's and the forge hub's exceptions |
| `batch-modes`, `batch-pace`, `cr-lifecycle-line`, `planning-modes` | unchanged: no content gap that a correction or an addition could fix |

The retro loop as the diagrams draw it:

```mermaid
flowchart LR
  P["Retro points: at a pause, from a release"] --> C["Retro critic: keep, merge or drop"]
  C -->|kept points only| U{"The user's word"}
  U -->|project point| I["1-inbox/"]
  U -->|chantier point| G["GitHub issue"]
```

## Blast radius

Grade: 1. Documentation drawings and their text versions only; no code, card or configuration changes. A plain `git revert` restores them.

## Autonomous decisions

- The retro critic is marked 🔬, so that it is not confused with the spec critic's 🧐.
- The two batch-flow overviews gain only the retro critic and the Debugger: no spec critic and no demo explorer.
- In `batch-flow-server`, the arrow between the Drivers and the server now points one way, because the server sends Drivers nothing.
- In `surface-server`, the count of the server's jobs in the header goes from four to six.
- No `README.md` image description was made false, so `README.md` is unchanged.

## Known gaps

- Ordered lists of models per role are not drawn: they do not exist yet on the base, where each role has one model.
- `cr-lifecycle` draws no Debugger and no Conflict resolver. Its implementation panel has no free place for them without being redrawn.
- `cr-lifecycle-line` puts the Verifier before the draft PR, while the PR is opened first. Fixing it means reordering the line's steps.
- In `planning-modes`, a dashed line crosses a text. This layout defect was there before.
- `surface-server` shows the forge hub's reads only, not the server's own read of a batch's PRs for a client that asks.

<details>
<summary>Details</summary>

## Changes

- Eleven `docs/*.svg` files and the text version (`docs/*-texts.md`) of each of the nine that have one.
- Each changed drawing's long description says what the drawing says; legends list the roles added.

## Human decisions

- Every diagram is audited, not only those about the retro loop.
- Nothing is drawn that does not exist on the base of this change; what is left out is listed in Known gaps.

## Impacts

Readers of the documentation see the retro critic, the missing roles and T3 Code. The renders of the eleven changed drawings show it.

## Test plan

- [x] New or changed tests: No behaviour change
- [ ] Local gates at `<sha7>`: `just check`
- [ ] Evidence: renders of the eleven changed drawings
- [ ] Review: approved at `<sha7>`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

## Internal references

CR-583 diagrams

🤖 Generated with [Claude Code](https://claude.com/claude-code)

</details>
