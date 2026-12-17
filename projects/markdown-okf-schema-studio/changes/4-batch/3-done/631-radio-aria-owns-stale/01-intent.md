# A radio group keeps a stale `aria-owns` after a shift of one or two lines

Found in CR-614: after the page shifts the lines of a block by one or two lines (a line added or removed above it), the radio group of the block keeps an `aria-owns` that names the old ids. It is a defect of `main` (not caused by CR-614). Fix it, with the requirement that covers it and a test that fails before the fix.
