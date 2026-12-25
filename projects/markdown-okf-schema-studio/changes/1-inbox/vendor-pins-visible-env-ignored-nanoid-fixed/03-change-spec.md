# Supply chain: visible vendor pins, ignored .env, shipped nanoid fixed

## Goal

- Git shows a change to the pins of `vendor/` as a text diff, with the old and new lines.
- Git ignores a `.env` file, so it is not committed by accident, and packaging leaves it out.
- The `nanoid` that ships inside Excalidraw no longer has a known advisory.

The user of the extension sees no difference.

## State today

Read and measured on 2026-12-25 at `main` `c1884361`.

- **Vendor pins.** `.gitattributes` marks all of `vendor/**` as `-text -diff linguist-vendored`. Git therefore treats `vendor/drawio/SOURCE.json` and `vendor/gitleaks/SOURCE.json`, which hold the pinned versions and checksums, as binary in a diff.
- **`.env`.** The `justfile` loads it (`set dotenv-load`). Neither `.gitignore` nor `.vscodeignore` names it. No `.env` file is tracked.
- **`.env` in the VSIX.** Two checks already stop it:
  - `@vscode/vsce` refuses it with ".env files should not be packaged";
  - `scripts/package_content_check.py` refuses any entry outside its allowlist (`SwRS-MDOKFSTUDIO-DELIV-034`).
- **`nanoid`.** Version 3.3.3, under `@excalidraw/excalidraw`, is bundled in the VSIX and in the embed package. It has three high advisories (GHSA-28wg-ghj8-5hjv, GHSA-2v37-7h3g-55p8, GHSA-xwg4-73v4-xw9w) and one moderate (GHSA-mwcw-c2x4-8c55). A second nested copy, 4.0.2 under `@excalidraw/mermaid-to-excalidraw`, has the same four and does not ship.
- **`just audit`** misses this: it skips development dependencies, and Excalidraw is one.

## What changes

### 1. Vendor pins (`.gitattributes`)

- `vendor/**` keeps `-text` and `linguist-vendored`, and loses `-diff`.
- Only `vendor/drawio/stencils.min.js` and `vendor/drawio/viewer-static.min.js` stay `-diff`.
- Both `SOURCE.json`, both `LICENSE` and `vendor/gitleaks/gitleaks.toml` show as text.
- The comment above the rule is updated to say this.
- No file of `vendor/` changes.

### 2. `.env` (`.gitignore`, `.vscodeignore`)

- `.gitignore` ignores `.env` and `.env.*`, in every folder.
- `.vscodeignore` lists `**/.env` and `**/.env.*`. The packaging tool matches a pattern against the whole path, so the `**/` is needed to cover nested folders.
- There is no negated rule. An example file, if one is ever wanted, takes a name the rules let through, such as `example.env`. This change adds none.

For the VSIX, this replaces a named failure of `just package` with a silent exclusion. The two existing checks stay as they are.

### 3. The shipped `nanoid` (`package.json`, `package-lock.json`)

- `overrides` gains one entry, scoped to `@excalidraw/excalidraw`, that gives `nanoid` 3.3.18 or later in the 3.x line. This task allows that override (constitution, section 5) and no other dependency change.
- The scope also covers the copy under `@excalidraw/mermaid-to-excalidraw`, which goes from 4.0.2 down to 3.x. It does not ship: `scripts/excalidraw-bundle.mjs` replaces that package with an empty module.
- The lock entries are regenerated on the rebased base. They are not copied from the trial made at `ac9561e8`, because other changes in flight touch the same two files. In that trial both copies moved to 3.3.20 and nothing else in the lock file changed.

### 4. Requirements

- **`SwRS-MDOKFSTUDIO-DELIV-031`**: S3 lists the two `.env` patterns, and S4 gains the refusal of a `.vscodeignore` without them. Its verification notes say that `SwRS-MDOKFSTUDIO-DELIV-034` already refuses a `.env` that reaches the VSIX, since it is on no pattern of the allowlist.
- **Vendor pins and git-ignored `.env`**: no requirement covers them today. They are specified in the `delivery` scope, derived from `StRS-MDOKFSTUDIO-TRUST-006`, with any new requirement created by `okfreq new`. The two behaviours are not joined in one SwRS (`requirements/guidelines/project.guidelines.md`, "Statement").
- `SwRS-MDOKFSTUDIO-DELIV-034` keeps its text and behaviour.
- `just requirements-update` is run, and `requirements/tiers/log.md` gains a dated entry.

### 5. `CONTRIBUTING.md`

- "Vendored code" quotes the old `.gitattributes` rule. It now says which files stay `-diff`, and that the pin files show as text.
- "Dependency overrides" gains the `nanoid` override:
  - the reason: Excalidraw asks for exactly 3.3.3, which ships and has the four advisories;
  - when to remove it: once the Excalidraw packages ask for a patched `nanoid` themselves, checked with `npm ls nanoid`.
- The opening sentence of that section speaks of two MyST parsers only, so it is adjusted to make room for this entry.

## Out of scope

- `just audit` and the CI: unchanged. The audit of what ships is the next change, `supply-chain-visible-pins-env-audit`, which starts after this one is merged. Until then, no automated check guards the override.
- The five advisories that remain, none on a shipped package. The pull request names them and says that the audit is the next change:
  - `lodash-es` 4.17.21 under `langium`: GHSA-r5fr-rjxr-66jc (high), GHSA-xxjr-mmjv-4gpg (moderate);
  - `minimatch` 10.2.6: GHSA-g3hv-75wg-m249, GHSA-c859-jr93-m5j4 (moderate);
  - `katex` 0.16.47 under `@excalidraw/mermaid-to-excalidraw`: GHSA-238p-pmpm-9mq7 (low).
- How the forge displays the diff: the evidence covers git only.

## Evidence

The checks read the repository's own `.gitattributes`, `.gitignore`, `.vscodeignore`, `package.json` and `package-lock.json` at the head under test, not a copy kept with the tests.

- **C1**: a test runs `git check-attr` on every tracked file of `vendor/`. `diff` is `unset` for the two minified files and for no other; `text` is `unset` and `linguist-vendored` is `set` for all. It fails on the code before this change.
- **C2**: in a temporary repository that uses the project's `.gitattributes`, a changed `vendor/drawio/SOURCE.json` and a changed `vendor/gitleaks/SOURCE.json` each give a text diff with the old and new lines. A changed `vendor/drawio/viewer-static.min.js` gives a binary one.
- **C3**: with the project's `.gitignore` and without the machine's own excludes, git ignores `.env`, `.env.local` and `examples/embed-vite/.env`, and does not ignore `example.env`. The test fails on the code before this change.
- **C4**: with the project's `.vscodeignore`, the packaging tool's file listing leaves out `.env` and `.env.local`, both at the root and in a folder that ships. The contract test in `test/security/package-contract.test.ts` fails when either pattern is removed.
- **C5**: after an install from the lock file, `npm ls nanoid` shows every copy under `@excalidraw/excalidraw` at 3.3.18 or later, in the 3.x line. The diff of `package.json` holds only the override, and the diff of `package-lock.json` against the rebased base holds only the `nanoid` entries it moves.
- **C6**: the full `npm audit --json` at the head, development dependencies included, reports no advisory on `nanoid`. The pull request lists the advisories that remain, read from that run. If they differ from the five above, it says so, and says whether each new one is on a shipped package.
- **C7**: the Excalidraw tests and the visual jobs pass with no reference picture changed.
- **C8**: `just requirements-lint` passes, no existing assertion changes its intent, and no file of `vendor/`, of `.github/` or the `audit` recipe is in the diff.

## Questions for the Chief of Staff

None.
