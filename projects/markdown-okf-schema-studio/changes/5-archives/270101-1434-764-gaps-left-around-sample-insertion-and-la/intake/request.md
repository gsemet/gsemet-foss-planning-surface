# Gaps left around sample insertion and label lines

# Gaps left around sample insertion and label lines (from CR-752, PR #912)

To be fixed after 1.19.0. Found while reviewing CR-752; reported by the Foreman, not reproduced by the Chief of Staff.

1. A label-shaped line that is no real label, such as `(x y)=`, can be partly read as one.
2. HTML table and Table with caption misbehave with a label line directly under them.
3. A label indented into a footnote stops working once a sample follows, and a one-paragraph footnote disappears from the preview.
4. A click on a list item or an alert opens only that part, so a sample can split the block in the document.
5. A multi-line reference definition under a label can leave the sample between label and block, or move the label.
6. Two unusual footnote shapes under a label can take the label or push the sample too far down.
7. A fenced sample written inside a directive with the same fence closes that directive (predates CR-752).
