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

Spec critic (2026-12-25, one run): 9 findings. Four touch behaviour or the batch's shape and go to the owner as supply-chain-Q1 to Q4 (findings 1, 2, 3 and 5). Five are fixes for the writer's next run, checked by the Griller in the code where marked:

- Critic finding 4 (fix): point 10 is not in the specification. The Copilot canvas plugin is a third list and a third target wherever the VSIX and the embed package are named (Goal, sections 4 and 5, C5, C9, the CI section). `scripts/copilot-canvas.mjs` already has both metafiles and builds the name and version list with `bundledPackages` (checked), so the exit of point 10 ("cannot give the list at a reasonable cost") does not apply. The four questions of the first specification go: points 7 to 10 answer them.
- Critic finding 6 (fix): rule 11 of `.agents/guidelines/ci.guidelines.md` sets a job's limit at about twice its healthy duration and says never to raise one to make a run pass (checked). Section 7 names the rule: the `static` figures it carries and the limit are restated from the pull request's runs, by the rule's own "about twice". "The limit is not raised" goes, or names the rule it rests on. C11 says what follows when the job does not fit.
- Critic finding 7 (fix): "State today" says that a `.env` in the VSIX is stopped twice already: `@vscode/vsce` refuses it (".env files should not be packaged", checked in `node_modules/@vscode/vsce/out/package.js`), and `scripts/package_content_check.py` refuses an entry outside its allowlist (`SwRS-MDOKFSTUDIO-DELIV-034`). For the VSIX the change turns a named failure of `just package` into a silent exclusion; the specification says so, and the Goal no longer claims more. Section 7 says what DELIV-034 already covers beside the `.env` lines of DELIV-031.
- Critic finding 8 (fix): the override's lock entries and the first records are regenerated and read again on the rebased base, not copied from the measure at `ac9561e8`: `release-split` takes `ovsx` out of the root manifest and lock, and CR-683 stacks Dependabot pull requests on the same files.
- Critic finding 9 (fix): the Goal and "State today" say what C1 and C2 prove (git shows a text diff of the pin files), not what the forge shows; no forge view is added to the evidence.
- Whatever the owner answers to Q3: C9 is also run on Windows, where `just preflight` runs `ci-static` whole, audit included.

The owner (2026-12-25), on the critic's four questions:

- supply-chain-Q1 (a recorded package, which does not ship, gets a new advisory below high: does the audit fail?): "A. Un seul seuil (Recommended)". High and critical fail, the rest is printed: one threshold everywhere. Point 4 is read with the threshold of point 7.
- supply-chain-Q2 (a recorded package changes version in the lock file, its recorded advisory still applies and it still does not ship): "A. Échec jusqu'à mise à jour (Recommended)". The audit fails until the record is updated in the same pull request: the record is per version, the watch per package name.
- supply-chain-Q3 (`just audit` on a checkout whose `out/bundle` holds files of an earlier build): "A. Comme un dépôt propre (Recommended)". The audit judges only what the build of the head produces; leftovers never fail it. The rule "a JavaScript file no recorded build accounts for is an error" applies to the files that build writes, not to what the folder held before.
- supply-chain-Q4 (split into two change requests?): "A. Deux CR (Recommended)". A first: visible pins, `.env`, the `nanoid` override. B on top: the audit of what ships.

Griller (2026-12-25), after supply-chain-Q4: this item is now the second half, **the audit of what ships** (sections 4 to 6 of the first specification, their lines of section 7, the CI section, C5 to C9, C11 and C12). The first half is filed as `vendor-pins-visible-env-ignored-nanoid-fixed` (short name `pins-env`): the visible pins, `.env`, and the `nanoid` override. This item starts after it is merged (`depends.json`): point 5 (green on day one) needs the override. The writer's next run:

- takes sections 1 to 3, C1 to C4 and C10 out, and the critic's fixes 7 and 9 with them (they are points of `pins-env`);
- keeps the proof that the audit sees the shipped `nanoid` (C8: with the override removed in a temporary copy, the audit fails and names it);
- applies the owner's answers Q1 to Q3, points 7 to 10 and the critic's fixes 4, 6 and 8;
- the title becomes "Supply chain: the audit covers every shipped package".

The critic does not run again: the answers choose among its own options and add no behaviour it has not read.

Griller (2026-12-25), on the second specification: reviewed against points 3 to 10, the owner's answers Q1 to Q3 and the critic's fixes 4, 6 and 8; nothing dropped. Kept from the writer: C13 (leftovers of an earlier build) and C14 (what ships does not change); the three lists hold 274, 282 and 284 packages at `main` `c1884361`. Its two questions are routine points, for a third and last run:

11. The failure of supply-chain-Q2 applies to every record, whatever the severity of its advisory, as the specification assumes. Q1 is about a new advisory on a recorded package; Q2 is about a record whose written version is no longer the installed one, and the owner chose that such a record is corrected in the same pull request and not left false. So an update that moves `minimatch` to another affected version fails until its two records are updated, although both advisories are moderate. The table of section 2 says so in its row.
12. The script compares versions with advisory ranges through `semver`, and this task allows that one addition (constitution, section 5): `semver` as a declared development dependency, at the version the lock file already holds for it, with no other change to the manifest or the lock file beyond that declaration. A gate on security advisories does not carry a version comparison of its own. A range `semver` cannot read still fails the audit instead of being skipped. "This task allows no dependency change" in section 3 becomes "no other dependency change".

Griller (2026-12-25), on the third specification: points 11 and 12 are in, nothing dropped, no question left. Kept from the writer: `semver` is called with the options npm itself uses for advisories (`includePrerelease` and `loose`), so that an installed pre-release is not left out of a range, with a case in C7; C15 proves that the manifest and the lock file change only by the `semver` declaration (tried in a temporary copy: one line in the lock file). The reading of point 11 was told to the owner, who can still turn it. The specification is final.
