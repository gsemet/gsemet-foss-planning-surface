# Answers

Short name: `vs-spec`

User's go (2026-12-26), verbatim: "Ok on lance ces 9 points".
Common to the nine CRs launched together: the text and code baseline is `origin/main` 5bfe42a (0.21.0); the Studio restructure that inspired several requests is already done with its own script, so nothing here migrates Studio. The release is out of scope.

The request was written against OKF 0.2 and 0.18.1. Checked by the Chief of Staff on 0.21.0, which targets OKF 0.3:
- E5, E6, E7 are retired: nothing to add for them.
- OKF 0.3 section 9 says `log.md` has no frontmatter, so E3 on a `log.md` is no longer stricter than the spec.
- Still wrong on the page: "SHOULD NOT reject" (0.3 sections 4.1 and 11.2 say MUST NOT) and cross-linking cited as section 5 (6.1 in 0.3). The other quotations may come from an older text too.

Decided (told to the user): correct `docs/source/reference/okf-schema-vs-spec.md` against the shipped OKF 0.3 text (`skills/okf-schema/references/okf-v0.3.md`): every quotation verbatim, every section number right, every rule stricter than 0.3 listed (from the validation codes in force), sections in a readable order ("See also" sits in the middle today). Documentation only: no change of behaviour. Fix the same mistakes in `docs/source/specifications/` and `docs/spec/` if they are there.

Destination: running batch batch-03.

Specification's questions, settled by the Chief of Staff as recommended, shown to the user with the approval: Q1 yes, filed as its own inbox item (`validate-unreadable-root-index`), this CR only documents it; Q2 yes, the three tests; Q3 yes, the fixed commit; Q4 yes, both outdated facts are fixed in this CR. No question is left: update the specification to say so.
Spec critic: none (documentation and tests).
Second run: Q1 yes, the "version 0.19.0" lines of `docs/spec/okf-kb.md` and `docs/spec/okf-rec.md` are corrected the same way.

Specification approved by the user (2026-12-26): "Les trois". The user merges the PRs.
