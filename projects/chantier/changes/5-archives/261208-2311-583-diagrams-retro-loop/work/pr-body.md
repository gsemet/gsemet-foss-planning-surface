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
| `cr-folder-lifecycle` | changed: QA findings apart from kept retro points; one overflowing text fixed | `references/topics/retro-route.md` |
| `cr-lifecycle` | changed: the whole retro loop; the Debugger and the Conflict resolver; overlapping texts moved apart | `references/topics/retro*.md`, `references/retro-critic.md`, `references/debugger.md`, `references/conflict-resolver.md` |
| `cr-lifecycle-line` | changed: draft PR, then CI, then the Verifier | `references/topics/cr-ship.md` |
| `cr-lifecycle-simple` | changed: the retro arrow passes the critic and the user's word | `references/topics/retro-route.md`, `references/retro-critic.md` |
| `how-chantier-works` | changed: retro critic, demo explorer, conflict resolver, T3 Code, the Foreman's model, the words that invoke each mode | `skills/chantier/roles.yaml`, `references/topics/demo.md`, `docs/hosts.md`, `config/chantier.defaults.yml`, `README.md` |
| `how-chantier-works-simple-direct` | changed: the retro critic | `references/topics/retro-critic.md` |
| `how-chantier-works-simple-foreman` | changed: the retro critic and the Foreman's model | `references/topics/retro-critic.md`, `config/chantier.defaults.yml` |
| `planning-modes` | changed: a dashed line no longer crosses a text | `docs/planning-modes.md` |
| `release-driver` | changed: the release's retro passes the critic and the owner's word; the owner's own remarks skip the critic; time gridlines no longer cross labels | `references/topics/retro-route.md`, `references/retro-critic.md` |
| `surface-server` | changed: the board's Griller, a logged-in client's command, the server's own read of a batch's PRs, the watcher's and forge hub's exceptions; overlapping texts moved apart | `AGENTS.md`, `docs/hosts.md` |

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

The thirteen changed drawings, rendered at `bdb88ec`:

`batch-flow`: retro critic and Debugger

![batch-flow](https://github.com/user-attachments/assets/e5f37457-8edc-4ba3-9536-543583a910ab)

`batch-flow-server`: retro critic, Debugger, the server's events

![batch-flow-server](https://github.com/user-attachments/assets/5e9ed908-3f57-424a-b007-31d72cb92801)

`batch-lifecycle`: retro critic at the pause

![batch-lifecycle](https://github.com/user-attachments/assets/fe249fe8-af46-4a39-865a-6b34308e274a)

`cr-folder-lifecycle`: kept retro points in the intake

![cr-folder-lifecycle](https://github.com/user-attachments/assets/5e419c14-9725-4cb4-aa7e-71ac1b3e2deb)

`cr-lifecycle`: the whole retro loop

![cr-lifecycle](https://github.com/user-attachments/assets/3f04e42c-e3a1-4650-90a0-8c1c77448043)

`cr-lifecycle-line`: draft PR, CI, then Verifier

![cr-lifecycle-line](https://github.com/user-attachments/assets/9e7b80f5-4c61-4c1e-8aa0-bcee6b16744e)

`cr-lifecycle-simple`: retro points pass the critic and your word

![cr-lifecycle-simple](https://github.com/user-attachments/assets/882dec19-ae27-42dc-a8b0-2887409193cd)

`how-chantier-works`: added roles, T3 Code, the Foreman's model

![how-chantier-works](https://github.com/user-attachments/assets/d2de8c88-faee-4e83-86a7-c1dce2708fad)

`how-chantier-works-simple-direct`: retro critic, direct mode

![how-chantier-works-simple-direct](https://github.com/user-attachments/assets/3d7f374c-4738-42f6-9e9d-5788cbe1d0c9)

`how-chantier-works-simple-foreman`: retro critic, the Foreman's model

![how-chantier-works-simple-foreman](https://github.com/user-attachments/assets/f3658f16-7291-4ff3-9b4c-648e8d42fdef)

`planning-modes`: dashed line clear of the text

![planning-modes](https://github.com/user-attachments/assets/42b4307d-6d59-4cdb-9c7d-e6a8df148a3a)

`release-driver`: release retro through the critic

![release-driver](https://github.com/user-attachments/assets/a1930beb-f62e-4e0d-ba50-14b8d26bb231)

`surface-server`: board's Griller, logged-in client's command

![surface-server](https://github.com/user-attachments/assets/5e80a4b5-66fd-4cef-8a00-919df1f99261)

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
- [x] Local gates at `bdb88ec`: `just check` passed (3850 passed, 39 skipped, Windows)
- [x] Evidence: renders of the thirteen changed drawings at `bdb88ec`
- [x] Review: approved at `bdb88ec`
- [x] Verified at `bdb88ec`
- [x] CI green at `bdb88ec`: `just check` (Linux, macOS, Windows), `just scenario` and `just eval-dry-run` (Linux)

## Internal references

CR-583 diagrams. The lists of models per role are the change `model-lists-per-role`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

</details>

