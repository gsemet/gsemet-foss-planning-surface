# Own-line img closing a directive adds preview space when commented

Own-line img closing a directive or alert adds preview space when commented

Left by pull request 607 (2026-12-04), accepted by the owner to merge as is. A comment ending on an own-line <img> that closes a directive or a GitHub alert can add 14px of preview space when an HTML comment or $$ block is directly above, a two-line definition is above or after, or an {index} is after (main does not). The user docs, the writing skill and SwRS-MDOKFSTUDIO-REVIEW-226 wrongly say these forms widen: correct the wording with the fix. Take with CR-545's 04-leftovers.md.