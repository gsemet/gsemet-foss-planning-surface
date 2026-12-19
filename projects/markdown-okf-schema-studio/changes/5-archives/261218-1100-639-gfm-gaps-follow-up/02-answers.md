# Answers

Short name: `gfm-gaps-follow-up`

## From CR-635's grill (2026-12-17, the owner)

1. Answer 7 of CR-635, "Plus prudent": stricter than GitHub. No e-mail link when the address does not end in a letter, and never when a version number follows the `@`: `lodash@4.17.21`, `react@19.0.0-rc` and `pkg@1.x` all stay text. A declared deviation from GitHub on the CFM page.
2. Answer 8 of CR-635, "Non, garder ces plages": a tilde glued between two characters does not strike, so "5~10 and 20~30" stays as written, while `~x~` is struck. A declared deviation from GFM on the CFM page.

## Order (2026-12-17 23:30, the owner)

3. "tu spécifies pour le batch en cours": specified for the running batch-15, below the 1.18.0 release CR. CFM stays 0.1: the version was never announced in a release, so the page may change under its number (CR-634's rule: a version never published may change).

## Settled by the Griller (recommendations of CR-635's specification and critic)

4. One of the nine disallowed tags inside a removed container goes with its container.
5. One of the nine directly in a raw `<table>`, outside any cell, shows its text above the table.
6. The inline code shortcut (Ctrl+E, Cmd+E) also works in a table cell.
7. Each critic finding is first checked against main; one main already meets is recorded as met, with its proof, and changes nothing.
8. What "a version number follows the `@`" means: the part after the `@` starts with a digit. The writer checks it against GitHub's own refusals and states the rule with examples.

Destination: running batch-15, below the release. Spec critic: yes (link rules touch what becomes clickable).
