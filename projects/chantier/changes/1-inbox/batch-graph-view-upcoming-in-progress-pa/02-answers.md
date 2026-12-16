# Answers

Grilled with the user in French, 2026-12-16. Answers recorded in English. Put in order after Q14; an answer the
user replaced is named under "Replaced". The reference mock is `work/prototypes/D-multi-project-page.html`.

## Decided by the user

- **Q1. Prototype A**: vertical, each zone a full-width background band with its heading (word, count).
- **Q8. Order**: Finished on top, In progress in the middle, Coming at the bottom. The intake `request.md` says
  the opposite; the user's own words rule: "I asked for the view to be reversed with the finished ones on top and
  the to-do ones at the bottom, centred at load on the In progress zone". It is today's order, so the order inside
  a zone and the arrows' direction stay as they are.
- **Q4. Depends on CR-644** (`depends.json`): it lands after it, and changes it.
- **Q6. Bands aligned across the columns**: "the In progress band must be aligned, so enlarge it where there
  are not enough CRs". A band is as tall as the tallest of its kind.
- **Q7. Edge shadows**: "a shadow zone at the top and at the bottom to show that the zone goes on beneath the rest
  of the interface and that one must scroll".
- **Q9. The columns scroll together**: one vertical scroll for the row.
- **Q10. Background drag**: "I must be able to scroll horizontally by grabbing the background, as in the other
  zones like the Gantt". Never from a card, a link or a button.
- **Q11. One view to maintain**, for one project or several: "refactor the code well so that only one view like
  this is maintained, be it single or multi project".
- **Q12. A button that reduces the columns' width drastically**, to show many columns.
- **Q13. The arrows are the dependencies, with a legend at the bottom of the view.** Meaning unchanged: from the CR
  that finishes first to the CR that depends on it.
- **Q14. Centring, everywhere**: asked whether the view follows In progress until moved, or is centred once at
  opening, the user answered: "yes, the view must load on In progress". Decided: it **loads centred on In
  progress**. What it does afterwards is below, confirmed with the mock.

- **Q15. The view has the + and − buttons** ("and where are the + − buttons"): the same group as the Timeline and the
  Gantt, `‹ › − +`.
- **Q16. No "before" and "after" words on hover**: "remove the before/after badges when I hover the arrows".

- **Q17. Grilled enough: yes.** On the mock with the points below: "yes, I think the design is done. Keep the mock in
  the CR's folder and send the spec to the Chief of Staff". The mock stays in `work/prototypes/`.

## Confirmed with the mock (Q17)

- After loading, the view follows In progress as CRs move, until the user moves it vertically; then it stays and
  one "Recentre" button shows for the page. A sideways move does not stop the following.
- Every band is drawn in every column, empty or not ("Nothing in progress"), one project included. CR-644's table
  for a batch with nothing in progress is then not needed: the target is always the middle of that band.
- In a band taller than its CRs, Finished's CRs sit at the bottom of their band, In progress's and Coming's at the top.
- The shadows, the drag and the legend also apply with one project.
- A narrow card keeps the number, the state icon and the title on two lines. The legend lists the state icons.
- A ring where an arrow starts; on hover, the linked cards and arrows stand out, the others are dimmed. Arrows
  are always visible.
- The user asked: "and in the finished CRs the dependencies are not shown?" Today's Graph draws only those between
  unfinished CRs. The mock now draws them all: one whose first CR is finished is dashed and lighter, and the legend
  says so ("A is finished: nothing to wait for").
- − and + change the columns' width in steps, also with Ctrl + wheel; the "Narrow columns" button jumps to the
  narrowest (Q12). With one project they change the cards' width.

## Replaced

- Q1's first order (Coming on top) and the reversed order inside a zone: replaced by Q8.
- Q2 (the Batch page centred once, then free, no "Recentre"), and Q3 (CR-644 keeps its own centring): replaced by
  Q9, Q11 and Q14.
- The legend in the page's head: replaced by Q13.

## Destination

Asked with the approval; the user chose the open batch.

Destination: running batch batch-36.

## Spec writer's open questions (2026-12-16, user via the ask tool)
- Q19 (closed batch, Graph tab): the new view with the Finished band only, opened at its top, its recorded dependencies dashed. Recommended, taken.
- Q20 (which dependencies): every declared one, as in the approved mock. Recommended, taken.
- Q21 (phone and narrow screens): the user chose "keep the current page": the Graph tab is NOT made full-screen on a narrow screen; the PR list stays below the graph as today. This is NOT the writer's proposal; the spec's narrow-screen part is rewritten to keep today's page layout for the Graph tab and the Batches page keeps what CR-644 does today.
- Q22 to Q25 (width kept in the browser after a reload; legend lists the states present and drops today's "Hover a CR…" line; an empty or refused column shows its sentence in the In progress band, no CR yet = three empty bands on the Batches page and today's sentence on the Batch page; no column head with one project): recommended, taken.
- Q26 (critic, arrow to a cancelled or abandoned CR): solid while the first CR is not merged or done; dashed only once it is merged or done. Recommended, taken.
- Q27 (critic, hover): only the arrows that start or end at the hovered CR, as in the mock. Recommended, taken.
- Q28 (critic, one project, the four buttons): − and + skip the widths that change nothing and grey at the real limit; ‹ › are hidden, as on the Timeline. Recommended, taken.
- Critic fixes without a question: the local Windows gate is owed only by the CR on top of the stack or of its part; correct the CR-643 overlap entry (test-only, its pan-drag test must stay green) and add the sidebar CR and the old-batch CR (the second rebases); name the existing assertions (`test_board_graph_arrows.py`, the `VIEWS` list of `test_board_pan_web.py`) and the two `docs/chantier-web.md` paragraphs to update. Q2 of the critic (what is first on screen on a phone) is moot with Q21 (current page kept).
