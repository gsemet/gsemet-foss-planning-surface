# Context tags leave stray source by an alert card or a paragraph

# Context tags: stray source shown next to an alert card or after paragraph text

Left open by CR-710 (PR #848), listed in its "Known gaps"; both differ from the base branch.

1. Context tags around a card that holds an alert show the card as an unresolved directive, with the
   alert's source and a stray `:::` block. The base branch showed neither the card nor the alert there.
2. Context tags directly after paragraph text: the closing tag shows as literal text.

Not reproduced by the Chief of Staff; reproduce first.
