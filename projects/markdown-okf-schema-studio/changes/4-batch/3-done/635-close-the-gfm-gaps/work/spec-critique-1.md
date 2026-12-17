# Spec critique, first pass (spec-critic 45bc6a86, 2026-12-16)

Findings on `03-change-spec.md` as written by spec-writer 82b9db28. Not yet applied to the specification.

1. **Security:** `title` and `textarea` are in the sanitizer's `ALLOWED_ELEMENTS`, so the second barrier covers only seven of the nine disallowed tags. Both must be handled (shown as text) explicitly.
2. "No HTML string" cannot be met as worded; state the observable result instead. `normalizeRawHtmlTable` parses `<xmp>` and `<plaintext>` specially.
3. `collectTableAlignments` and `applyTableAlignments` match tables by rank; add evidence for a table inside one of the nine tags.
4. One of the nine tags inside a removed container: say what happens (answer: it goes with its container).
5. A `<style>` directly in a `<table>`, outside any cell: say what happens (answer: its text shows above the table).
6. The inline code shortcut in a table cell (answer: it works there); update TABLE-012 S1, S3 and S5.
7. The package-version rule for e-mail autolinks (`lodash@4.17.21`; GitHub links `react@19.0.0-rc` and `pkg@1.x`); the `xmpp:` resource is affected too. Answer 7: never link when a version number follows the `@`.
8. Section 6 must also correct the CFM page's rule on `@` addresses, marker placement and "removed".
9. Add `docs/user/slash-menu.md` line 9 to the places to update.
10. Evidence 1: write "every entry among these that CR-623 recorded"; cover examples 631, 632, 634 and 635.
11. The changelog must also name `5~10 and 20~30` (answer 8: stays as written) and `git@github.com:org/repo.git`.

Questions 2 to 8 of the specification were judged sound by the critic.
