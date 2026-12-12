## Summary

Two costs of editing a document in the preview, both paid on every keystroke burst or file event and invisible to the user:

- one edit analysed the frontmatter of the same text twice without links (the render, then the 300 ms refresh) and resolved every link again after each edit, even when no link-bearing value had changed;
- each preview watched `**/*` under its resource root (the workspace folder, or the home folder for a document that sits there), so a checkout or a build sent every file event through the preview, which invalidated the shared render and resolved the real path of the file before deciding it did not care.

This change analyses the frontmatter once per document revision, resolves the links again only when what they depend on changed, and makes a preview watch only the folders its render depends on. What the preview shows does not change.

## Deliverables

One edit, before and after (analyses of the frontmatter of the same text):

| | before | after |
| --- | --- | --- |
| analyses without links per edit | 2 (render and refresh) | 1 |
| link resolutions after an edit of the body only | 1 | 0 |
| link resolutions after an edit of a link-bearing value | 1 | 1 |
| recursive `**/*` watch per preview | 1 | 0 |
| event on a file nothing depends on | invalidates the shared render, one `realpath`, then dropped | dropped before any of them |

```mermaid
flowchart LR
  R[render] --> C{analysis kept for\ndocument, revision, settings?}
  F[300 ms refresh] --> C
  C -- no --> A[analyse once, without links]
  C -- yes --> K[reuse]
  A --> L{link-bearing values\nor settings changed?}
  K --> L
  L -- yes --> E[resolve the links]
  L -- no --> P[reuse the previous resolution]
```

The watch of a preview is one non-recursive `*` pattern per folder, shared between previews, rebuilt after each render shows:

```ts
// src/session/dependencyWatch.ts (sketch)
folders = foldersOf(activeDocument, lastGoodStage.dependencies,
                    linkedTargets, plantUmlIncludes);
for (const folder of folders) sharedWatchers.acquire(folder, "*", handlers);
// a path outside the set is dropped before invalidate() and realpath
```

## Blast radius

Grade: 2

The cache and the narrower watch sit on the path of every render and every file event, and the edit lock fix on the path of every block edit, so a missing folder in the watched set would silently lose a refresh. The set is exactly what `concerns` answered before (the shown file, the stage dependencies, the linked targets, the PlantUML includes), the main sources (shown file, include, linked target, PlantUML include) have a test, and the frontmatter cache is forced fresh by every event that can change a result without a text edit. A `git revert` restores the previous behaviour.

## Autonomous decisions

- The watched set keeps today's behaviour: a plain local image and an `{include}` that is missing are not render dependencies today, so a change to such an image or the later creation of such an include does not refresh the preview before this change either. They are not added, which would have widened the change into the renderer.
- A linked target created or deleted with no event on a watched file or folder (the host reports nothing) stays as shown until a link-bearing edit, a save, an explicit refresh or a file-name index event. It is specified as a known issue.
- A schema file has no watcher (none existed before): a schema change is picked up by the explicit refresh, which forces a fresh link resolution.

## Known gaps

- A changed image, a missing image and a missing include created later never refreshed the preview, and still do not: they are not render dependencies, and this change does not add them.
- On a host that preloads the schema (web, memory), a change to a schema file can show one revision late, because the render reuses the analysis the refresh made just before.
- No test covers the preview following another document, nor the render-then-refresh order of the analysis, nor toctree targets and missing diagram candidates on their own; the watched set includes them.
- A linked target created or deleted with no host event on a watched path is shown late, as described above.

<details>
<summary>Details</summary>

## Changes

- `src/session/features/frontmatter.ts`, `src/session/features/rendering.ts`, `src/session/features/links.ts`, `src/session/features/plantUml.ts`: the analysis without links is kept per document, revision and settings and used by both the render and the refresh; the link resolution is kept in the preview state and reused unless the link signature (`frontmatterLinkSignature`, `src/core/frontmatter/fileLinks.ts`) or the settings changed. A linked-target change, a save, a file-name index change, a click's link analysis and an explicit refresh force a fresh resolution.
- `src/session/dependencyWatch.ts` (new), `src/session/sessionFactory.ts`, `src/session/hostEvents.ts`, `src/session/previewManager.ts`, `src/session/previewSession.ts`: the `**/*` watch is replaced by one `*` watch per folder of the last good render's dependencies, the linked targets and the PlantUML includes, through the existing shared watchers; a host with `watch: false` creates none; an event outside the set is dropped before `invalidate()` and `realpath`.
- `src/core/render/buildQueue.ts`, `src/core/render/plantUmlIncludes.ts`: expose the dependency list and the include paths the set is built from.
- `src/session/sharedWatchers.ts`: the comment on the linked-target watches no longer says they ride on a recursive workspace watcher.
- Requirements: LIFE-044, LIFE-143, DIAG-053, FMSCHEMA-043, FMSCHEMA-063, FMSCHEMA-073 and BLOCK-191 reworded, a new LIFE-218, markers moved with the code, an entry in the requirements log.
- `src/core/state/editLock.ts`, `src/session/features/blockEdits.ts`: with links now shown resolved at once, the preview-editing step's wait returned before the page's first ready report, and that report released the edit lock just taken, so the next document change rendered once more; the report of a page that is not yet ready no longer releases a lock opened after the render it answers (`editLockReadyRace.test.ts`).
- `src/session/features/frontmatter.ts`: the analysis key also carries the bundle root, the project root and where each setting came from, so a change of a link root cannot serve a stale analysis (`frontmatterOnce.test.ts`).
- Tests: `frontmatterOnce.test.ts`, `dependencyWatch.test.ts` (new, with a fake watcher) and `editLockReadyRace.test.ts` (new), a case added to `editLock.test.ts`, and the existing tests that named `**/*` or called the changed functions.

## Impacts

No visual change: the properties table and the preview are the same. Fewer analyses per edit, and no work at all for the file events of a checkout or a build outside the document's dependencies.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` pass on the round-4 tree (coder's run, `work/coder/r4.md`), committed unchanged as `29a10d1`; before that at `55b0cad` (17 steps)
- [x] Evidence: before at `500e902`, after at `fc42656` (carried) and `29a10d1`: the new session tests fail on the base and pass at the head
- [x] Review: approved at `b3a0ed6`, committed as `29a10d1`
- [x] Verified at `29a10d1`
- [x] CI green at `29a10d1`: pull request checks; the heavy run (integration, acceptance) was green at `55b0cad` before the rebase on CR-605

</details>

## Internal references

CR-607, part C of the deep analysis review (PERF-14 and PERF-16).
