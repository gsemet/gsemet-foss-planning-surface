## Summary

A web application can now show and edit one Markdown file with the Studio, text in and changes out, without VS Code. This part delivers the browser host (`src/host-web/`), the public `createStudio(container, options)` API, and three modes (`readonly`, `limited`, `readwrite`) that the session enforces. The VS Code extension behaves as before.

## Deliverables

```mermaid
flowchart LR
  App[Web application] -->|createStudio| API[host-web/index.ts]
  API -->|dynamic import| Web[webStudio + web host]
  Web --> Session[PreviewSession + mode gate]
  Web -->|srcdoc, sandbox=allow-scripts| Frame[Studio page]
  Frame -->|page messages| Gate{mode gate table}
  Gate --> Session
  Web --> Files[application files: read, list, url, find]
  Web --> Worker[shared render worker]
```

| Mode | Edit button | Reading-mode writes (checkbox, comments) | Undo/redo |
| --- | --- | --- | --- |
| `readwrite` | shown | yes | yes |
| `limited` | absent | yes | yes |
| `readonly` | absent | no (refused by the session) | none |

- `createStudio` with `setText`, `setTheme`, `setMode`, `refresh`, `dispose`; `onChange` after every change the Studio makes, `onOpen` for followed links, key hand-back as a synthetic `keydown`.
- A web document store with undo and redo, a root-confined files adapter, preferences in `localStorage` with a memory fallback, in-page notices, confirmations and file picker.
- One page-message gate table classifies every page-to-host message by mode; a unit test fails on an unclassified type.
- One render worker shared by every instance of the window.
- Chromium tests over `http://127.0.0.1` and a new use case, "Embed the Studio in a web application".

## Changes

- `src/session/`: mode edit policy, gate table, instance-targeted flush, `setMode` that writes typed text first.
- `src/core/protocol/` and `src/page/`: new messages with validators, mode in the boot context, refused controls shown unavailable.
- `src/host-web/`: the web host, `webStudio.ts`, thin `index.ts`.
- `scripts/web-host-bundle.mjs`, `bundle:web-host`, browser check, test lists, visual scope paths.
- `.dependency-cruiser.cjs` and `CONTRIBUTING.md`: the new layer. The build alias `@studio/embed-page-assets` is declared as resolvable in the hygiene rule `not-to-unresolvable`; no layer exception is added.
- Requirements: a new StRS, new SwRS, the bench exception for the Chromium acceptance, glossary terms.

## Impacts

No visual change in VS Code. In a web application: the Edit button is absent in `limited` and `readonly`.

## Blast radius

Grade: 2. Shared session and protocol code changes; the VS Code host always sets `readwrite` and its page gets no new control. Revert is possible but the protocol additions need checks.

## Known gaps

- Only Chromium is proven; Firefox and Safari are not claimed.
- The Chromium host tests skip with a message in `just check` and `just preflight` when `out/embed/host/` is not built; they run in the `visual` jobs.
- The image-drawing entry is not marked unavailable in `readonly`; the session refuses its writes.
- **UNVERIFIED:** the integration, acceptance, perf and stress jobs did not run on this head (skipped in the pull request CI, not run locally on Windows).

<details>
<summary>Details</summary>

## Human decisions

Three modes replace a read-only flag; `.comments.json` threads are not shown; a mode change or `dispose` during an edit writes the typed text first and rejects if the page does not answer; `setText` clears the undo history; the API is experimental; preferences are kept in the host page's `localStorage`; Ctrl/Cmd+S writes the open block then hands the key back.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: new StRS and SwRS, markers in code and tests, `just requirements-update` run
- [x] Changelog: no user-facing line; the feature is announced by the package part
- [x] Local gates at `c9d7510`: `just check` passed after the rebase; at the pre-rebase head `f959e14c`: `just requirements-lint`, the Chromium tests (10 new ones), and the static and security stages of `just preflight`
- [x] Review: approved at `c9d7510` (carried from `f959e14`)
- [x] Verified at `c9d7510`
- [x] CI green at `c9d7510`

</details>

## Internal references

CR-596, part 3 of 4 of the embeddable Studio stack.
