# CR-708 before and after (Verifier)

Before: base origin/main f4767f4. After: head 13d32ca. Each image was opened once; none shows a
login name or a home folder.

| Pair | Before (f4767f4) | After (13d32ca) | What it shows |
|---|---|---|---|
| Multi-project diagram | none (new file) | multi-project-after-13d32ca.png | Chief of Staff, "All projects" page, two Site Managers, the line between them |
| Direct mode session | direct-mode-session-before-f4767f4.png | direct-mode-session-after-13d32ca.png | session title: "Chief of Staff" then "Site Manager" (old capture, role name repainted) |
| Status report, batch done | status-report-done-before-f4767f4.png | status-report-done-after-13d32ca.png | role name in the header and cost tables: "Chief of Staff" then "Site Manager" (repainted) |

Reproduce (`<WT>` the CR's worktree, `<V>` this verifier folder):

- diagram: `git -C <WT> show 13d32ca:docs/multi-project.svg > <scratch>/diagram.svg`, then
  `uv run --script <V>/render_svg.py <scratch>/diagram.svg <V>/evidence/multi-project-after-13d32ca.png`
  (Chromium, the diagram alone, 2x).
- PNGs: `git -C <WT> show <f4767f4|13d32ca>:docs/<name>.png > <V>/evidence/<name>-<before-f4767f4|after-13d32ca>.png`
