# just check runs the unit tests against bundles it did not rebuild

# `just check` runs `unit` without rebuilding the bundles those tests load

Reported by the Foreman on 2026-12-28, from the CR-719 Driver's final report.

After a rebase, four `studioInChromium` tests fail falsely because `just check` runs `unit` against bundles
it did not rebuild. Not reproduced by the Chief of Staff; reproduce first.
