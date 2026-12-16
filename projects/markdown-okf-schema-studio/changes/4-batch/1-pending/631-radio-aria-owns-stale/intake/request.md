# Radio group keeps a stale aria-owns after a 1-2 line shift

Found in CR-614: after a shift of one or two lines, a radio group keeps a stale aria-owns (a real defect on the base). File a fix with the SwRS that covers it and a test that fails before the fix.