# Answers

Q1. Which views get the full-screen button and the zoom in the URL? Answer: Timeline, Batch graph, Gantt, all views that zoom (the same rule everywhere a view zooms).
Q2. What does full screen do? Answer: both. First a full-page view (the view alone, no sidebar, back to the normal page by a button and Escape), then the possibility to go on to the browser's full screen.
Q3. How is the origin of a vertical arrow shown? Answer: a dot at the origin, on the bar the arrow leaves, and a pill with the number of the CR it leaves from, even when that bar is off screen. No hover highlight asked.
Q4. Which view gets the arrow origins? Answer: the Gantt (the user's screenshot is the Gantt; the Timeline draws no dependency arrows).
Q5. Zoom in the address vs the device setting: the address `z=` wins for that page load only; a zoom change by hand updates both the address and the saved setting, as today.
Q6. Escape in full page with runs picked on the Timeline: first Escape clears the picked runs, the second leaves the full page (innermost first).
Q7. Is the full page kept in the address (`fs=1`)? Answer: no, only the zoom; the full page resets on reload.
Note: no spec-critic ran on this CR (small, three answers, all recorded); the user answered the writer's four open questions directly.
