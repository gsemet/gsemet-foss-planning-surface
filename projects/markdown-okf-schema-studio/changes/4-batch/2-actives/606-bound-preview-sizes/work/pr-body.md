## Summary

The preview read and wrote some things without a size bound, and one tooltip leaked a disk path. This bounds them: a schema `pattern` can no longer stall the extension host, a linked file is read only up to 64 KiB, the page cannot post an oversized edit, the page runs only nonce-bearing scripts, and link tooltips show a relative path.

## Deliverables

- **Schema `pattern`.** A static guard (Ajv `code.regExp` hook, no new dependency) refuses patterns with a repeated group holding a quantifier, repeated overlapping alternatives, a backreference, or over 1024 characters; a value over 2048 characters is not matched. The field gets a warning "Pattern … was not checked" and the rest of the frontmatter is still validated. Measured before: `^(a+)+$` on 30 `a` then `!` took 3.9 s, 32 took 38 s. It is a heuristic: a polynomial pattern such as `.*.*.*x` still runs, on at most 2048 characters.
- **Linked files.** Link enrichment and the marker line read at most 64 KiB through a new `readFilePrefix` port operation. A frontmatter block that does not end inside the cap shows "Fields unavailable" naming the cap. On the VS Code host the prefix goes through Node `fs`; on a virtual file system the cap bounds the decode but maybe not the read.
- **Edit messages.** `editedText` and `originalText` are limited to 1 MiB, `fieldName` (and `newFieldName`) to 1024 characters, as shared constants of `src/core/protocol/editLimits.ts`. The host refuses a message over a bound; the editors show "This edit is too big to save from the preview" and stay open with the text. List-item and table-row drags over the cap post nothing and show no message.
- **Page CSP.** `script-src` holds only the nonce (no host source, no `'strict-dynamic'`: a Chromium test with code-split Mermaid diagrams shows dynamic imports load). The unused `allowExternalScripts` option is removed.
- **Tooltips.** Markdown link hints show the path relative to the navigation root, as frontmatter links already do.

## Blast radius

Grade 2 of the repository's blast-radius scale. Touches the file port (every host implementation), the page CSP and the page message validator. Revert is possible with a plain `git revert`.

## Autonomous decisions

- Static refusal of risky patterns rather than a worker, because the validator is synchronous and shared with the browser and embeddable builds.
- The marker-line read of linked files is capped too.
- `newFieldName` is bounded like `fieldName`; `fieldValue` is left unbounded.

## Known gaps

- A polynomial-time pattern is not refused and runs on up to 2048 characters.
- On virtual file systems the 64 KiB cap bounds the decode, not necessarily the read.
- The `workspace.fs` fallback of the VS Code prefix read is not unit tested (the harness has no `vscode`).
- A value over 2048 characters skips every schema pattern, safe ones included, and gets the "not checked" warning.
- The guard also refuses some safe shapes such as `^([a-z]+-)*[a-z]+$`; this only gives the warning. A schema author can rewrite the pattern without a repeated group.
- List-item and table-row drags over the cap show no message.

## Test plan

- [x] New or changed tests (they fail on the previous code): on the base, `^(a+)+$` validation took 53 s, at the head 51 ms (`669fc86`..`c2ea191`, code unchanged since `c58ccbf`)
- [x] Requirements: SwRS FMSCHEMA-093 and BLOCK-291 added; FMSCHEMA-084, FMSCHEMA-067, TRUST-012, TOOLBAR-079, TOOLBAR-085 updated; `just requirements-update`
- [x] Changelog: one line under `## Unreleased`
- [x] Local gates: `just check` (17 steps) before the rebase onto the merged base (carried), pass
- [x] Review: approved at `c58ccbf` (carried from `f117d09`), committed as `669fc86`; the changelog line approved, committed as `c2ea191`
- [x] CI green: `gh pr checks 698` all pass at `c2ea191`; heavy run at `c58ccbf` (same code) success
