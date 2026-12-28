# CR-685: before and after

Before: `72474399ac441a3310a5037b345778944fc04070` (detached base worktree, removed afterwards).
After: `6dc4df23e3a73bcf089f91338d3664aed6b424ec` (the PR's head). The files were taken at `26ef49a1bc7cff5cf3630a58a2a2fe1c08930d6a`
and retaken at `6dc4df23`: `config-settings-pc`, `config-settings-phone` and `config-phone` give the same bytes;
`config-pc` differs by 47 pixels, not visible (opened side by side).
Data: the demo project `shop-api` (made-up names only).

## Reproduce the pairs

In the worktree, for each checkout (`<checkout>` is the base or the head, `<out>` is `before` or `after`):

    just docs-screenshots-pr <out> <checkout> config,config-settings

## Pairs

| Pair | What it shows |
|---|---|
| `before/config-settings-pc.png`, `after/config-settings-pc.png` | PC: no Environments section before; after, it sits between "All projects" and "Waiting, on T3 Code", and the footer reads "All projects and Environments: chantier.yaml" |
| `before/config-settings-phone.png`, `after/config-settings-phone.png` | Phone: the same; each field of a machine is stacked |
| `before/config-pc.png`, `after/config-pc.png` | Top of the page on PC: same to the eye |
| `before/config-phone.png`, `after/config-phone.png` | Top of the page on phone: same to the eye |

## After only (scratch surface with made-up machines, `setup.py`, `serve.py`, `s1.py` to `s9.py`)

| Image | What it shows |
|---|---|
| `rename-savebar-pc.png` | Save bar naming "Environments", with the rename line |
| `rename-fr-pc.png` | The same in French |
| `refusal-pc.png` | A refusal on its row |
| `phone-long-name-refusal.png` | A refusal and a very long name at 375 px |
| `empty-pc.png` | The empty-list sentence |
| `stale-merged-pc.png` | The file changed under a Save: merged rows before the second Save |
| `readonly-pc.png` | The read-only key |
| `frozen-pc.png` | The read-only page (newer board): controls disabled |

## Against the mock (`page.png` of `config-page-roles-as-flows-one-focused-c`, `02-one-page`)

`after/config-settings-pc.png` and `after/config-settings-phone.png` against it:

- (a) "Runs the Board" is a checkbox with its label on every row; the mock has static text on the marked row only. Listed in the specification (the mark can be moved).
- (b) The publication line, the rename line and the empty-list sentence are not in the mock. Listed.
- (c) The section keeps the page's 720 px settings column (the mock's rows span about 1110 px), so Note is narrow and the demo note "often closed in the evening" is clipped at 1400 px. Not listed.
- (d) "Remove" is a boxed cross and "+ Add an environment" is dashed (the page's own components). Not listed.
- (e) An empty Note has no placeholder; Tags has the hint "words, with commas", clipped on PC. Not listed.
- (f) On phone every field is stacked; the mock keeps name, slots and the cross on one row. Not listed.

The mock's README says only the section's place is drawn there, and the specification asks for the page's own components: (c) to (f) are reported, not failed.

## Looks

Each image above was opened once: none shows the user name or a home folder (the sidebar shows the demo project `shop-api` only).

## For the PR's Deliverables

Carry these four, each pair captioned `7247439` then `6dc4df2`:

- `before/config-settings-pc.png` and `after/config-settings-pc.png`
- `before/config-settings-phone.png` and `after/config-settings-phone.png`

The `config-pc` and `config-phone` pairs stay here: the top of the page does not change.
The after-only images below were taken at `26ef49a1` and are not for the PR (no view or style changed since).
