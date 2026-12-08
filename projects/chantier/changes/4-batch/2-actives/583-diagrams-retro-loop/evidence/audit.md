# CR-583: audit of the docs diagrams

## Base

Base commit: `4d16ebe1b6f46be5bd08b18b9dfc9b801286bdf7` (head of
`chantier/batch-34/cr-582-retro-a-very-critical-review-keeps-only-`).

| batch-34 change | Read from | Result |
|---|---|---|
| CR-582, the critic's very critical review (PR 583) | `skills/chantier/references/retro-critic.md` (drop by default), `skills/chantier/references/topics/retro-route.md` (no recommendation of the steering session's own) | on the base |
| CR-581, the Foreman's model (PR 584) | `config/chantier.defaults.yml` has a `foreman` role entry | on the base |
| `model-lists-per-role` | `config/chantier.defaults.yml`: "One model per plugin role on each host", one `model:` per role, no list | not on the base |

CR-580 is a study and adds nothing to draw.

## One line per diagram

| Diagram | Result |
|---|---|
| `batch-flow` | changed: (B) retro critic above the Foreman with its legend entry, Debugger among the workers, `<desc>`; `skills/chantier/roles.yaml`, `references/topics/retro.md` |
| `batch-flow-server` | changed: (B) same as `batch-flow`; (F) header, `<desc>` and the Drivers' arrow: only the Chief of Staff and the Foreman have watchers, the server sends Drivers nothing (the arrow is now one way); `AGENTS.md` |
| `batch-lifecycle` | changed: (A) retro at the pause: draft points, retro critic, kept points offered with the Completion report before any close; (F) "every CR merged, cancelled or abandoned"; `references/topics/retro*.md`, `references/concepts.md`; drawing, `<desc>`, texts |
| `batch-modes` | no change: no role, retro, model or host statement missing or contradicted |
| `batch-pace` | no change: an example of three batches; no role, retro or model it should name |
| `cr-folder-lifecycle` | changed: (A) QA findings and kept retro points apart, the latter filed on the user's word; (F) two texts that overflowed their boxes shortened or moved; drawing, `<desc>`, texts |
| `cr-lifecycle` | changed: (A) the full retro loop from the pause's retro and the release's retro, through the critic and the user's word, to the intake, and the GitHub issue for a chantier point; `references/topics/retro*.md`, `references/retro-critic.md`; drawing, legend, `<desc>`, texts |
| `cr-lifecycle-line` | no change: one CR's steps, the retro is not one; see "Reported, not done" |
| `cr-lifecycle-simple` | changed: (A) the retro arrow passes the retro critic then the user's word; drawing, legend, `<desc>`, texts |
| `how-chantier-works` | changed: (B) retro critic, demo explorer, conflict resolver; (C) T3 Code in Foreman and direct modes (`docs/hosts.md`); (E) the Foreman's configured model, Sonnet 5.5 by default, effort medium, none on Copilot (`config/chantier.defaults.yml`); (F) the header's invocation words (`foreman` or `direct`, the Chief of Staff skill and `README.md`); drawing, `<desc>`, texts |
| `how-chantier-works-simple-direct` | changed: (B) retro critic, started by the Chief of Staff; drawing, `<desc>`, texts |
| `how-chantier-works-simple-foreman` | changed: (B) retro critic, started by the Foreman; (E) the Foreman's configured model; drawing, `<desc>`, texts |
| `planning-modes` | no change: content agrees with `docs/planning-modes.md`; see "Reported, not done" |
| `release-driver` | changed: (A) the release retro's loop passes the retro critic and the user's word, the owner's own remarks do not; the example's times and figures unchanged and the example not said to have had a critic; drawing, legend, `<desc>`, texts |
| `surface-server` | changed: (D) the board's Griller and a logged-in client's command, the two absolute statements made true; (F) the Chief of Staff's watcher also reads the open batch's record, the hub reads without a client under `--forge-always`; `AGENTS.md`, `docs/hosts.md`; drawing, `<desc>`, texts |

## Gaps A to E

| Gap | Done in |
|---|---|
| A, retro loop and critic | `cr-lifecycle`, `cr-lifecycle-simple`, `release-driver`, `batch-lifecycle`, `cr-folder-lifecycle` |
| B, roles the overviews miss | `how-chantier-works`, both `how-chantier-works-simple-*`, `batch-flow`, `batch-flow-server`; mark of the retro critic: 🔬 (spec critic: 🧐) |
| C, T3 Code | `how-chantier-works` |
| D, surface server | `surface-server` |
| E, the Foreman's model (CR-581) | `how-chantier-works`, `how-chantier-works-simple-foreman` |
| E, the model lists (`model-lists-per-role`) | not drawn: not on the base |

QA findings and bugs found outside a CR's scope keep their own paths. No drawing holds a table of
models or a `fallback` list.

## README alt texts

Read for every image `README.md` shows: none is made false, `README.md` unchanged.

## Checked and left as is

- `cr-lifecycle`, "/loop · chantier status --refresh": agrees with `references/topics/host-heartbeat.md`.
- `batch-lifecycle`, "order qa refused" in a running direct batch: agrees with
  `references/topics/direct-mode-accept.md` and the CLI.
- `batch-flow` and `batch-flow-server`, the QA note on what e2e tests do not cover: `README.md`
  states it (the QA loop).
- `batch-flow` and `batch-flow-server` draw no spec critic and no demo explorer: section B names the
  roles these two overviews miss; the demo explorer likewise stays off the two simple diagrams.

## Reported, not done

- `cr-lifecycle` draws no Debugger and no Conflict resolver (`roles.yaml`): its implementation panel
  has no free place for them without being redrawn.
- `cr-lifecycle-line` puts "Verifier" before "PR in draft", while the driver opens the PR before
  the Verifier runs (`references/topics/cr-ship.md`): changing it means reordering the line's steps.
- `planning-modes`: a dashed "starts" line crosses the text "Write the planning folder directly"
  (there before this CR; a layout defect, not a content gap).
- `surface-server` draws the forge hub's reads only, not the server's own read of a batch's PRs for
  a client that asks (`AGENTS.md`).

## Known gaps for the PR

- `model-lists-per-role` is not on the base: no model list, no "first choice" wording and no note on
  the lists in any drawing.

## Renders

`evidence/renders/<name>.png`, one per changed SVG, made with headless Chrome from the worktree;
each SVG parsed as XML first. Looked at: no clipped or overlapping text from this change, no
username or home folder.
