# Answers

Short name: `pins-env`

Destination: running batch batch-16.
The owner (2026-12-25, Griller session "revue perf et sécurité"), verbatim, on the lot of corrections the review recommended: "ok pour 2 , a griller tout de suite et mettre dans le batch". This item is the first half of one of them, `supply-chain-visible-pins-env-audit`, split on the owner's answer to supply-chain-Q4 ("A. Deux CR (Recommended)": A first, with the visible pins, `.env` and the `nanoid` override; B on top, with the audit of what ships). On the items filed during the specification of the lot, the owner also said, verbatim: "Tu mets les nouvelles CR dans le batch".

No other question to the owner: nothing here changes the product.

The first specification of the whole item is in `supply-chain-visible-pins-env-audit/03-change-spec.md`; its sections 1, 2 and 3, their lines of section 7, and its evidence C1 to C4 and C10 are this item. The writer starts from them.

Routine points (Griller):

1. `vendor/*/SOURCE.json` and the other small text files of `vendor/` show as text in a diff; only the large minified files stay `-diff`. `-text` and `linguist-vendored` stay, and no file of `vendor/` changes.
2. `.env` and `.env.*` are in `.gitignore` and left out of the VSIX, in every folder; a committed example file, if one is wanted, keeps a name the rule lets through. This change adds none.
3. The shipped `nanoid` is fixed by one npm override scoped to `@excalidraw/excalidraw` (constitution section 5), with its reason and when to remove it in "Dependency overrides" of `CONTRIBUTING.md`. No other dependency changes.
4. The override's lock entries are regenerated on the rebased base, not copied from the measure at `ac9561e8`: `release-split` takes `ovsx` out of the root manifest and lock, and CR-683 stacks Dependabot pull requests on the same files.
5. From the critic's finding 7 on the first specification: "State today" says that a `.env` in the VSIX is stopped twice already (`@vscode/vsce` refuses it with ".env files should not be packaged"; `scripts/package_content_check.py` refuses an entry outside its allowlist, `SwRS-MDOKFSTUDIO-DELIV-034`). For the VSIX the change turns a named failure of `just package` into a silent exclusion; the specification says so and the Goal claims no more. The requirement lines say what DELIV-034 already covers beside the `.env` lines of `SwRS-MDOKFSTUDIO-DELIV-031`.
6. From the critic's finding 9: the Goal says what the evidence proves (git shows a text diff of the pin files), not what the forge shows.
7. Proof of the override without the audit of the second half: the full `npm audit --json` at the head reports no advisory on `nanoid`, the installed copies under `@excalidraw/excalidraw` are at 3.3.18 or later, the Excalidraw tests and the visual jobs pass with no reference picture changed. The pull request names the five advisories that remain, none on a shipped package, and says that the audit of what ships is the next change.
8. `just audit` and the CI are not changed here.

Spec critic: not due (four small files and one override; the critic's findings on the first specification that concern this half are points 4 to 6).

Griller (2026-12-25), on the specification: reviewed against the eight points, nothing dropped, no question. Kept from the writer: the scoped override also moves the `nanoid` copy under `@excalidraw/mermaid-to-excalidraw` from 4.0.2 down to 3.x, a copy that does not ship (the build replaces that package with an empty module), and C7 covers it; until the audit of the second half merges, no automated check guards the override, which the specification says; two passages of `CONTRIBUTING.md` are corrected ("Vendored code", the opening of "Dependency overrides"); the vendor pins and the git-ignored `.env` get their requirement in the `delivery` scope. The state was read again at `main` `c1884361`: the same nine advisories. The specification is final.
