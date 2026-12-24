before: b0979ffb (CR-676, the PR below). after: 5e3d40b67778c52b212164edfdbd08469ef1905c. Demo project shop-api, PC 1400 and phone 375, English.

## Pairs to attach to the PR

| Before | After | What the pair shows |
| --- | --- | --- |
| `before/config-pc.png` | `after/config-pc.png` | The Models tab (one table per host) becomes one page: host selector, jump links, "Everywhere, replace", the flows, the Coder's editor |
| `before/config-phone.png` | `after/config-phone.png` | The same at 375 px: cards two by two, no sideways overflow |
| `before/config-limits-pc.png` | `after/config-settings-pc.png` | The Limits tab becomes "Settings": units, "All projects", one files line |
| `before/config-limits-phone.png` | `after/config-settings-phone.png` | The same at 375 px |
| `before/config-timing-pc.png`, `before/config-timing-phone.png` | `after/config-settings-pc.png`, `after/config-settings-phone.png` | The Timing tab (one card per host) becomes "Waiting, on <host>" for the chosen host |

After only (new controls, no before): `after/menu-pc.png`, `after/menu-phone.png` (the open model menu, compared with `prototypes/02-one-page/picker.png`), `after/savebar-pc.png`, `after/savebar-phone.png` (the Save bar with one pending change). Their sidebar says "Planning sync blocked": the scratch copy has no git identity, not the change.

## Reproduce

From the CR's worktree at 5e3d40b6, `<base>` a detached worktree of b0979ffb, `<V>` this folder:

- after: `just docs-screenshots-pr "<V>/after" "<worktree>" config,config-settings`
- before: `just docs-screenshots-pr "<V>/before" "<base>" config,config-limits,config-timing`, with the base's own `scripts/docs_screenshots.py` (the head's script no longer has the two tab views)
- menu and Save bar: `work/verifier/scratch.py make`, `scratch.py board`, then `uv run --with playwright python c13_menu.py "<board url>&transport=http"`; nothing is saved.

## The look

Each image above was opened once at its capture: no username and no home folder. The only path shown is `projects/shop-api/chantier.yaml`.

## Against `prototypes/02-one-page`

Same flows, arrows, cards, dashed cards, editor under its flow, model menu by provider with "now", Settings rows and Save bar. Differences the specification lists: no Environments; "Details" and the banner added; exact models show their version; real versions, families and lists; the Study flow is Researcher and Study Reviewer. Not listed, small: the Waiting rows carry today's Timing words and help lines (the mock's README calls its words drafts); the wake warning is red text, the mock shows an amber badge; "Default here: <effort>" under the effort (section 3 asks the control to say what applies).
