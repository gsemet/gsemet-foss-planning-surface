## Summary

On a large document, applying a block commit or a source-editor keystroke can take the page more than 2 s. The host used to give up after 2 s and assign the whole page document again, so the reader waited for a second full load and an open block editor was destroyed. The page now confirms that it received an update, and a page that confirmed and is still working is no longer reloaded for being slow.

## Deliverables

- The page posts `previewContentPatchReceived` before it applies an update, and `previewContentPatchFailed` if applying it throws.
- The 2 s wait now covers only the delivery of an update. Once the page confirmed receipt, a 30 s guard runs instead, from the receipt; the full page is loaded again only when the page never confirmed, refused or failed the update, or confirmed it and reported neither ready nor failure within 30 s.
- Chains of updates follow the same rules: no 2 s wait runs while the page is inside an acknowledged update.
- `just perf-campaign` reports the number of full page assignments per journey, the receipt timings per update, and has a `--no-quiet-wait` option (off by default) that issues each edit as soon as the previous one has shown.
- Real-window measure of the receipt (2 MB mixed document, 3 launches per journey, load 11 to 24 %): 33 of 33 updates had their receipt reach the host before their ready report; the largest delay from post to receipt was 88 ms (block commit) and 80.7 ms (live keystroke); two commit updates took more than 2 s to report ready, up to 4190 ms from the post.

## Blast radius

Grade: 2. The change is in the page and host update path shared by VS Code and the web host. Reverting restores the 2 s reload; the two new messages are ignored by an older page or host.

## Known gaps

- **UNVERIFIED:** the before and after reload counts of `just perf-campaign` with `--no-quiet-wait` (not yet run).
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
- [ ] Local gates at `<sha7>`: not yet recorded
- [ ] Evidence: not yet recorded
- [ ] Review: approved at `<sha7>`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-600, batch-14.
