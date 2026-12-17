Short name: web-sidebar

1. web-sidebar-Q1: **What stays when the sidebar is collapsed?** A, a thin strip of icons: the views stay one click away, with the name as a tooltip; the project switcher and the sync state become small icons (user, 2026-12-15).
2. web-sidebar-Q2: **Is the choice remembered?** A, yes, in the browser, the same for every project (user, 2026-12-15).
3. web-sidebar-Q3: **On a narrow screen?** No automatic collapse. Keep it simple: the menu moves to the bottom of the screen (the existing narrow layout, `max-width: 760px` in `css/shell.css` and `css/sidebar.css`) at a wider threshold, so it triggers earlier; the collapse control is for wide screens (user, 2026-12-15). The exact threshold comes from the narrow-screen audit CR.
4. web-sidebar-Q4: **Grilled enough?** Yes, after the restatement (strip of icons, choice remembered in the browser for every project, menu to the bottom earlier on a narrow screen) (user, 2026-12-15).
Destination: running batch (factory mode: a new empty, paused batch is opened first, user, 2026-12-15).
5. web-sidebar-Q5: **The threshold and the audit.** B, wait for the audit: this CR joins the batch after the narrow-screen audit CR has given the threshold; section 4 is not split off (user, 2026-12-15).
6. web-sidebar-Q6: **What moves at the new threshold.** A, the menu only; the pages keep their wide layout, their case is the audit's subject (user, 2026-12-15).
7. web-sidebar-Q7: **Screenshots.** A, light only: the board has no dark theme (user, 2026-12-15).
8. web-sidebar-Q8: **Details of the strip.** A, all the spec-writer's proposals: the counts in the tooltip plus a small mark on Notifications when its count is not zero; the data-age line hidden, with "unreachable" kept as an icon whose tooltip is the line; the language button kept as an icon; the control at the top of the sidebar by the project switcher; no keyboard shortcut, a button usable with the keyboard (user, 2026-12-15).
9. web-sidebar-Q9: **File panel and title row's mode switch at 1000px.** They stay at 760px; `DESIGN.md`'s list is corrected (user, 2026-12-16, recommended taken).
10. web-sidebar-Q10: **"Chantier Board upgraded: reload the page" when collapsed.** Kept as an icon, like "unreachable", the text as its tooltip; "No data yet" stays hidden. Add it to section 1 of the spec (user, 2026-12-16, recommended taken).
