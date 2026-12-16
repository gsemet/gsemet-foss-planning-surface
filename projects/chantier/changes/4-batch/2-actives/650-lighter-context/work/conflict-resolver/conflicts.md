# CR-650 restack onto CR-646 (new head 7075212e): conflicts

Rebase of 34262f1b (one commit) on 7075212e; result 03629264, no merge commit.

## skills/chantier/scripts/cli/src/chantier/board/griller.py (docstring)
Main renamed "surface server" to "Chantier Board"; the CR changed AGENTS.md to CONSTITUTION.md.
Both kept: "(`CONSTITUTION.md`, the fourth exception of the Chantier Board)".

## skills/chantier/scripts/cli/tests/test_card_homes.py (OTHER_PAGES)
Main renamed docs/web-board.md to docs/chantier-web.md; the CR added "CONSTITUTION.md".
Both kept: README.md, CONSTITUTION.md, docs/hosts.md, docs/chantier-web.md, docs/use-cases.md.

## AGENTS.md (three hunks) and CONSTITUTION.md (no git conflict, text moved)
Main's change since the old base (renames surface server/hub/writer/serve/webui to Chantier Board/forge reader/planning
sync/board/web, plus the surface-slots text: root chantier.yaml `surface` key, `surface-slot@1`, surface-slots.json and
its lock, the settings.json replacement rule, the forge reader's "no duty" clause) was ported by tokens:
- AGENTS.md: the CR's short version (stage 3) with main's edits applied to the bullets it keeps (no-setup bullet,
  scope bullet's "Chantier Board knows the board's Griller", the dev-mode paragraph); the "(see `CONSTITUTION.md`)"
  pointers kept; "surface server" in the scope bullet became "Chantier Board".
- CONSTITUTION.md: main's edits applied to the moved paragraphs (Board, forge reader, watchers, commands, forge calls,
  git exceptions); changed paragraphs rewrapped at 100; intro, index, headings, the `web` heading and the planning
  sync paragraph renamed by hand. Check: every word of main's AGENTS.md is in AGENTS.md or CONSTITUTION.md but the
  CR's own rewrites ("below" to "see ...").
Line endings: working copy CRLF (autocrlf), index LF.

## Fast gate
`just check-changed chantier/batch-36/cr-646-batch-kanban-a-soft-shadow-where-a-colum`: lint passed after a
line-ending fix; tests: 624 passed, 1 failed:
tests/test_web_pan_drag.py::test_gantt_mouse_drag_pans_sideways (`ReferenceError: Element is not defined`,
web/js/ui/pan-drag.js:17 from tests/web_pan_drag.mjs, both from CR-646's base, untouched by this CR, Node v24.22.2).
