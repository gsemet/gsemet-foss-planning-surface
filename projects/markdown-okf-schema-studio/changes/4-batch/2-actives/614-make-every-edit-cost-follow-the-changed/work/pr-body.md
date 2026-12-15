## Summary

Changing one paragraph of a large document still costs close to the whole document. This pull request starts the fix by adding the measures and the equality tests that every later step needs.

## Deliverables

- Performance campaign: a `references` document, a `thread` journey (reply, resolve, reopen, delete; 500 ms), the `editModeLeave` figure reported apart, and `--profile-commits <n>`.
- Equality tests (`test/page/` and `test/host-web/`): a page that took an edit is compared with a freshly loaded page, over one shared corpus.

## Blast radius

Grade: 1. Test and campaign code only so far.

## Known gaps

- **UNVERIFIED:** the campaign figures (baseline, steps 1 to 3) need machine time on the owner's machine and are not taken yet.
- 45 equality cases are marked todo because the base already differs (radio group `aria-owns` after a line shift; reload instead of patch for frontmatter, `eq` role and shipped documents).

<details>
<summary>Details</summary>

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Local gates at `<sha7>`:
- [ ] Review: approved at `<sha7>`
- [ ] Verified at `<sha7>`

</details>
