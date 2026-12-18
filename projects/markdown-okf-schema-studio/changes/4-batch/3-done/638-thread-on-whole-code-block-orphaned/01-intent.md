# Thread on a whole code block: highlight the block, state the rule, fix the flaky host-bridge test

A comment thread attached to a whole fenced code block is orphaned today: the Studio does not highlight the block (example 20 of the CFM page, found by CR-634). The same change also fixes the flaky test `hostBridgeInChromium`.

- A thread on a whole code block highlights the whole block, as a thread on a paragraph highlights the paragraph, with its pin.
- A thread on one or more lines of a code block highlights those lines. The CFM page states the difference between the two and example 20 stops being a stated deviation.
- The test `hostBridgeInChromium` ("a preference the reader sets is still set after the application's page reloads") is red now and then, also on `main`. Prove the cause, then fix the test or the code in this same change.

Out of scope: any other anchor kind, release and notes.
