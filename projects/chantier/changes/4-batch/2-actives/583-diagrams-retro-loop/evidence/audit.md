# CR-583: audit of the docs diagrams

## Base

Base commit: `origin/main` at `076a3dce82584ff32c58405b0deac0ebbf5fdd13` (CR-582 and CR-581 merged).
The change is committed on it at `a00ef33a1f7cdbad4e1fce751ddfa5f6ded7dbc1`; the round 3 layout
fixes ("(L)" below) were made on top of that commit.

| batch-34 change | Read from | Result |
|---|---|---|
| CR-582, the critic's very critical review (PR 583) | `skills/chantier/references/retro-critic.md` (drop by default, each point checked against the sources), `skills/chantier/references/topics/retro-route.md` (no recommendation of the steering session's own) | on the base |
| CR-581, the Foreman's model (PR 584) | `config/chantier.defaults.yml` has a `foreman` role entry | on the base |
| `model-lists-per-role` | `config/chantier.defaults.yml`: "One model per plugin role on each host", one `model:` per role, no list | not on the base |

CR-580 is a study and adds nothing to draw.

## One line per diagram

`references/` is `skills/chantier/references/`. A changed drawing's `<desc>` and its texts file,
where it has one, say what it draws. (L) marks a layout-only fix of round 3.

| Diagram | Result |
|---|---|
| `batch-flow` | changed: (B) the retro critic above the Foreman with its legend entry, the Debugger among the workers; `skills/chantier/roles.yaml`, `references/topics/retro.md` |
| `batch-flow-server` | changed: (B) as `batch-flow`; (F) only the Chief of Staff and the Foreman watch events, the Drivers' arrow to the server is one way; `skills/chantier/roles.yaml`, `AGENTS.md` |
| `batch-lifecycle` | changed: (A) at the pause: draft points, the retro critic checking each against the sources, the kept ones offered with the Completion report before any close; (F) "every CR merged, cancelled or abandoned"; `references/topics/retro.md`, `retro-critic.md`, `retro-route.md`, `references/retro-critic.md`, `references/concepts.md` |
| `batch-modes` | no change: its three modes name no retro, retro critic, model or host, and no role the gaps ask for; `references/concepts.md`, `skills/chantier/roles.yaml` |
| `batch-pace` | no change: an example of three batches, with no retro, model, host or role it should name; `references/concepts.md`, `skills/chantier/roles.yaml` |
| `cr-folder-lifecycle` | changed: (A) QA findings apart from the kept retro points, filed on your word; the intake box grew from 278 to 316 high for the new entry and its closing line moved down; (F) one text overflowed its box on the base, the `5-archives/` subtitle: it is shortened and its `batches/batch-NN.json, .md` part is a new line of "The archive, in two places", a box that grew from 96 to 114 high; (L) the `6-trash/` box widened from 440 to 460 and its two texts recentred (its second line fitted on the base, 0.7 px from each border); no other box, line or text moved, canvas unchanged (1390x1130); `references/topics/retro-route.md` |
| `cr-lifecycle` | changed: (A) the whole retro loop from the pause's and the release's retro, through the critic (drops by default, checks the sources) and the user's word, to the intake or a GitHub issue; the steering session adds no recommendation or ranking, the dropped list is shown on request; the Debugger and the Conflict resolver, started only when needed; `references/topics/retro.md`, `retro-critic.md`, `retro-critic-write.md`, `retro-route.md`, `retro-route-chantier.md`, `ci.md`, `cr-ship.md`, `references/retro-critic.md`, `debugger.md`, `conflict-resolver.md`, `skills/chantier/roles.yaml`; (L) the `close --yes` note no longer crosses the "your word" box (on the base already; the pause panel 24 taller, the retro loop 24 lower, canvas 1776 high), the release's retro line starts at the edge of `work/retro.md` |
| `cr-lifecycle-line` | changed: (F) the steps reordered: the PR in draft, then CI, then the Verifier at the pushed head; `references/topics/cr-ship.md`; (L) "pushed head" on two lines, off its box's borders |
| `cr-lifecycle-simple` | changed: (A) the retro arrow passes the retro critic, which checks each point against the sources, then the user's word; a `chantier` point is a GitHub issue posted on your yes; `references/topics/retro-route.md`, `retro-route-chantier.md`, `references/retro-critic.md`; (L) a label on the line back to the intake says that a project point goes there, the GitHub issue being the `chantier` point's way instead (`<desc>` and texts too) |
| `how-chantier-works` | changed: (B) retro critic, demo explorer, conflict resolver; (C) T3 Code in Foreman and direct modes; (E) the Foreman's configured model, Sonnet 5.5 by default, effort medium, none on Copilot; (F) the header's invocation words, `foreman` or `direct`; `skills/chantier/roles.yaml`, `references/topics/demo.md`, `docs/hosts.md`, `config/chantier.defaults.yml`, `README.md`; (L) the retro critic's "started by" arrow leaves the direct mode box, labelled "the steering session (either mode)" (`<desc>` and texts too), the demo explorer box widened off its title |
| `how-chantier-works-simple-direct` | changed: (B) the retro critic, started by the Chief of Staff; `skills/chantier/roles.yaml`, `references/topics/retro-critic.md` |
| `how-chantier-works-simple-foreman` | changed: (B) the retro critic, started by the Foreman; (E) the Foreman's configured model; `skills/chantier/roles.yaml`, `references/topics/retro-critic.md`, `config/chantier.defaults.yml` |
| `planning-modes` | changed: (F) the dashed "starts" line moved so that it no longer crosses a text (layout only, same content as `docs/planning-modes.md`, so `<desc>` and texts unchanged) |
| `release-driver` | changed: (A) the release retro passes the retro critic, which checks each point against the sources, then the owner's word; a `chantier` point, linked to that word, is a GitHub issue posted only on the owner's yes; the owner's own remarks skip the critic; the example's times and figures are unchanged and the example is not said to have had a critic; `references/topics/retro-route.md`, `retro-route-chantier.md`, `references/retro-critic.md`; (L) the time gridlines stop around the labels they crossed, on the base already |
| `surface-server` | changed: (D) the board's Griller and a logged-in client's command, the two absolute statements made true; (F) the server's own read of a batch's PRs while a client asks for them; the Chief of Staff's watcher also reads the open batch's record; the hub reads with no client under `--forge-always`; `AGENTS.md`, `docs/hosts.md`; (L) "fetch" and "push" on two lines, a box border ran through "fetch · push" (on the base already), and the "events" label moved off the server box's border |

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
- The two simple diagrams' headers, "desk or foreman" and "remote or direct": they agree with
  `README.md` (the mode follows the surface, or the word forces it).

## Reported, not done

Nothing is open beyond the known gap below.

## Known gaps for the PR

- `model-lists-per-role` is not on the base: no model list, no "first choice" wording and no note on
  the lists in any drawing.

## Renders

`evidence/renders/<name>.png`, one per changed SVG (13), made with headless Chrome from the
worktree; each SVG parsed as XML first (`work/render.py`, `work/check.py`). Looked at: no clipped or
overlapping text, no username or home folder.

Text, box and line crossings of the 13 drawings were also measured in headless Chrome
(`work/crossings.py`, last run `work/scratch/r3-crossings-final.log`). What it still lists was left
as drawn: connectors that cross panels and bands, folder tabs and badges over an edge, the
"your go" box of `cr-lifecycle` straddling a band's edge, a pill on its own line, and curves that
pass close to a text or a band's edge without touching it.
