## Summary

On a large document, applying a block commit or a source-editor keystroke can take the page more than 2 s. The host used to give up after 2 s and assign the whole page document again, so the reader waited for a second full load and an open block editor was destroyed. The page now confirms that it received an update, and a page that confirmed and is still working is no longer reloaded for being slow.

## Deliverables

- The page posts `previewContentPatchReceived` before it applies an update, and `previewContentPatchFailed` if applying it throws.
- The 2 s wait now covers only the delivery of an update. Once the page confirmed receipt, a 30 s guard runs instead, from the receipt; the full page is loaded again only when the page never confirmed, refused or failed the update, or confirmed it and reported neither ready nor failure within 30 s.
- Chains of updates follow the same rules: no 2 s wait runs while the page is inside an acknowledged update.
- `just perf-campaign` reports the number of full page assignments per journey, the receipt timings per update, and has a `--no-quiet-wait` option (off by default) that issues each edit as soon as the previous one has shown.
- Before and after, `just perf-campaign --no-quiet-wait` on the 2 MB mixed document (3 launches per journey, each edit issued as soon as the previous one had shown). Before: the base plus the measuring part only, at `2e9abc3`. After: the head, `e31303a`.

  | | before | after (`e31303a`) |
  |---|---|---|
  | block commit journey | failed in 3 of 3 launches (`probe: condition not met`) | completed in 3 of 3 launches |
  | full page reloads, block commit | not recorded (journey failed) | 0, 0, 0 |
  | full page reloads, source keystroke | 0, 0, 0 | 0, 0, 0 |
  | block commit to re-rendered (median / p95) | no sample | 5183 / 6718 ms |
  | source keystroke to preview (median / p95) | 3876 / 4140 ms | 2836 / 3024 ms |
  | receipt before ready | not recorded | 33 of 33 updates; the 30 s guard never fired |

  The largest delay from post to receipt was 87 ms; no update was delivered in more than 2000 ms. The 500 ms and 100 ms limits of these journeys are still exceeded: the cost of the update itself is outside this change.

## Blast radius

Grade: 2. The change is in the page and host update path shared by VS Code and the web host. Reverting restores the 2 s reload; the two new messages are ignored by an older page or host.

## Known gaps

- The block commit and keystroke time limits are not reached by this change alone; the cost of the update itself is left for other work.

<details>
<summary>Details</summary>

## Changes

- `src/core/protocol`, `src/page/features/contentPatch.ts`: the two messages and their posting.
- `src/session/features/pageDocument.ts`, `pageLoadState.ts`, `src/session/pageMessages.ts`: receipt recording, delivery wait, 30 s apply guard, chain rules, failure handling.
- Probe and campaign: per-update post, receipt and ready times; reload count; `--no-quiet-wait`.
- Requirements LIFE-069 S5 and LIFE-071 S6, glossary, CONTRIBUTING, CHANGELOG.

## Impacts

No visible change except that a slow update no longer triggers a second full load.

## Test plan

- [ ] New or changed tests (they fail on the previous code): host timing tests (`test/host/previewTiming.test.ts`), page, protocol and web host tests
- [x] Local gates at `e31303a`: `just requirements-update`, `just requirements-ids-check` against the stack base, unit tests of the changed areas (152 of 152); the PR's CI is the pre-push gate
- [x] Evidence: before at `2e9abc3` (base plus the measuring part only), after at `e31303a`, `just perf-campaign --no-quiet-wait`, figures above
- [x] Review: approved at `2e9abc3` (round 3, the whole change) and `c966742` plus the one-line log fix (round 4), head `e31303a`
- [x] Verified at `e31303a`
- [x] CI green at `e31303a`

</details>

## Internal references

CR-600, batch-14.
