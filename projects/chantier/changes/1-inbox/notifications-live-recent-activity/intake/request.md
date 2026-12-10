# Notifications: a live Recent activity card, like the TUI's Flow

A live Recent activity card on the Notifications page, for the project and for all projects.

Owner request, 2026-12-10, with a screenshot of the Home's "Recent activity" card. Verbatim (French): "Dans la page notifications, je vois ce qui me concerne en haut (c'est bien). Mais ne dessous je veux une carte sur les recents activity plus complete que celle du home page. Je veux qu'elle soit live et donc elle se mette a jour automatiquement, mais filtree sur le projet en cours. sur la page notifications principale, il y a pareil, mais sur tous les projets. inspire toi de ce que vois la tui dans sa vue centrale".

Wanted:
- Notifications keeps what needs the owner at the top.
- Below it, a Recent activity card, richer than the Home's, updated by itself.
- On a project: that project's events only. On the all-projects page: every project's.
- Model: the central Flow panel of `chantier live` (`clients/tui/`): newest first; time, project (when several), who, and the event with its detail (result, round, order kind, reason or the note's text); record events and journal lines; a text filter; the window holds while the reader scrolls and counts the new lines.

Seen in the code (chantier 0.17.0): the web Home's feed (`clients/web/js/views/home-feed.js`, `js/model/events.js`) shows a note as "note" only, with no author and no text.
