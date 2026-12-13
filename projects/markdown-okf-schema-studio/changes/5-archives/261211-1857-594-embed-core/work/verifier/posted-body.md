## Summary

The preview engine could only run inside VS Code and Node: its core and its session logic used Node modules and globals, and they read schema files synchronously from a disk. This change makes both layers build for a browser and lets a host answer files asynchronously, as a web application reading a remote server would. It is the first step towards showing the preview in a web application; nothing changes for VS Code users.

## Deliverables

A browser build of the core, the session and a render web worker, checked by `just check` (new step `check-browser`) so it cannot regress. The worker is built and tested; nothing ships it yet.

```mermaid
flowchart LR
  vs[VS Code host] -->|Node files, schema files, Node worker| session
  web[Browser host, later] -->|async FileSystem| session
  session -->|no schemaFiles| preload[schema preload]
  web -->|endpoint renderer| worker[render web worker]
  worker -->|file requests| web
  session --> core
  worker --> core
```

What a host without a disk can leave out or must give:

| Port | Change |
| --- | --- |
| `HostServices.schemaFiles` | optional: without it the session preloads the schema folder from `FileSystem` |
| `FileSystem` | optional `homeFolder` and `caseInsensitivePaths`, used to refuse broad folders in Restricted Mode |
| `ProcessRunner` | new `environment` and `platform` |
| `HostPaths` | unchanged, still synchronous |

## Changes

- A path module written in the repository replaces `node:path` in the browser build only.
- KaTeX and the code highlighter are loaded through one module with a browser variant; the extension still loads them lazily.
- `process`, `Buffer` and `NodeJS` types leave the core and session layers.
- New schema preload (`preloadedSchemaFiles.ts`). A `$ref` that points outside the schema folder is still refused, and that file is never read.
- New worker protocol, endpoint renderer and browser worker entry. The Node render worker is unchanged.
- New `scripts/tsconfig.browser.json`, `scripts/check-browser-build.mjs` and `just check-browser`.

## Impacts

No visual change: no setting, message, command or rendering changes for VS Code users. The packaged extension holds the same 263 file names as before. For contributors, `just check` has one more step.

## Blast radius

Several features share the code that moved (rendering, schema validation, the Restricted Mode folder check, PlantUML, links, image paste, HTML export). A revert is a plain `git revert`, but later browser work would depend on these ports.

Grade: 2

## Test plan

- [x] New or changed tests (they fail on the previous code, at `7737053`)
- [x] Requirements: markers moved with the code, one scenario updated for the new `check` step, `just requirements-update`
- [x] Changelog: No user-facing change
- [x] Local gates at `7737053`: `just preflight` passed (on Windows, its static and security stages); the packaged extension holds the same 263 file names as before
- [x] Review: approved at `7737053` (code approved before a rebase on `main`, whose conflict resolution was reviewed)
- [x] CI green at `7737053`

## Autonomous decisions

- The browser type-check configuration is `scripts/tsconfig.browser.json` and the bundles are written under `.artifacts/browser-build/`, not at the repository root and under `out/`. The first locations would have put those files in the packaged extension, and the packaging ignore list was not to change.
- The browser variant of the lazy-loading module is chosen by a module suffix, because a path alias does not apply to a relative import.

## Known gaps

- Firefox and Safari are not covered: the browser test runs in Chromium only.
- Nothing ships the browser worker yet.
- The tests that need a real VS Code window do not run on a pull request; they run after the merge.
- When a host gives no modification time, a schema changed without changing its size shows only at the next explicit refresh.
- An explicit refresh forgets every preloaded schema, so another open preview has none until its next render.
- A schema folder nested in another, whose `$ref` names a file of the outer one, can leave that file unreadable until a document of the outer folder is rendered again.

## Internal references

CR-594 `embed-core`, part 1 of 4 of the embeddable Studio, rebased on main after CR-593 and CR-608. The later parts must use `scripts/tsconfig.browser.json` and `.artifacts/browser-build/`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

