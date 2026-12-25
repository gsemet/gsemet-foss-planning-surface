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

Griller (2026-12-25), on the first specification: reviewed against the six points, nothing dropped. Found by the writer: `nanoid` 3.3.3, under `@excalidraw/excalidraw`, ships in the VSIX and in the embed package with three high advisories and one moderate; it is fixed by one override scoped to Excalidraw (point 4 allows it), tried in a temporary copy. The "15 advisories" of the request are 15 affected packages, from 9 advisories on 5 packages. Its four questions are routine points, settled here for the writer's next run:

7. The audit of shipped packages fails on high and critical, as `just audit` does today. A lower advisory on a shipped package is printed.
8. A new advisory on a development tool that does not ship and has no record is printed and does not fail: the audit is about what ships (point 3). The stricter watch of a recorded package is wanted (point 4).
9. A record that matches no advisory any more is printed and does not fail, so that a change in the registry alone does not turn pull requests red. The pull request that next touches the file removes it.
10. The Copilot canvas plugin is audited too, by the same rule and from its own build list: it ships bundled npm code, and point 3 is about every package whose code ships. If its build cannot give the list at a reasonable cost, the specification says why and the pull request names it as not done.
