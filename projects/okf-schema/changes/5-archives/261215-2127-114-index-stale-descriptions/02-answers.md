# Answers

Short name: `index-desc`

1. index-desc-Q1: **Entry description.** A: always the concept's frontmatter description, regenerated at every `index`; text hand-edited inside an entry is overwritten (hand-written content lives in titles, introductions and sections: index-keep-Q1).
2. index-desc-Q2: **Subdirectory introduction copied into the parent index.** A: follows the subdirectory's introduction at every `index`, same rule as Q1.
Destination: running batch batch-02.
3. index-desc-Q3: **Model after index-keep.** The index-keep specification (now CR-113) is final: the generated entries live in a zone delimited by `<!-- okf:index:start -->` and `<!-- okf:index:end -->`; everything outside is the author's and never rewritten; links the author adds outside the zone are ignored. This CR now only concerns the entries inside the zone: they are regenerated from the concepts every run (Q1, Q2 stand). It waits for CR-113 (same functions, not coded in parallel). See 02-answers.md of `index-drops-authored-sections` and its 03-change-spec.md.
4. index-desc-Q4: **Multi-line description.** A: written whole on one line, line breaks replaced by spaces, nothing cut. (The Chief of Staff also settled, unasked: no description on a concept = no description in its entry; a subdirectory without introduction gets the generic sentence.)
5. index-desc-Q5: **Breaking change.** A: yes; `!` and a `BREAKING CHANGE:` section with the migration steps; the version number does not change (the next release already breaks, OKF 0.3).
