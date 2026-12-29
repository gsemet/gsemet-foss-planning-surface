# A card between context tags is drawn and can be commented

# A card between context tags is drawn, and its text can be commented

Split from CR-736 (2026-12-29, the user's decision). After release 1.19.0.

Context tags around a card (also a grid, a tab set, a note) must show the panel and the card, with no
literal tag, no unresolved directive and no text swallowed. Commenting text inside such a card must work
wherever main accepts it today, and rendering must stay linear.

Why it is its own CR: the comment placement inside these cards blocked rounds 3, 4 and 5 of CR-736. It
needs a design grill before any code. CR-736's local backup branch and its specification (Case 1) are
the starting material.
