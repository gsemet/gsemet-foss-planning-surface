# Keep the reader's scroll made just after a height change

Found while CR-516 (`perf-547-slow-comment-selection`, batch-09) was built, open point 3 of its
coder round 4 (`intake/request.md`). When the preview changes height (a paragraph hidden, an image
loaded, a comment opened or closed), the page settles its layout at the next animation frame
(`stabilizeLayout`, `src/page/features/scrollCore.ts`). A scroll the reader makes in the frame
between the layout and that pass is taken back to the earlier place, and the page posts no scroll
report. Reproduced 5 of 5 in headless Chromium with a temporary probe (scroll asked to 300, page
back at 200, no report).

Wanted (`02-answers.md`): this CR in batch-11; the reader's scroll wins and is kept; a Chromium test
reproduces the case first and passes after the fix; a run first says whether the case already
happened on the commit before CR-516 (1fc9528).

What must not change: a scroll that the layout change itself causes (not the reader's) still does
not become the reading position (SwRS-MDOKFSTUDIO-LIFE-119, scenario S4).
