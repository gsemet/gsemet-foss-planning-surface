# CR-695 verification, round 1 (2026-12-26, Windows, uncommitted worktree head on f9f3f08b)

## C1 to C4 on the base, then on the change

New tests run with the configuration files of the base (before the change): 24 tests, 18 pass, 6 fail.

| Evidence | Failing test on the base | On the change |
|---|---|---|
| C1 | only the two minified vendored files are without a diff, and every vendored file keeps its bytes | pass |
| C2 | a changed pin file shows its old and new lines, and a changed minified viewer shows as binary | pass |
| C3 | git ignores a local environment file in every folder, and not a file named example.env | pass |
| C4 | the packaging tool lists no .env file, at the root or in a folder that ships | pass |
| C4 | CR 135: the VSIX leaves out... (`.vscodeignore must exclude **/.env`) | pass |
| C4 | the .vscodeignore contract fails when out is excluded or source maps are kept (same message) | pass |

## C5 `npm ls nanoid`, after `npm ci` from the lock file

```text
markdown-okf-schema-studio@1.18.0
+-- @excalidraw/excalidraw@0.18.1
| +-- @excalidraw/mermaid-to-excalidraw@2.2.2
| | `-- nanoid@3.3.20
| `-- nanoid@3.3.20
`-- myst-parser@1.8.1
  +-- myst-common@1.13.0
  | `-- nanoid@5.1.16
  `-- myst-directives@1.8.1
    `-- nanoid@5.1.16 deduped
```

`package.json` diff: the override only. `package-lock.json` diff: the two `nanoid` entries (3.3.3 to 3.3.20, 4.0.2 to 3.3.20).

## C6 `npm audit --json`, development dependencies included

Package entries: 14 (critical 0, high 8, moderate 3, low 3). No entry for `nanoid`. The other entries are dependents of the five advisories below, which are the five the specification lists.

| Package | Version and place | Advisory | Severity | On a shipped package |
|---|---|---|---|---|
| lodash-es | 4.17.21, under langium, under @excalidraw/mermaid-to-excalidraw | GHSA-r5fr-rjxr-66jc | high | no |
| lodash-es | same | GHSA-xxjr-mmjv-4gpg | moderate | no |
| minimatch | 10.2.6, under @stryker-mutator/core and @vscode/vsce | GHSA-g3hv-75wg-m249 | moderate | no |
| minimatch | same | GHSA-c859-jr93-m5j4 | moderate | no |
| katex | 0.16.47, under @excalidraw/mermaid-to-excalidraw | GHSA-238p-pmpm-9mq7 | low | no |

`@excalidraw/mermaid-to-excalidraw` is replaced by an empty module in the bundle; `minimatch` is reached only by development tools. The shipped `mermaid` uses other releases of `lodash-es` (4.18.1) and `katex` (0.18.10).

## C7 Excalidraw tests

- Unit suites of Excalidraw, the bundle and the pages that load it: 158 tests, 158 pass, 0 skipped.
- Visual scenarios `diagrams/v23` to `v26` (Excalidraw, cream and dark, valid and broken): 4 of 4 pass, no reference picture changed.
- The full visual jobs and the embed job were not run locally; CI runs them.

## C8

`just requirements-lint` passes (its two title-length warnings are on SwRS-MDOKFSTUDIO-EDIT-139 and -140, not touched here). The assertions of the existing tests are unchanged; new ones are added. No file of `vendor/` or `.github/`, and not the `audit` recipe, is in the diff.
