# Consecutive annotations can orphan an existing thread and block all its actions

Creating a second annotation can append its start marker directly to the closing delimiter of
the first thread's hidden HTML comment. The reader then treats the first thread as invalid:
it moves to **Orphaned comments**, and reply, resolve and delete are all refused.

**Priority: P1.** A normal annotation action can make an existing conversation unusable without
manual source intervention. The messages remain in the Markdown in the confirmed reproduction;
message loss has not been demonstrated.

## Observed failure

Reported while testing the Markdown Studio canvas in GitHub Copilot App on 2026-12-21.
The first thread was valid after annotating a checklist, editing the text and adding a reply.
Creating a second annotation on a following blockquote broke the first thread, before any
edit or reply to the second thread.

The UI reports:

- **Orphaned comments**
- **the thread block is not valid**
- **Fix the thread block in the Markdown source first**

The final message blocks replying, resolving and deleting the affected thread. The user cannot
recover through those ordinary actions.

The decisive source change is the missing separator between the previous thread block's
closing delimiter and the new thread's start marker:

```html
</comment>
--><!-- COMMENT:t_db06f73c:start -->
```

In the observed document, the first thread's start and end markers remained unique and ordered,
and its messages remained readable in the source. This is not evidence that the author manually
damaged the thread.

## Reproduction

Use a disposable document, not the user's real test document:

```markdown
# Review

- [ ] Check this item

> Quoted words here.

Last paragraph.
```

1. Annotate `Check` in the checklist item.
2. Change `this item` to `this updated item`, then reply to the first thread.
3. Annotate `Quoted` in the following blockquote.
4. Inspect the first thread in the comments panel and the source boundary before the new marker.
5. Try replying to, resolving or deleting the first thread.

On the defective implementation, the new marker can touch the first thread block's `-->`,
and that previously valid thread becomes invalid. A core regression reproduces this boundary
deterministically. It also exercises resolving the first thread before creating later threads,
three consecutive annotations, and both LF and CRLF line endings.

**Expected:** creating an annotation preserves the validity, messages, resolution state and
identity of every existing thread. All previously available actions remain available.

## Confirmed cause

The defect spans insertion and source recognition:

1. `src/core/comments/inFilePlacement.ts`: `inlinePlaces()` can choose the previous nonblank
   line for the new start marker. That line can be the closing `-->` of an existing thread block.
2. The insertion check accepted the candidate because the new thread was valid and the total
   thread count was unchanged apart from the addition. It did not establish that the previously
   valid threads remained valid.
3. MyST groups adjacent HTML comments into one HTML node.
   `src/core/comments/inFileSource.ts` previously recognized a top-level thread comment only
   when it occupied its HTML node alone. After concatenation, the first block loses that status.
4. `src/core/comments/inFileThreads.ts` consequently marks that thread invalid. The comments
   controller's action guard then refuses edits, including deletion.

The action guard is protecting source data as designed. Removing that guard or permitting
arbitrary deletion of invalid blocks would not fix the insertion defect safely.

## Required outcome and acceptance criteria

- Consecutive creation on the checklist, blockquote and paragraph never concatenates a new
  start marker with an existing thread block. Cover LF and CRLF.
- Creating or relocating a thread preserves every other thread's source block, messages,
  IDs, ordering, marker bodies and orphan reason. Existing malformed, duplicate or already
  orphaned blocks must not be silently rewritten, removed or newly damaged.
- Text edits, replies and resolution before the next creation do not invalidate earlier threads.
- Deleting the created threads restores the document with the user's intentional text edit
  retained, without accumulating separator whitespace or changing rendered content.
- Documents already affected by the exact adjacent-comments case can regain normal reply,
  resolve and delete actions without losing messages or requiring a source rewrite merely
  to read the document.
- Recovery remains conservative: malformed payloads, duplicate thread IDs, missing or
  misordered markers, nested HTML comments, visible prose mixed into the HTML node, HTML
  wrappers, and quote/list-contained blocks must not become editable through relaxed guards.
- Verify the fixed behavior in an actual Studio canvas or extension window before describing
  the user-facing issue as resolved.

The relevant product contracts are `SwRS-MDOKFSTUDIO-REVIEW-045` and
`SwRS-MDOKFSTUDIO-REVIEW-046`.

## Experimental correction already available, not delivered

An uncommitted implementation exists on branch
`az02065-irn77543-corriger-les-fils-orphelins` in the isolated diagnostic worktree of
`gsemet/markdown-okf-schema-studio`. Development was stopped at the user's request.
There is no implementation commit, pull request, release or installation of that correction.
The real test document and the other session's worktree were not modified.

The candidate correction:

- rejects inline placement touching an existing thread block and uses the existing block-marker
  fallback instead;
- verifies preservation of all other threads before accepting an insertion;
- recognizes actual individual HTML comment openings within a top-level comments-only HTML node,
  restoring recognition of the affected format without rewriting source on read.

Recovery must distinguish actual adjacent HTML comments from marker-like text nested inside
another HTML comment. The candidate specifically retains that boundary.

The candidate touches these source and regression files:

- `src/core/comments/inFilePlacement.ts`
- `src/core/comments/inFileSource.ts`
- `src/core/comments/inFileThreads.ts`
- `test/core/comments/inFilePlacement.test.ts`
- `test/core/comments/inFileThreads.test.ts`
- `test/session/documentComments.requirements.test.ts`

Associated edits update REVIEW-045, REVIEW-046, `requirements/tiers/log.md`,
`docs/user/review-comments.md` and the writing skill's `references/examples.md`.
Review the candidate against the current base before reusing it; its existence is not approval
or evidence that it has shipped.

## Evidence and validation limits

Before the implementation, two new regressions failed: consecutive insertion produced the exact
concatenation, and editing the affected first thread was refused. After the candidate correction:

| Check already performed | Result |
| --- | --- |
| `fnm exec -- npm run compile` | Passed |
| Focused comments, rendering and session suite below | 266 tests: 265 passed, 0 failed, 1 existing TODO |
| `just requirements-update` | Passed |
| Requirements prose and link validation | Passed with existing warnings |
| Full `just preflight` attempt | Not passed; interrupted after failures |
| Real Studio canvas or installed-extension verification | Not performed |

Focused command:

```sh
fnm exec -- node scripts/node-test.mjs orphan-comments \
  'out/test/core/comments/*.test.js' \
  out/test/core/render/commentMarkers.test.js \
  out/test/core/render/writingSkill.test.js \
  out/test/session/documentComments.requirements.test.js \
  out/test/session/commentRepairOnSave.test.js
```

The existing TODO is the placement character-cost comparison for 250 versus 1,000 blocks;
it is not a passing performance assertion.

The broad preflight attempt needed the existing `setsid` binary added to `PATH`, then stalled
in a Chromium child for more than 16 minutes. After stopping that owned child, static results
reported 13 unit failures; the security stage passed. Four CFM browser failures explicitly
reported that `out/embed/host/` was not built. A visual scenario also failed:
`rendering-core/v27-release-1-3-showcase-cream-1200`.

No baseline comparison established that all broad-suite failures were pre-existing.
The remaining preflight stages were not completed. The focused result therefore does not meet
the repository's full completion gate and must not be presented as a fully validated delivery.

## Scope boundaries

This item covers safe annotation insertion, preservation of existing conversations and conservative
recognition of documents already affected by this specific format. It does not authorize removing
safety guards, silently deleting data, changing the user's real document, publishing the candidate,
or resuming implementation. The separate question about notification richness is out of scope.
