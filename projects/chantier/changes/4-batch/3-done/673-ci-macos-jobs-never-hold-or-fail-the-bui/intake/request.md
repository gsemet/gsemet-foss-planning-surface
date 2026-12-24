# CI: macOS jobs never hold or fail the build while runners are short

Urgent, ordered by the owner on 2026-12-24 (said to the Chief of Staff of markdown-okf-schema-studio, relayed to this project; verified in that thread).

Owner, verbatim: "Il y a un manque de runner Mac en ce moment. Il faut mettre en tout urgence un PR tout en bas qui rend les build mac non obligatoire. Ça va durer jusqu’en février cette pénurie. Fait le tout de suite". Asked what is wanted: "Non allow failure. Si ca marche pas il faut pas failer le build".

Facts: in .github/workflows/ci.yml the two `just check (macos-latest, n/2)` jobs (macos-15-intel) are already continue-on-error and no check is required on main, but they stay queued for lack of a runner, so the CI run never ends.

Want: a PR at the very bottom of the batch stack, after which a macOS job that fails, or never gets a runner, neither fails nor holds the CI run. Suggested: move the macOS jobs out of the CI workflow into their own non-blocking workflow; keep them running when a runner exists. Keep the comments and docs that name the jobs true (ci.yml, justfile, CONTRIBUTING.md, AGENTS.md if needed). The shortage is expected to end in February.