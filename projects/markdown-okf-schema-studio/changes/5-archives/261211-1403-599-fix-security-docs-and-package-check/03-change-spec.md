# Fix the security evidence and check the VSIX entries against a list

## Goal

This is part D of `deep-analysis-review` (split on the user's word, 2026-12-11; source
specification `2-backlog/P2/deep-analysis-review/03-change-spec.md`, sections 6 and 12, and its
`02-answers.md`). It has no `src/` behaviour change and can run now, before the other parts.

When it is done:

- the repository holds no build module that only its own tests use;
- `docs/security-evidence.md` describes the code that ships, not the retired Sphinx pipeline, and
  every claim in it names the test or the requirement that proves it;
- `just package`, and so `just security-scan`, fails when the VSIX holds an entry that is on no
  list kept in the repository, and names that entry.

The line numbers below are those of `origin/main` at `170f3d3d`. The coder finds each place again
at the head the CR starts from.

## What changes

### 1. SUP-04: dead build modules

`src/node-services/build/snapshotWorkspace.ts` and `src/node-services/build/sourceTransforms.ts`
are imported only by each other and by their tests (`snapshotWorkspace.ts:10` imports
`sourceTransforms`; `sourceTransforms.ts:66-70` calls itself part of the legacy staged-Sphinx
path). No `@implements_req` or `@tests_req` marker is in these four files at `170f3d3d`.

Change:

- Delete `src/node-services/build/snapshotWorkspace.ts`, `src/node-services/build/sourceTransforms.ts`,
  `test/node-services/build/snapshotWorkspace.test.ts` and `test/node-services/build/sourceTransforms.test.ts`.
- `src/node-services/build/buildQueue.ts` and its test stay.
- If the head the CR starts from has an importer outside these four files, or a requirement marker
  in them, the module is not deleted: the pull request says so, with the file and line.

### 2. SUP-04: the security evidence describes what ships

`docs/security-evidence.md` ("Task 07 Security Evidence", validation date 2026-09-25) describes the
retired Sphinx pipeline: "untrusted host spawn count is zero" (line 12), "Staged active document and
referenced inputs only" (line 28), and the "Isolation" section, "an isolated temporary stage" (line
55). Its "Package Supply Chain" section has four empty lines (lines 43-47) and counts packages of
one past `npm ci` run.

Change: the file is rewritten to describe the code at the head the CR starts from:

- the in-process MyST render (no Sphinx process, no staging folder);
- the PlantUML process: off by default, started only in a trusted workspace, under PlantUML's
  `ALLOWLIST` security profile, with the environment and program lookup that the code has at that
  head;
- Restricted Mode as `package.json` declares it (`capabilities.untrustedWorkspaces`, lines 37-47:
  `supported: limited`, its description and its five `restrictedConfigurations`);
- the webview CSP as `createContentSecurityPolicy` (`src/core/security/csp.ts`) builds it at that
  head, and the HTML sanitizer (`src/core/security/html-sanitizer.ts`);
- the package checks: the content check of section 3 and the secret scan of
  `SwRS-MDOKFSTUDIO-TRUST-093`.

Rules for the rewrite:

- Each claim names the test file or the requirement id that proves it. A claim with neither is
  removed, not kept unproven.
- No count or result of one past run (package counts, a validation date of a run): the file states
  what the code does and what proves it.
- It stays consistent with `SECURITY.md` (the "Scope" and "Privacy" sections); where they differ,
  the code at the head decides, and the pull request names the difference.
- `docs/security-evidence.md` does not ship (`.vscodeignore` excludes `docs/*.md`); nothing in the
  package changes.

The file describes the code at the head the CR starts from, not what parts A and B deliver later
(the environment of point 9 and the CSP of point 4 of the source specification): parts A and B
each update `docs/security-evidence.md` for what they change, in their own pull requests (Chief of
Staff, 2026-12-11). This CR does not write their part in advance.

`docs/release-evidence.md:72-73` ends a sentence with "and the source/dependency search recorded
in `security-evidence.md`", which the rewrite removes with the Isolation section. This CR rewords
that sentence (Chief of Staff, 2026-12-11): it no longer points to a search in
`security-evidence.md`; the reference to the focused mapping test's no-preview HTML comparison
stays. No other line of `docs/release-evidence.md` changes.

### 3. SUP-03: the package step fails on an unexpected VSIX entry

Today `.vscodeignore` is a deny list: a new file in the working tree ships unless someone excludes
it, and nothing fails. What exists covers `out/` and a few patterns only:
`SwRS-MDOKFSTUDIO-TRUST-092` is proven by `test/security/builtPackage.test.ts:193` (the packaged
files under `out/` are exactly `out/bundle` without its source maps, and no `.map` ships) and by
`test/security/package-contract.test.ts:409-431` (`assertIgnoreContract`). Neither fails on a new
file outside `out/`, for example a new top-level folder.

Change:

- `scripts/package-extension.mjs` (run by `npm run package`, so by `just package` and
  `just security-scan`) checks, after `vsce package` writes
  `out/reports/package/markdown-okf-schema-studio.vsix` and next to the secret scan
  (`scripts/package_secret_scan.py`, lines 20-27), the entry list of that VSIX against an allowlist
  of path patterns kept in the repository.
- The check is a Python script in `scripts/` (standard library only, run with
  `uv run --no-sync python` as the secret scan is), so the Python test of the evidence can run it on
  a VSIX it builds. Its name and the allowlist file's name are the coder's choice; the allowlist is
  a text file in the repository, one pattern per line, outside the VSIX (`scripts/**` is already
  excluded by `.vscodeignore`).
- The allowlist covers every entry of the VSIX, the zip's own entries included
  (`[Content_Types].xml`, `extension.vsixmanifest`, and the `extension/` tree). It is written from
  the listing of the VSIX that `just package` builds at the head the CR starts from; each pattern is
  as narrow as that listing allows (a folder that ships whole, such as `extension/out/bundle/`, may
  be one pattern).
- An entry that matches no pattern fails the package step with a non-zero exit, and the output names
  each such entry. A VSIX with no unexpected entry prints one line that counts the entries checked.
  The check runs whatever the secret scan's result, and the package step fails if either fails.
- `.vscodeignore` stays a deny list, unchanged by this CR. `test/security/builtPackage.test.ts` and
  `test/security/package-contract.test.ts` stay as they are.
- Later items keep the allowlist current: an item that ships a new file adds its pattern; a
  `.vscodeignore` line that only excludes files needs no allowlist change. The lines CR-595
  (`out/embed/**`), CR-597 (`docs/embed/**`, `examples/**`) and item 544 (`out/copilot-canvas/**`)
  add to `.vscodeignore` are kept; if one of them has landed at the head the CR starts from, the
  allowlist is written from that head's VSIX.

### Requirements, changelog, skill

- A new SwRS (`okfreq new`, scope `trust-security`, derived from `StRS-MDOKFSTUDIO-TRUST-014`, next
  to `SwRS-MDOKFSTUDIO-TRUST-092` and `SwRS-MDOKFSTUDIO-TRUST-093`) says the package step refuses a
  VSIX with an entry on no allowlist pattern, with at least a nominal scenario (every entry matches,
  the package step passes) and a refusal scenario (an extra entry fails it and is named). The new
  script and `scripts/package-extension.mjs` carry its `@implements_req` marker; the Python test
  carries `@tests_req`. `StRS-MDOKFSTUDIO-TRUST-014` lists it under its derived SwRS.
- The deletions of section 1 touch no requirement (no marker at `170f3d3d`).
- `just requirements-update`, then a dated entry in `requirements/tiers/log.md`.
- `CHANGELOG.md` gets a line under "Unreleased" for the VSIX content check.
- No rendered syntax changes: the writing skill is not touched. No new dependency.

## Out of scope

- Sections 1 to 5 and 7 to 11 of the source specification (parts A, B and C:
  `deep-analysis-review`, `bound-preview-sizes`, `narrow-frontmatter-and-watch-work`).
- Any change under `src/` other than the deletion of section 1: the CSP, the PlantUML environment
  and program lookup, and the setting scopes are described as they ship, not changed.
- `.vscodeignore`, `test/security/builtPackage.test.ts`, `test/security/package-contract.test.ts`.
- `SECURITY.md`, and `docs/` other than `docs/security-evidence.md` and the one sentence of
  `docs/release-evidence.md` named in section 2.
- The updates of `docs/security-evidence.md` that parts A and B make for what they change.

## Evidence

Each check fails on `170f3d3d` and passes at the head under test.

1. SUP-04 modules: the four files of section 1 are absent at the head; `just check` (TypeScript,
   import boundaries, unused exports, unit tests) passes.
2. SUP-04 document: a review of `docs/security-evidence.md` at the head finds no claim without a
   named test file or requirement id, each named test file and requirement exists at the head, and
   no mention of Sphinx staging, an isolated stage or a zero spawn count remains. No file under
   `docs/` at the head points to a section or a search of `security-evidence.md` that the file no
   longer has (`docs/release-evidence.md` included).
3. SUP-03 refusal: a Python test in `test/build/`, added to the list of the `justfile` line that runs
   them (`justfile:284`), builds a VSIX in a temporary folder with the entries of the allowlist plus
   one extra entry outside `extension/out/` (a new top-level folder under `extension/`), runs the
   check on it, and asserts a non-zero exit and that the output names the extra entry. A second case
   with only allowed entries passes. On `170f3d3d` the test fails: the check does not exist.
4. SUP-03 on the shipped VSIX: `just package` at the head passes, which runs the check on the VSIX it
   builds from the head itself, and its output shows the content check's line and the secret scan's.
   `just security-scan` at the head passes.
5. The TRUST-092 tests of `test/security/builtPackage.test.ts` and
   `test/security/package-contract.test.ts` pass unchanged (no diff in either file).
6. `just requirements-lint` passes with the new SwRS and its markers.
7. `just preflight` passes (static and security stages on Windows; CI runs the rest).
