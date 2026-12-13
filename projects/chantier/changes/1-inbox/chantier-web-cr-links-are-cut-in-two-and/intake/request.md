# Chantier Web: CR links are cut in two and ignore the theme

Chantier Web, Dashboard, Spending tab, "Most expensive CRs": the CR number links are cut in two lines ("CR-" / "507") and do not follow the theme (browser default blue).

User's words (2026-12-13, with a screenshot): "les liens sont coupés et respectent pas le theme".

Seen in the code, not reproduced in a browser:
- `css/base.css`: the `a` rule sets only `text-underline-offset`, no color.
- `js/views/dashboard-spend.js` (`row`): the CR cell has nothing that keeps the number on one line.

Expected: the CR number stays on one line and the link uses a theme color, in light and dark. Other tables and views with bare links are worth the same check.
