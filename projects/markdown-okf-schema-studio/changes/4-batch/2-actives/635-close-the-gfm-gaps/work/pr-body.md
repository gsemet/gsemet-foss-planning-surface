## Summary

A writer who knows GitHub Flavored Markdown sees in the Studio what the GFM specification says: bare e-mail, `mailto:` and `xmpp:` addresses are links, `~x~` is struck while `~~~x~~~` inside a sentence is not, a bare `www.` address opens as `http://`, and the nine HTML tags GFM disallows are shown as text and never run. The palette and `/` menu also gain what was missing to write GFM (Heading 6, inline code, buttons for the two lists, one icon per GitHub alert type).

## Deliverables

(draft: rendering part done; palette, CFM page, docs and screenshots follow)

## Blast radius

Grade: 2 (draft)

## Known gaps

(draft)

<details>
<summary>Details</summary>

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates:
- [ ] Review
- [ ] CI green

</details>

## Internal references

CR-635
