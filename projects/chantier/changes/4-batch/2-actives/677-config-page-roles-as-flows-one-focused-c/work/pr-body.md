## Summary

Changing a model is what Chantier Web's Configuration page is used for most, and it meant finding a row in one of three long tables and reading identifiers. The whole configuration is now one page: the roles are flows of small cards, a click on a card opens its choices under the flow, and the limits and timing sit below as settings. A model can also be chosen as "Newest Opus" (`newest-opus` in `chantier.yaml`), which follows the newer versions chantier knows.

## Deliverables

- One page per host (T3 Code, Claude Code, Copilot) with "Team" and "Settings" jump links, "Everywhere, replace", five role flows, an editor under the focused card (model rows, effort, a closed "Details") and one Save bar. The tabs are gone.
- `newest-<family>` as a model name in every list, resolved from the catalogue shipped with chantier, never from the network. `chantier models`, `playbook` and a start show the exact model it stands for, and every write keeps the alias as written.
- A `newest@1` line in the project's journal at the first start that uses a newer model, a line printed by `brief`, and a banner on the page.
- The effort of a role can be changed from the page (not on Copilot, which refuses the key).

## Blast radius

Model names are resolved at every agent start, the board's configuration API and the journal gain fields, and the whole Configuration page is rewritten. A revert restores the previous behaviour, except that a `chantier.yaml` already holding `newest-<family>` must be edited back.

Grade: 3

## Autonomous decisions

- The host shown is kept in the browser; T3 Code the first time.
- "Newest" follows chantier's own catalogue, not what T3 Code offers at a start.
- The notification goes through the journal and the Configuration page, not the Inbox, which holds only what needs an action.
- The "Default" effort means the inherited value; the page cannot remove a shipped effort.
- The shipped lists keep exact models.

## Known gaps

- **Not working yet:** an address ending in `#limits` or `#timing` opens the page at its top, not at its section.
- **Not working yet:** with changes pending for both the project's file and the surface root's file, and the root file changed meanwhile, Save drops the surface change with no message.
- **Not working yet:** the first record of a family's model, meant to be told to no one, is shown by the watcher as a newer model in use, from "None".
- Update every machine that reads a shared `chantier.yaml` before writing `newest-` in it: an older chantier refuses it on Claude Code and Copilot and takes it for a model's name on T3 Code.
- On Claude Code nothing is told about a newer model: Claude Code picks the version of a family.
- The page does not edit the model lists at the planning surface's root; they stay read-only.

<details>
<summary>Details</summary>

## Changes

- `playbook/models.py`: the alias, the families per host and the refusals; `playbook/newest.py` and `forge/schemas_newest.py`: the notification.
- `playbook/edit*.py` and `board/config_api.py`: `effort` as an editable key and the new fields of `config.get`.
- Web client: `js/views/config*.js`, `js/model/choices.js`, a card variant in `ui/card.js`, new style sheets; the tab views and their sheets are removed. `DESIGN.md` is rewritten for the page.
- `config.get` gives each host `words`, so the page compares a written name such as a bare `sonnet` by what it means.
- Tests: the alias per host, the notification, and the page's logic with a node probe (`tests/web_config.mjs`).
- Docs, rules text (`AGENTS.md`, `CONSTITUTION.md`) and the Configuration screenshots.

## Human decisions

- One single page, no tabs; a role card also shows the first fallback.
- A "Newest <family>" choice is used at once when chantier knows a newer model, with a notification and no question first; that is the yes, by family, to the rule that no model outside a role's list is used.
- "Newest" on T3 Code for GPT and Gemini is the highest version chantier's catalogue knows; if T3 Code does not offer it, the next entry is taken.
- "Newest" is offered on Copilot with a warning when the role becomes a generic agent.
- One closed "Details" per role; "Other settings" and "Files read" leave the page.
- A model is replaced everywhere on one host at a time; the effort is set per role.

## Impacts

- Users of the page find the settings below the flows instead of in tabs.
- A start on a `newest-` entry can use a newer model after a chantier update, with a notice.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `5e3d40b`: `just scenario` on Windows: pass; the fast checks are the PR's CI
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [x] Review: approved at `5e3d40b`
- [ ] Verified at `5e3d40b`: not verified, see Known gaps
- [x] CI green at `5e3d40b`

</details>

## Internal references

CR-677, batch-37, stacked above CR-675 and CR-676.
