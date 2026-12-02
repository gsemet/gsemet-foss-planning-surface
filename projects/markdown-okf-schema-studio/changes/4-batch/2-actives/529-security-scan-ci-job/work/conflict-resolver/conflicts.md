# Conflicts: rebase of CR-529 onto origin/main 35b1e0dd

Result: rebase finished clean, 7 commits, no merge commit. Head e0c314d3 (ci: scan for secrets and dynamic code on every pull request). Old head 3aa38348.

## Commit 5 (b56b6a0c, build: add the Codex plugin manifest)

- `requirements/tiers/log.md`, one hunk under `## 2026-12-01`: origin/main added the CR-531 entry, this CR added the CR-529 entry at the same spot. Kept both, as two `###` sections, origin/main's CR-531 first, then CR-529 (blank line between). No other line changed; no BOM (file starts with `# U`, as before).
- `requirements/tiers/swrs/rendering-core/index.md`: auto-merged, checked: the only difference to origin/main is the CORE-074 line this CR rewrites.

## Commit 7 (e0c314d3, ci: scan for secrets and dynamic code)

Origin/main (CR-531, commit 6856e3fd) renamed "simulated bench" to "simulated VS Code host" and dropped the "Where" column of the test-level table. This CR added the security scan to the same lines.

- `docs/how-we-test.md`, hunk 1 (the "Every pull request" bullet): kept origin/main's "simulated VS Code host", added this CR's "It also runs the security scan."
- `docs/how-we-test.md`, hunk 2 (the table): kept origin/main's table without the "Where" column and its "Simulated VS Code host" row; reapplied this CR's change to the Security row (command adds `just ci-security`, CI job adds `security`). This CR's "Where" column values are dropped on purpose (origin/main removed the column).
- `images/how-we-test/test-levels.svg`, hunk on the `<desc>`: kept origin/main's "simulated VS Code host" wording (both occurrences), added this CR's "with the security scan in the job security". The visible label "static, static-windows, security" auto-merged. No "simulated bench" left in either file.

No file starts with a BOM before or after (the SVG starts with `<sv`, the markdown files with `# `/`#`).

## Fast gate

Command as run: `just requirements-lint` (okfreq validate --check-links, okfreq lint --check --check-links, okfreq update-coverage --check, check_main_paths.py, check:diagrams), the requirements part of `just check`. Result: exit 0; 0 indexes would change, 0 projections would change, 0 files would change, main paths all valid, 94 use case diagrams parse. It prints W2 "Broken cross-link" warnings on palette-slash SwRS files untouched by this CR (they are warnings, exit 0). The whole `just check` was not run, as ordered.
