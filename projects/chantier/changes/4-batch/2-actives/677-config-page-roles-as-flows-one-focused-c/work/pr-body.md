## Summary

Changing a model is what Chantier Web's Configuration page is used for most, and it meant finding a row in one of three long tables and reading identifiers. The whole configuration is now one page: the roles are flows of small cards, a click on a card opens its choices under the flow, and the limits and timing sit below as settings. A model can also be chosen as "Newest Opus" (`newest-opus` in `chantier.yaml`), which follows the newer versions chantier knows.

## Deliverables

- One page per host (T3 Code, Claude Code, Copilot) with "Team" and "Settings" jump links, "Everywhere, replace", five role flows, an editor under the focused card (model rows, effort, a closed "Details") and one Save bar. The tabs are gone.
- `newest-<family>` as a model name in every list, resolved from the catalogue shipped with chantier, never from the network. `chantier models`, `playbook` and a start show the exact model it stands for, and every write keeps the alias as written.
- A `newest@1` line in the project's journal at the first start that uses a newer model, a line printed by `brief`, the same notice to the sessions watching the project, and a banner on the page.
- The effort of a role can be changed from the page (not on Copilot, which refuses the key).

| Before `938b345` | After `c875867` (the page is unchanged at `268ed75`) |
| --- | --- |
| <img src="https://github.com/user-attachments/assets/0f6fc77f-35c4-4153-8ed1-250e77f89f1f" alt="before-pc" width="420"> | <img src="https://github.com/user-attachments/assets/9a2a0965-011e-4d81-9aac-849797606a0b" alt="after-pc" width="420"> |
| <img src="https://github.com/user-attachments/assets/2210f2f0-9567-465c-bd2c-c2d3cd2b52c7" alt="before-phone" width="220"> | <img src="https://github.com/user-attachments/assets/3e111f4d-ffbe-405e-8cbf-ed863051d2da" alt="after-phone" width="220"> |
| <img src="https://github.com/user-attachments/assets/8c8f8699-bc75-447f-ba58-3d4f30d4a51d" alt="before-limits" width="420"> | <img src="https://github.com/user-attachments/assets/b270be56-0a54-4473-aef4-a5fdfa6ad235" alt="after-settings" width="420"> |

New controls, at `c875867`: the model menu and the Save bar.

<img src="https://github.com/user-attachments/assets/1a9bd378-4037-4c8d-b523-f551dcdea347" alt="after-menu" width="600">

<img src="https://github.com/user-attachments/assets/76d42fc0-0200-4479-aac3-983084ed613a" alt="after-savebar" width="600">

## Blast radius

Model names are resolved at every agent start, the board's configuration API and the journal gain fields, and the whole Configuration page is rewritten. A revert restores the previous behaviour, except that a `chantier.yaml` already holding `newest-<family>` must be edited back; the `newest@1` lines left in a journal are then of an unknown type and wake no one.

Grade: 3

## Autonomous decisions

- The host shown is kept in the browser; T3 Code the first time.
- "Newest" follows chantier's own catalogue, not what T3 Code offers at a start.
- The notification goes through the journal and the Configuration page, not the Inbox, which holds only what needs an action.
- The "Default" effort means the inherited value; the page cannot remove a shipped effort.
- The shipped lists keep exact models.
- On Claude Code the page offers families only, with no exact version to pin, since Claude Code picks the version of a family.

## Known gaps

- **Not working yet:** if someone else changes both files while you have changes pending for both, one more change to a project setting before Save drops the pending change for the surface root's file with no message; nothing is overwritten.
- **UNVERIFIED:** no run of the new or changed tests on the previous code is recorded.
- The "Waiting" rows keep today's words, the long-wake warning is red text where the mock has an amber badge, and the effort control adds "Default here: `<effort>`".
- "Everywhere, replace" preselects the first other model family, and the inherit entry of a pinned model's menu reads "Parent's model".
- Update every machine that reads a shared `chantier.yaml` before writing `newest-` in it: an older chantier refuses it on Claude Code and takes it for a model's name on T3 Code and Copilot.
- `docs/agents-and-models.md` wrongly says that an older chantier refuses `newest-` on Copilot: it accepts it as a model's name. The sentence still needs correcting.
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
- A "Newest `<family>`" choice is used at once when chantier knows a newer model, with a notification and no question first; that is the yes, by family, to the rule that no model outside a role's list is used. An exact version can be pinned.
- "Newest" on T3 Code for GPT and Gemini is the highest version chantier's catalogue knows; if T3 Code does not offer it, the next entry is taken.
- "Newest" is offered on Copilot with a warning when the role becomes a generic agent.
- One closed "Details" per role; "Other settings" and "Files read" leave the page.
- A model is replaced everywhere on one host at a time; the effort is set per role.

## Impacts

- Users of the page find the settings below the flows instead of in tabs.
- A start on a `newest-` entry can use a newer model after a chantier update, with a notice.

## Test plan

- [ ] New or changed tests (**UNVERIFIED:** that they fail on the previous code)
- [x] Local gates at `268ed75`: `just scenario` on Windows: pass; the fast checks are the PR's CI
- [x] Evidence: before at `938b345`, after at `268ed75` (carried from `c875867`: the page is unchanged)
- [x] Review: approved at `268ed75` (carried from `e00cc97`: the same patches restacked onto main)
- [x] Verified at `268ed75`
- [x] CI green at `268ed75`

</details>

## Internal references

CR-677, batch-37, after CR-675, CR-676 and CR-680, all on main.
