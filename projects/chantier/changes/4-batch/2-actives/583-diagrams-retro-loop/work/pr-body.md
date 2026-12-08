## Summary

The documentation diagrams had fallen behind how chantier works. None showed the retro critic, the read-only agent that judges each point of a retro before the user is offered it. Several roles, the T3 Code host, parts of what the surface server does and the Foreman's configured model were missing too.

## Deliverables

All diagrams under `docs/` but the logo were audited against the base commit `076a3dc`. Thirteen changed, two did not. `references/` below is `skills/chantier/references/`.

| Diagram | Result | Source |
| --- | --- | --- |
| `batch-flow` | changed: the retro critic and the Debugger | `skills/chantier/roles.yaml`, `references/topics/retro.md` |
| `batch-flow-server` | changed: the retro critic and the Debugger; Drivers watch no events and the server sends them nothing | `skills/chantier/roles.yaml`, `AGENTS.md` |
| `batch-lifecycle` | changed: at the pause, the critic checks the points against the sources and the kept ones are offered before any close; "every CR merged, cancelled or abandoned" | `references/topics/retro*.md`, `references/retro-critic.md`, `references/concepts.md` |
| `batch-modes` | no change: names no retro, model, host or missing role | `references/concepts.md`, `skills/chantier/roles.yaml` |
| `batch-pace` | no change: an example of three batches, with nothing it should name | `references/concepts.md`, `skills/chantier/roles.yaml` |
| `cr-folder-lifecycle` | changed: QA findings apart from kept retro points; two overflowing texts fixed | `references/topics/retro-route.md` |
| `cr-lifecycle` | changed: the whole retro loop; the Debugger and the Conflict resolver | `references/topics/retro*.md`, `references/retro-critic.md`, `references/debugger.md`, `references/conflict-resolver.md` |
| `cr-lifecycle-line` | changed: draft PR, then CI, then the Verifier | `references/topics/cr-ship.md` |
| `cr-lifecycle-simple` | changed: the retro arrow passes the critic and the user's word | `references/topics/retro-route.md`, `references/retro-critic.md` |
| `how-chantier-works` | changed: retro critic, demo explorer, conflict resolver, T3 Code, the Foreman's model, the words that invoke each mode | `skills/chantier/roles.yaml`, `references/topics/demo.md`, `docs/hosts.md`, `config/chantier.defaults.yml`, `README.md` |
| `how-chantier-works-simple-direct` | changed: the retro critic | `references/topics/retro-critic.md` |
| `how-chantier-works-simple-foreman` | changed: the retro critic and the Foreman's model | `references/topics/retro-critic.md`, `config/chantier.defaults.yml` |
| `planning-modes` | changed: a dashed line no longer crosses a text | `docs/planning-modes.md` |
| `release-driver` | changed: the release's retro passes the critic and the owner's word; the owner's own remarks skip the critic | `references/topics/retro-route.md`, `references/retro-critic.md` |
| `surface-server` | changed: the board's Griller, a logged-in client's command, the server's own read of a batch's PRs, the watcher's and forge hub's exceptions | `AGENTS.md`, `docs/hosts.md` |

What was on the base commit:

| Recent change | Read from | On the base |
| --- | --- | --- |
| The retro critic drops by default and only kept points are offered | `references/retro-critic.md`, `references/topics/retro-route.md` | on the base |
| The Foreman's model is configured | `config/chantier.defaults.yml` (a `foreman` role entry) | on the base |
| An ordered list of models per role | `config/chantier.defaults.yml` (one model per role) | not on the base |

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

- Ordered lists of models per role are not drawn: they do not exist on the base, where each role has one model.
- In `cr-lifecycle-simple`, the only label by the retro line into the intake speaks of the GitHub issue, so the line can read as that route alone.
- In `how-chantier-works`, the retro critic's "started by" arrow begins at the edge of the steering band, not at a mode's box.

<details>
<summary>Details</summary>

## Changes

- Thirteen `docs/*.svg` files and ten text versions (`docs/*-texts.md`).
- Each changed drawing's long description says what it draws, except `planning-modes`, whose content is the same.

## Human decisions

- Every diagram is audited, not only those about the retro loop.
- Nothing is drawn that does not exist on the base of this change; what is left out is listed in Known gaps.

## Impacts

Readers of the documentation see the retro critic, the missing roles and T3 Code. The renders of the thirteen changed drawings show it.

## Test plan

- [x] New or changed tests: No behaviour change
- [x] Local gates at `a00ef33`: `just check` passed (3850 passed, 39 skipped, Windows)
- [ ] Evidence: renders of the thirteen changed drawings
- [x] Review: approved at `a00ef33` (carried from `46c745e`)
- [ ] Verified at `a00ef33`
- [ ] CI green at `a00ef33`

## Internal references

CR-583 diagrams. The lists of models per role are the change `model-lists-per-role`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

</details>
