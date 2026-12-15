Short name: web-sidebar

1. web-sidebar-Q1: **What stays when the sidebar is collapsed?** A, a thin strip of icons: the views stay one click away, with the name as a tooltip; the project switcher and the sync state become small icons (user, 2026-12-15).
2. web-sidebar-Q2: **Is the choice remembered?** A, yes, in the browser, the same for every project (user, 2026-12-15).
3. web-sidebar-Q3: **On a narrow screen?** No automatic collapse. Keep it simple: the menu moves to the bottom of the screen (the existing narrow layout, `max-width: 760px` in `css/shell.css` and `css/sidebar.css`) at a wider threshold, so it triggers earlier; the collapse control is for wide screens (user, 2026-12-15). The exact threshold comes from the narrow-screen audit CR.
4. web-sidebar-Q4: **Grilled enough?** Yes, after the restatement (strip of icons, choice remembered in the browser for every project, menu to the bottom earlier on a narrow screen) (user, 2026-12-15).
Destination: running batch (factory mode: a new empty, paused batch is opened first, user, 2026-12-15).
