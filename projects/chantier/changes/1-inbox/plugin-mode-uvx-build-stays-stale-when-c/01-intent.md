# A plugin-mode run uses the code of its checkout, never a stale cached build

A project running chantier in plugin mode (`uvx --from <checkout> chantier`) gets a build that uv caches by version: a code change with no version bump is not rebuilt, with no notice. Eval run 7 (real-foreman, T3 Code, Windows, 2026-12-03) ran a cached build of `55ae4bba` while the head under test was `36f7d4b`: the cards were read live and the CLI was old, so none of the run's CLI fixes was exercised. Run 6 had met a stale build too.

Fix: the build a plugin-mode call runs follows the checkout's code, with no version bump.

Source: `intake/request.md`; eval run 7's report `evals/results/real-foreman-2026-12-03-run7.md`, which states the head and not the stale build.
