# Answers

Short name: `supply-chain`

Destination: running batch batch-16.
The owner (2026-12-25, Griller session "revue perf et sécurité"), verbatim, on the lot of corrections the review recommended (this item is one of them): "ok pour 2 , a griller tout de suite et mettre dans le batch"

No question to the owner: nothing here changes the product.

Routine points (Griller):

1. `vendor/*/SOURCE.json` and the other small text files of `vendor/` show as text in a diff; only the large minified files stay `-diff`.
2. `.env` and `.env.*` are in `.gitignore` and left out of the VSIX; a committed example file, if one is wanted, keeps a name the rule lets through.
3. The audit covers every package whose code ships in the VSIX or in the embed package. How it knows which ones ship comes from the build (the bundle's own list), not from a hand-kept list.
4. Each advisory of today is handled before the audit is turned on in CI: fixed (an override or an upgrade the task allows, constitution section 5) or recorded as not shipped with its proof. A recorded exception names one advisory and one package; a new advisory on the same package fails the audit.
5. The CI `static` job must be green on `main` when this merges: the change never lands an audit that fails on day one.
6. Out, each named in the pull request: a check that downloads the vendored files again, the unpinned `npm-check-updates` of `just update`, the plugin catalogs that serve `main`.

Spec critic: due (a CI gate that can turn every pull request red, and a rule on which advisories are accepted).
