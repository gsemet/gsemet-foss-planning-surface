# Answer 1 (the owner, 2026-12-01, in chat, with five phone screenshots, not copied: they show the owner's network address)

The owner's words are verbatim in `intake/request.md`; they are the requirement. « Ah rajoute une CR sur la UI car elle est pas trop exploitable en tel ». Destination: running batch batch-33 (the owner has put every new request of the night in it). No further grill: the list is explicit.

# Defaults for the night (2026-12-01, the Chief of Staff, on the owner's word « Stop les questions » for the specification)

Cautious defaults, taken for the owner and noted in the spec: the web client's `DESIGN.md` is read first and kept true; the fix is for a phone width and does not change the desktop layout except where the same rule serves both; the five attention tiles of Home become four (the one dropped is the one the owner named as redundant: « Écrit par le board » is removed; of the remaining five tiles, the Driver drops the least informative and says which in the PR); the viewport jump is fixed at its root (a re-render that resets the scroll), not page by page; sticky column headers and the pinned two-part right column only on Triage; History's state view groups by the merged, to review and closed states the page already knows; i18n in both languages; tests parametrized in existing files. The PR's screenshots hide the user name, the home folder, the network address and any key (floor 8). The batch view's layout and graph are NOT in this CR. It goes after CR-544 (the Home page's project block) and before the presentation CR-541.

# Answers to the writer's three questions (2026-12-01, the Chief of Staff, cautious defaults for the owner)

1. Home's tiles: right as taken. The owner's two sentences name one card ("Écrit par le board" is removed), so the four left (to review, waiting for you, in grill, next batch) go on one row; no second tile goes. The earlier line "the Driver drops the least informative" is void.
2. History's state view: `releases` gets a fourth group, "Releases", after merged, to review and closed.
3. The chronological / by-state choice stays in the device's preference, like Triage's fold (a phone user comes back to the same view).

Rewrite the spec with these answers (a one-pass edit). It joins `after CR-544`.
