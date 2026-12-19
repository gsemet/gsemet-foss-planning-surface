## Summary

The Studio now refuses two more cases that read badly in technical documents. A package pinned as
`react@19.0.0-rc` or `pkg@1.x` stays plain text instead of becoming an e-mail link, and "5~10 and
20~30" stays as written instead of striking "10 and 20". `~x~` is still struck. Both rules are
declared on the CFM 0.1 page as differences from GitHub Flavored Markdown, and the CFM page,
changelog, writing skill and requirements now say what the Studio does.

## Deliverables

| Written | GitHub | Studio |
| --- | --- | --- |
| `ada@example.com` | link | link |
| `react@19.0.0-rc`, `pkg@1.x` | link | text |
| `lodash@4.17.21` | text | text |
| `pkg@v2.x` | link | link |
| `5~10 and 20~30`, `a~b~c` | "10 and 20" struck | as written |
| `~x~`, `(~x~)`, `a~~b~~c` | struck | struck |

- **Addresses:** an e-mail address is a link only if its last character is a letter and the part
  after its `@` does not start with a digit. The bare `mailto:` and `xmpp:` forms follow the same rule;
  a link written as a link is unchanged.
- **Tildes:** a single tilde with a letter or digit right before and right after it neither opens nor
  closes a strike. The preview, the table cell display, the raw copy and the strikethrough button all
  apply this rule.
- **Documents:** the CFM 0.1 page lists three differences from GFM, its raw HTML and comment-marker
  sentences are corrected, and its examples 9 and 11 cover the two rules.
- **Tests only:** a tag GFM disallows inside a container removed with its content, directly in a raw
  `<table>`, and a table inside such a tag keeping the alignment of the tables after it, plus the
  inline code shortcut (Ctrl+E, Cmd+E) in an open table cell editor.

## Impacts

No visual change beyond the two rules above. Documents that wrote a version after an `@` or a single
tilde between letters or digits render differently; in `git@github.com:org/repo.git` the part
`git@github.com` is an e-mail link, as on GitHub (a code span keeps it as text).

## Blast radius

Grade: 1. The rules sit in the address and strikethrough readers and the docs; a plain `git revert`
restores the previous behaviour.

## Autonomous decisions

- Letters and digits, not "any character", define a glued tilde: otherwise `(~x~)` and `**~x~**`
  would stop striking.
- The CFM version stays 0.1: the page was never published in a release.
- A review finding that `main` already met is recorded as met and changes no code; where it was not tested, a test is added.

## Known gaps

- The approved requirement StRS-MDOKFSTUDIO-GFM-003 keeps a stale option line ("a single tilde pair and
  tildes in code stay literal") because the owner's agreement to change an approved requirement is not
  recorded.
- Real addresses whose domain starts with a digit (`ana@163.com`, `x@1password.com`) are no longer
  linked: no version number can be told apart from such a domain by its shape.

<details>
<summary>Details</summary>

## Changes

- `src/core/render/bareAddresses.ts`: the address end is refused when a digit follows the `@`.
- `scripts/myst-patches.mjs`, `src/core/syntax/gluedTilde.ts`, `cellInlineMarkdown.ts`,
  `rawCopyInline.ts`, `inlineEditActions.ts`: the glued single tilde rule, one test compares the patch
  with the module.
- `disallowedHtml.ts`: the comment states the observable rule.
- `docs/cfm/0.1/index.md`, `CHANGELOG.md`, `CONTRIBUTING.md` (the strikethrough patch sentence), the writing skill and the
  requirements.

## Test plan

- [x] New or changed tests (the behaviour tests fail on the previous code; the tests-only ones pass on it, by design)
- [x] Requirements: SwRS-MDOKFSTUDIO-GFM-013, GFM-014, GFM-017, GFM-020, PREVIEW-012 and TABLE-012
      updated, markers in code and tests, `just requirements-update`
- [x] Changelog: the Unreleased entry is corrected in place
- [x] Local gates at `fe343cd` (carried: `just check` and `npm run test:unit` from before the last commit,
      `just security-scan` from the commit before the rebase; the test-only change and the rebase onto a
      commit that touches CONTRIBUTING.md and a Stryker setting are covered by the CI jobs `static` and
      `security` at `fe343cd`)
- [x] Evidence: none, no visual change (the proof is the tests)
- [x] Review: approved at `fe343cd` (carried from `ceb7f54`)
- [ ] Verified at `fe343cd`
- [x] CI green at `fe343cd` (the `visual` job passed on one rerun of an unrelated embed reload test)

</details>

## Internal references

CR-639, batch-15.
