# The local check ends on Windows, and no push serves a single line

## Why
On the owner's Windows machine `just check` never ends, so Drivers wait 15 to 48 minutes, miss real failures and leave processes that load the machine. Eight pushes of batch-16 also re-ran the whole CI for one line.

## What
- `just check` ends, green on a sound tree, on a Windows machine with Node.js from scoop or from fnm. A test that hangs is stopped and named, with its child processes.
- One local gate before the push: `just check`. The green pull request CI at the same commit counts as `just preflight` (constitution, section 4, and the files that repeat the gate).
- The release adds the pull request number to the changelog lines; the author no longer pushes for it.
- The requirements log is put in form as part of a rebase, before the push.

## Out of scope
The duration of the CI (`normal-cr-in-40-minutes-to-green-ci`), the chantier roles, the performance of the product.
