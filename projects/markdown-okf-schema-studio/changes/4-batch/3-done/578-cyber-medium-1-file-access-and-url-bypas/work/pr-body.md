## Summary

A document opened in the Studio must not read a file it should not reach, or put live markup or a script URL into a page. This change closes a set of such gaps found by a security review: a `$` in a status message copying the page, disguised `javascript:` URLs in the HTML export, gaps in the PlantUML JAR include check, the JAR running without restricted reads for a file outside a workspace folder, and schema `$ref` references leaving the schema folder.

## Deliverables

Replay of the page-splice vectors through the shipped pipeline (parse5 8.1.1 from the lock file), parent and head alike: the 6 vectors of the spec (a `<meta>` content holding `</head>`, `<body>` or `</body>` plus `<img>`; a head comment holding `</head>` or `<body>`; a trailing comment holding `</body>`) and 5 more (attribute values and inline or multi-line comments) give no `<img>` element, one accessibility style last in the head, the toolbar first in the body and the runtime scripts last in the body. None reaches the page, so the four splices are unchanged and guarded by page-build tests that also pass on the previous code.

```mermaid
flowchart LR
  D[PlantUML JAR diagram] --> C{include check}
  C -->|escaping, uncheckable or restricted| R[refused, no process]
  C -->|inside the allowed folder| J[JAR process]
```

## Changes

- `setPreviewStatus` slices at the end of the body start tag, so `$'`, `` $` `` and `$&` in a diagnostic stay text. The other `replace` calls of `src/core/preview/` and `src/session/` were audited: only `reuseNonce` was changed, to a callback; the rest already use constants, callbacks or an empty string.
- HTML export: `isScriptUrl` ignores tab, LF, CR and leading control characters before testing the scheme; SMIL `to`, `from`, `by` and each `values` item are checked.
- PlantUML include check: block comments, line continuations, a lone CR, names cut at the last `!`, `#` in names, object-like `!define` macros across the include tree, `%load_json`, `!theme … from` and `<img:…>`. A `!define` with parameters, a `!definelong` or a redefined word used in an include is refused as computed.
- Limits fail closed: depth 8 or more, a 65th file, a file over 5 MiB or unreadable, or more than 8 MiB of included text scanned (a file read again counts again), refuse the diagram.
- Restricted reads reach the JAR: built-in engine include rules, relative JAR and executable paths refused, and a bare `java` or `plantuml` on Windows is looked up on the absolute `PATH` entries only. A probe on Node 24 showed that a shell-less spawn does not search the working folder, so this is a hardening, not a reproduced bypass. The JAR semantics the checks follow (the include name cut at the last "!", block comments, line continuations, a lone CR, !define and !definelong, %load_json, !theme from, <img:>) are those of the security report; none has been run against a real PlantUML JAR yet (no Java runtime was available to the Verifier).
- Schema `$ref`: absolute paths and references whose real path leaves the schema folder are refused (new `realpath` on the `SchemaFiles` port), shown as one warning row, also from the cache.
- Requirements: TRUST-011 S3, LIFE-059 S7, TOOLBAR-136 S4, DIAG-084 S9 to S11, DIAG-088 note, FMSCHEMA-023 S11; the known issue removed from FMSCHEMA-023 and -024.

## Impacts

No visual change for ordinary documents. Refusals a user can meet: an include using a `!define` with parameters, a `!definelong` or a redefined word; a JAR diagram whose includes cannot all be checked; for a file outside a workspace folder, a relative JAR or executable path and an include in a dot-folder or in the home folder; a bare java or plantuml found only in the document's folder on Windows (not started today by a shell-less spawn: a hardening); a schema reference leaving the schema folder.

## Blast radius

Grade: 2. Shared export, status, PlantUML and schema-resolution code; a revert restores the previous behaviour.

## Test plan

- [x] New or changed tests (they fail on the previous code, except the page-build guards for the splices, which pass there)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` (15 steps) and `just preflight` (static and security stages) passed locally before the rebase onto the latest main; CI static, static-windows and security pass at fcdbd9c
- [x] Review
- [x] CI green

## Known gaps

- The PlantUML constructs of the include check are taken from the security report and none is yet confirmed against a real JAR.
- A `.cmd` or `.bat` shim of `plantuml` on the `PATH` is not found under restricted reads on Windows.

## Internal references

CR-578, batch-13.
