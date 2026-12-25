# Use case walks: the trust area

One change of the split of `2-backlog/P2/strs-acceptance-remaining-groups`. Every declared path of every live StRS of the `trust` product scope shows a "Tested by" (simulated walk) and an "Accepted by" (acceptance). At `origin/main` `ab2b3c5a`: 9 paths, 9 without a walk, 4 without an acceptance.

It carries the SwRS scenario tests and marker repairs of its area, as CR-505 (https://github.com/gsemet/markdown-okf-schema-studio/pull/532) did for trust-security; CR-505's specification (`5-archives/261126-1304-505-strs-acceptance-tests-and-okfreq-mode-sw/`) is the design.
It goes first and builds what the other 12 share: the simulated bench running the real host logic in memory, and a waived StRS shown "waived" under both "Tested by" and "Accepted by".
