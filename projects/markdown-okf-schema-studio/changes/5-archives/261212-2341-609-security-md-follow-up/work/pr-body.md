## Summary

`SECURITY.md` overstated what external PlantUML is held to, and nothing proved that the extension makes no network call of its own. The package also shipped three development files no run reads. This makes the security text say only what the code does and a test proves, and drops the three files from the extension package.

## Deliverables

- **PlantUML text.** The `ALLOWLIST` security profile reaches PlantUML through its environment (`PLANTUML_SECURITY_PROFILE`), for the configured JAR and for a `plantuml` command on `PATH` alike. For the JAR, Java properties only set the readable folder and the size limit. A PlantUML too old to read the variable, or a launcher that drops the environment, does not apply the profile. `docs/security-evidence.md` says the same.
- **No inherited PlantUML variables, proved.** The previous environment filter already keeps `PLANTUML_*` host variables out, so no source change was needed. Two tests now prove it: the renderer test checks what the renderer hands over for both paths, the runner test spawns a real process and checks the environment it receives.
- **No network call of its own, proved.** A build test reads a rebuild of the head (bundle step, then the packaging tool's file list), not the VSIX file `just package` writes. It scans the host bundles `extension.js`, `renderWorker.js`, `lazy/highlight.js`, `lazy/katex.js` and every shipped `.py` file, and fails, naming the file and the module or call, on a network module, a call of `fetch`, `WebSocket` or `XMLHttpRequest`, or a Python network import. The page bundles are bounded by the Content Security Policy instead.
- **Three files out of the package.** `release-notes.md`, `.python-version` and `tsconfig.vscode-min.json` join `.vscodeignore` and leave the package content allowlist; the package contract test fails if one of the three lines is removed.

- **Where each gap stands.** PlantUML sentence on the profile: closed here (text corrected). PlantUML sentence on the address: already closed by the earlier environment filter of this stack (the `PLANTUML_*` host variables are refused), now proved by the renderer and runner tests. No test for "no network call": closed here (build scan). No test for the inherited environment: closed here (same two tests). Three stray files: closed here (`.vscodeignore`, allowlist, contract test).

```text
before  VSIX holds: release-notes.md, .python-version, tsconfig.vscode-min.json
after   VSIX holds: none of the three (contract test + package content check)
```

## Changes

- `SECURITY.md`, `docs/security-evidence.md`, `CHANGELOG.md`.
- `test/security/networkScan.ts` (pure scan), `networkScan.test.ts` (its counter-cases), `builtPackage.test.ts` (the build scan).
- `test/core/render/plantUmlRenderer.test.ts`, `test/node-services/processRunner.test.ts` (PlantUML environment).
- `.vscodeignore`, `scripts/package-content-allowlist.txt`, `test/security/package-contract.test.ts`.
- Requirements: a new scenario on the PlantUML environment requirement (an inherited `PLANTUML_*` variable does not reach PlantUML), a new user requirement for the no-network promise (approved 2026-12-11), a new software requirement derived from it with its marker companion `src/node-services/hostBundle.markers.ts`, the package-content requirement extended, and a log entry.

## Impacts

No visual change. The extension package is slightly smaller; `SECURITY.md` is more precise and its claims are backed by tests.

## Blast radius

Grade: **1**. Documentation, tests, and three lines of packaging configuration; no runtime source changed. A plain `git revert` restores the previous state.

## Autonomous decisions

- The PlantUML environment point needed no code: the existing filter already drops inherited `PLANTUML_*` variables, so only tests and text were added.
- `node:child_process` stays on the network-module allowlist of the build test, with its reason in the test: its only use is the opt-in external PlantUML.

## Known gaps

- The approval time of day of the new user requirement was not recorded (the answer has the date only); it is recorded as 2026-12-11T00:00:00+01:00 and the owner may correct it.

<details>
<summary>Details</summary>

## Test plan

- [x] New or changed tests (they fail on the previous code): renderer and runner PlantUML environment tests, build network scan with counter-cases, package contract rows
- [x] Local gates: `just check` pass at `8443677`; `just requirements-ids-check` pass at `7934838`
- [x] Evidence: before at `29a10d1`, after at `7934838`: the package of the base holds the three files, the package at the head holds none; no screenshot, nothing visual changes
- [x] Review: approved at `79e9214` (committed as `8443677`)
- [x] Verified at `7934838`
- [x] CI green at `7934838`

</details>

## Internal references

CR-609, follow-up of CR-599 (PR #681).
