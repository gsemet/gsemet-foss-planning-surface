# Intent: Take the open Dependabot updates in one change

## What the owner asked (2026-12-02, verbatim)

"Mets à jour toi-même et clos toutes ces PR dependabot"

## Why

Eight Dependabot pull requests (#578 to #585) are open on `main` (f9a111d9). Taken one by one they
cannot be proved: they edit the same files (`package.json`, `package-lock.json`, the three
workflows), and two of them only work together. The npm group (#579) is red on its own: it moves the
npm `playwright-core` to 1.65 (Chromium build 1255) while the Python `playwright` that installs
Chromium stays at 1.64.1 (build 1248) until #578 lands, and it moves two MyST packages past the
versions whose in-memory source patches were reviewed, which the build refuses
("Review the MyST source patch for markdown-it-myst@1.1.0 (reviewed: 1.0.19)").

## Outcome

One pull request on the current `main` that takes every update that can be taken, declines with a
reason the ones that cannot, regenerates the lock files with the project's tools and is proved by
`just preflight`, the local real-window runs and a heavy CI run at its head. The Chief of Staff then
closes the eight Dependabot pull requests, each with a comment naming the replacing pull request.
