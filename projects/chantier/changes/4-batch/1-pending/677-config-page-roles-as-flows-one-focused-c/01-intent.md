# Config page: roles as flows, one focused card edited below

The owner wants Chantier Web's Configuration page (Models tab) reworked after a settings page of another tool they like (names and look not copied; chantier's own tokens and words stay).

What they like, to carry over:

1. The work is shown as flows, each a row of small role cards joined by arrows; a card shows the role, the model with its icon and its effort.
2. The card in focus is edited below the flow, one row per choice: "First choice", "If not available", "Add a choice" (provider, model, effort, speed, context, remove).
3. A one-line note says a role is shared across flows and that a change applies everywhere.
4. A dashed card is a step done by the lead thread, with no model.
5. A section "Outside the flows" holds the roles asked when needed.

Grounding: each role's `model` and `escalation` are ordered lists in `chantier.yaml` (`hosts.<host>.roles.<role>.model`, `.escalation`, `.effort`); the roles are in `skills/chantier/roles.yaml`; the page is under `skills/chantier/scripts/cli/src/chantier/clients/web/` (`DESIGN.md` first; its tokens and look stay). The page writes the file only after the dry run and the owner's Save. A model outside a role's list needs the owner's yes.
