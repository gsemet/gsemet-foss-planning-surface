# Batch view: the column head stays in sight while the page scrolls

Asked by the user (2026-12-31), with a screenshot of a project's Batch page in a narrow window.

Verbatim: "dans la vue batch d un projet [screenshot] je tavais demander de sticky l entete comme sur la vue graph multi projet ? c est pas fait?"

Wanted: in a project's Batch view (Graph and DAG), the head of each column stays visible while the page
scrolls, as it does on the multi-project Batches page.

Seen: after scrolling, the line of buttons (Recentre, -, +, full page) stays, made so by CR-698, but the
column head has scrolled away. Likely cause, read in the code and not measured: in the paged view the
page scrolls, not the view's box, so `.batch .bhd` (`css/views/batch-graph.css`, `top: 0`) does not stick
under the page's bar and the button line.
