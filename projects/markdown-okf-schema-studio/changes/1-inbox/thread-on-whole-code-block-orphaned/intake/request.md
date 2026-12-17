# Thread on a whole code block is orphaned, not highlighted

Found by CR-634 (CFM specification), 2026-12-17. A comment thread attached to a whole fenced code block is orphaned: the Studio does not highlight the block (example 20 of the CFM page). Make the Studio highlight the whole block, or decide the CFM rule differently; the owner chooses. Related: the test `hostBridgeInChromium` is flaky on main (seen by CR-634's Driver); check whether it needs its own item. Grill before any code.
