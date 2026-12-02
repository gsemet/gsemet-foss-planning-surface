# Set up gitleaks on the repository and on the built VSIX

Set up gitleaks in the project's security scan, on the owner's request (2026-12-02): the Open VSX refusal of v1.14.0 ("Potential secret found in extension/out/bundle/excalidrawPreview.js:1 (rule: gcp-api-key)", CR "open-vsx-refuses-the-vsix-a-firebase-key") is the kind of finding a gitleaks run catches before the tag. `gcp-api-key` is a gitleaks rule id.

Wanted:
- gitleaks runs locally (`just security-scan` or its own target, part of `just check` or `just preflight` as the project's rules say) and in CI (the `security` job), pinned and offline like the other scanners (detect-secrets, semgrep, plugin-scanner, which `just security-scan` already runs on the committed files of HEAD).
- It scans what ships, not only the repository: the built bundles (`out/bundle/`), the unpacked VSIX that `just package` makes, and the committed files; the existing scan misses a key that only exists in a build output (here a public Firebase key inlined from `node_modules` by the bundler).
- A config (`.gitleaks.toml` or equivalent) with the project's allowances, each with file, rule and reason, the way `.plugin-scanner-allowed.json` and the `.secrets.baseline` do, and a run of it over the release's VSIX in the release check so a finding stops the release before the tag.
- Decide how it relates to the guard the CR "open-vsx-refuses-the-vsix-a-firebase-key" adds (a minimal check of the VSIX): gitleaks replaces it or it stays as a fast pre-check, and say why. Work from that CR's merged state: it lands first.
- Find how to get the gitleaks binary pinned by a lock file or a checksum on Windows and Linux (the project installs its other tools through `just dev` and `uv`/`npm`; no global install), and the CI cost.
