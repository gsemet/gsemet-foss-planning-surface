# Analyse the frontmatter once per edit and watch only what a render reads

## Goal

Part C of the deep analysis review (`2-backlog/P2/deep-analysis-review`), split on the user's word
on 2026-12-11 (`02-answers.md`): performance, points PERF-14 and PERF-16, sections 7 and 8 of the
source specification `2-backlog/P2/deep-analysis-review/03-change-spec.md`. That specification was
critiqued; this one takes its two sections and does not widen them.

For the user:

- one edit no longer analyses the frontmatter of the same text several times;
- a preview no longer watches a whole folder tree (the workspace folder, or the home folder for a
  document that sits there), so a checkout or a build no longer sends every file event through the
  preview.

What the preview shows does not change.

## Order and adaptation

- The CR runs after the performance rework group (the inbox items
  `make-a-source-editor-keystroke-cheap-on-`, `measure-only-the-blocks-near-the-viewpor`,
  `save-a-comment-without-rendering-the-who`, `stop-reloading-a-large-page-in-full-afte`, and the
  P1 backlog item `edit-mode-restyle-after-a-live-update`), as `02-answers.md` says.
- The line numbers below are those of `origin/main` at `170f3d3d`; the coder finds each place again
  at the head the CR starts from. A point the rework has already closed at that head is said so in
  the pull request, with the file and line that close it, and gets no change.
- CR-596 (the embeddable Studio, batch-14) brings a web host whose capabilities say `watch: false`.
  This CR adapts: a host with `watch: false` creates no dependency watch.
- Backlog item 544 (the Copilot App canvas) brings a canvas host whose `watcher.watch(base, pattern)`
  is a recursive `fs.watch`. It is not ordered against this CR: if 544 lands first, this CR's
  per-folder non-recursive patterns go through 544's watcher like any other; if it lands second,
  544 adapts.

## What changes

### 1. PERF-14: one frontmatter analysis per edit

Today one edit analyses the frontmatter of the same text several times:

- the render: `analyzeFrontmatter` with `inspectLinks: false` in `src/session/features/rendering.ts:239`;
- the frontmatter refresh 300 ms later: `refresh` (`src/session/features/frontmatter.ts:291`) calls
  `analyze` (defined at line 98) on the same text at line 309;
- then the link enrichment, scheduled by that refresh (line 316): `analyzeWithLinks` (defined at
  line 111, called at line 256), which analyses the whole frontmatter again and resolves every link;
- and a link click: `analyzeLink` (defined at line 125, called from
  `src/session/features/links.ts:129`).

Change:

- One document revision is analysed without links at most once, whatever asks for it (the render
  or the refresh): the result is kept per document revision and settings, and reused.
- The links are resolved at most once per revision, and only when the link-bearing values (the
  `x-okf-link` fields) or the settings that resolve them differ from the previous resolution;
  otherwise the previous results are reused.
- A click on a link may still resolve that one link (`analyzeLink`).
- What the properties table shows is unchanged.

The analysis of an edit candidate (`analyze` on `plan.candidateSource`, `frontmatter.ts:463`) is a
different text, not the revision, and is not counted by this rule.

SwRS: `SwRS-MDOKFSTUDIO-FMSCHEMA-043` (marker at `frontmatter.ts:284`) and the SwRS of the link
enrichment.

### 2. PERF-16: no recursive watcher on the resource root

Today each preview watches `**/*` under its resource root
(`manager.sharedWatchers.acquire(resourceRoot, "**/*", …)`, `src/session/sessionFactory.ts:159`):
the workspace folder, or, for a file outside every workspace folder, the document's folder (the
home folder when the document sits there). Every event of a checkout or a build reaches
`refreshReferencedPath` (`src/session/hostEvents.ts:98`), which calls
`sharedRenders.invalidate()` and resolves the canonical path (`canonicalPath`) of the file before
`concerns` (line 152) decides whether the preview cares.

Change: a preview watches only what its render depends on: the active document, its includes, its
local images and the other files of the stage's dependencies (what `session.queue.dependsOn`,
`src/core/render/buildQueue.ts:151`, knows), with one non-recursive pattern per folder, rebuilt
when the dependencies change. A host with `watch: false` creates no such watch. The existing
behaviours stay:

- a deleted active document shows the missing-source state, a recreated one recovers;
- a changed include or image refreshes the preview;
- an include or image that is missing refreshes the preview once it is created (its folder is
  watched even while the file does not exist);
- a changed PlantUML include tells the page to read its diagrams' files again
  (`SwRS-MDOKFSTUDIO-DIAG-053`, `session.plantUml.includeWatch`, `hostEvents.ts:131-135`), so the
  PlantUML includes are part of the watched set;
- the preview-wide watch backs up the per-target watches of the frontmatter links, which arm
  asynchronously (`watchesLinkedTarget` then `scheduleLinkEnrichment`, `hostEvents.ts:127-130`):
  the linked targets are part of the watched set;
- an event on a watched file still calls `sharedRenders.invalidate()` (`hostEvents.ts:103`), so a
  finished render of the same revision that read that file is not reused.

The linked-target watches of the frontmatter (`SharedLinkedTargetWatches.acquire`,
`src/session/sharedWatchers.ts:142`) are unchanged. Their comment at lines 166-167 says the host's
watcher of a path inside a workspace folder "rides on the shared recursive workspace watcher"; it
is reworded if it no longer holds once the preview's own watch is not recursive, and the direct
`fs.watch` of the target folder stays.

SwRS: the SwRS that the code at `sessionFactory.ts:159` and `hostEvents.ts:98` implements
(`SwRS-MDOKFSTUDIO-LIFE-044`, whose text says "below the preview's root", and the others the coder
finds), plus a new one with `okfreq new` if none says "no recursive watch".

### Across the points

- Every behaviour change updates or creates its SwRS, moves the markers with the code, and ends with
  `just requirements-update` and a dated entry in `requirements/tiers/log.md`.
- `CHANGELOG.md` gets a line under "Unreleased" for the two performance changes.
- No rendered syntax changes: the writing skill is not touched.
- No new dependency.

## Out of scope

- The other ten points of the source specification: parts A (`deep-analysis-review`, settings and
  process), B (`bound-preview-sizes`) and D (`fix-security-docs-and-package-check`).
- Every other finding of the review: fixed, obsolete or covered by the performance rework (the
  source `02-answers.md`).
- The linked-target watches of the frontmatter, beyond the comment named in point 2.
- The watches of comment sidecars and incoming changes (`comments.ts`, `incomingChanges.ts`) and the
  `conf.py` watch of the activation.

## Evidence

Each check fails on `170f3d3d` and passes at the head under test.

1. PERF-14: a session test counts analyses with a spy: one edit, then the refresh, gives one
   analysis without links and one link resolution; a second edit that changes no link-bearing value
   gives no new link resolution; the properties table shown is the same as before.
2. PERF-16: a session test with the memory host (`src/host-memory`) asserts that no watch is created
   with a recursive pattern, that an event on a file outside the dependencies triggers no refresh
   and no `realpath`, and that these cases still behave as today: the deleted and recreated active
   document; a changed include and a changed image; a missing include and a missing image refreshed
   once created; a changed PlantUML include notifies the page (DIAG-053); a change of a linked
   target before its own watch arms schedules the link enrichment; an event on a watched file calls
   `sharedRenders.invalidate()`. With a host of `watch: false`, no watch is created.
3. `just preflight` passes (static and security stages on Windows; CI runs the rest, including the
   integration, acceptance and visual jobs with `gh workflow run ci.yml --ref <branch> -f heavy=true`
   on the branch, since the real VS Code jobs exercise the file watches).

## Questions for the Chief of Staff

None. The source answers settle what these two sections need; the split leaves no open point.
