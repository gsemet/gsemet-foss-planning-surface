## Summary

On a phone the web board's Batch page wasted its first screen: the title row, four figure tiles in a 2x2 grid and the pull-request column all came before any change request showed, and its graph (dependency levels running left to right) showed one level and a slice of the next, scrolled sideways. The graph is now one vertical column in three bands by state (Finished on top, In progress in the middle, Coming below), the same at every width, and on a phone the page spends less height before the graph.

## Deliverables

- One vertical graph at every width, replacing the horizontal dependency levels:

```mermaid
flowchart TD
  F["Finished band: merged, cancelled, abandoned (always unfolded)"] --> P["In progress band: working, handed back, blocked (the page scrolls here once, on opening)"]
  P --> C["Coming band: queued"]
  P -. "open waits only: arrows in a lane beside the column" .-> C
```

- On a phone (760px or less): the four figures in one row of small tiles (label and value only), the open tab right below them, the pull-request column below the tab, a lighter card in the graph (no folder chip, no footer) and the Graph as the tab the page opens on. On desktop only the graph changes.
- Screenshots (375 x 812 and desktop, before at the base and after at the head): see the section Impacts. **UNVERIFIED** until the browser run is attached.

Impactful choices: the column is centred at a reading width of 720px at most on desktop (token `--graph-width`); an arrow between two cards that are not neighbours runs in a lane beside the column and never crosses a card; a wait that points upward is drawn upward as is; the page scrolls by itself once per page load, the first time the graph is shown, and never again (no scroll on a live update, a resize or a tab change).

## Blast radius

The change is confined to the web board's Batch page (its graph, its phone layout, its default tab on a phone) and the structure tests that guard it; nothing in the server, the CLI or the record changes. A plain `git revert` restores the previous page.

Grade: 1

## Autonomous decisions

- The default-tab rule lives in `store.js` (`defaultTab()`, Graph at 760px or less, else Kanban) and the router reads it, to avoid an import cycle between the router and the store.
- The lighter phone card is a card variant (`lite`) whose folder chip and footer are hidden by CSS at the phone breakpoint, so the markup is the same at every width and a rotation needs no repaint; the page's scroll-by-itself on opening counts the sticky top bar and the phone's bottom bar.
- A closed batch's record draws no arrow now (all its changes are finished): the note of a record without dependencies lost its "no arrow" tail, and `docs/web-board.md` says so.
- The pull-request column goes below the open tab at 1100px or less (the spec says 760px for a phone), because between 761 and about 1100px (a phone turned sideways, a narrow window) the graph's column beside the 380px pull-request column shrank to 100-150px and its cards became unreadable now that the graph no longer scrolls sideways. Above 1100px the column stays on the right. For the same reason the phone rule that put the pull-request column first (`order: -1` in `batch-prs.css`) is gone.
- `docs/web-board.md` and a comment of `scripts/docs_screenshots.py` are updated to the new behaviour (prose only; the screenshots of the docs are retaken by hand before a release).

## Known gaps

- A device that already opened the Batch page keeps the tab it last used (the rule of an address and of the kept tab is unchanged), so an existing phone still opens on Kanban until the Graph is picked once; the Graph default reaches a first visit.
- **UNVERIFIED:** the browser run at 375 x 812 and at desktop width (tile fit, lane arrows, the one scroll) is not attached yet.
- The documentation's screenshots under `docs/` still show the old page; they are retaken by hand before a release.

<details>
<summary>Details</summary>

## Changes

- `js/views/batch-graph.js`: one column in three `.band` sections; arrows only between unfinished changes, routed in a lane beside the column; the fold chip and the dependency levels go.
- `js/views/batch.js`: the one scroll to the In progress band, on the first show of the Graph tab in a page load.
- `js/core/router.js`, `js/core/store.js`: one default-tab rule by width.
- `js/model/semantics.js`: `orderLevels` removed (`levels` stays, it orders each band).
- `css/views/batch-graph.css`, `css/views/batch.css`, `css/components.css`, `css/components/card.css`, `css/components/chip.css`, `css/tokens.css`: the bands, the phone tile row, the PR column after the tab, the lighter card; the `graph-level` container query and `--graph-width` token.
- `js/i18n/en.js`, `js/i18n/fr.js`: the three band headings; the fold keys go.
- `DESIGN.md`, `docs/web-board.md`, `scripts/docs_screenshots.py` (comment), `tests/test_board_graph_arrows.py`: kept true.

## Human decisions

- On a phone the four figures stay as tiles, smaller, in one row of four, and the open tab follows them at once.
- On a phone the pull-request column stays on the page, below the central view.
- Three bands by state: Finished, In progress, Coming; the arrows go downward within a band and the bands are the same in every batch mode.
- The Finished band is drawn unfolded; the page scrolls once to In progress on opening and never by itself again.
- On a phone a card keeps its number, state, title and step line and loses its folder chip and footer.
- Only the open waits are drawn as arrows; a tap still lights all of a change's waits.
- On a phone the Graph is the default tab, the last tab chosen on the device is still kept.
- The vertical graph replaces the horizontal one on desktop too; the page layout stays phone-only.

## Impacts

The Batch page's graph is vertical and in bands at every width; on a phone the page is shorter before the graph and opens on it. The screenshots show the phone page and the desktop graph before and after (to attach).

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_board_graph_arrows.py` (bands, open waits only, no fold, default tab and phone rules), `test_board_design.py` passes
- [x] Local gates at `0c1d4ee`: `just check` (3076 passed, 39 skipped, release notes ok), `just eval-dry-run` (26 of 26 cases as expected)
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [x] Review: approved at `0c1d4ee` (inspector approval recorded in round 2, committed as `0c1d4ee`)
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

## Internal references

CR-546 the-batch-view-on-a-phone-less-vertical-; sibling CR-545 (viewport jump), which this CR does not touch.

</details>
