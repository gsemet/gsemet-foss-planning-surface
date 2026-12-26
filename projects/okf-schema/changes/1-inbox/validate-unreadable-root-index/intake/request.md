# validate: report an unreadable root index.md

Found by the spec-writer of vs-spec-page-gaps on 0.21.0 (2026-12-26). When the root index.md has frontmatter that cannot be read, okf-schema validate calls the bundle conformant, even with --strict, although OKF 0.3 section 11.1 says it is not. Wanted: an error (or a warning, to decide at the grill) that names the file and the cause. To check at the grill: okfkb and okfreq, which run the same base checks.

Added from CR-124 (PR #100, 2026-12-26), known gaps left there:
- Other cases that `validate --strict` accepts while they break OKF 0.3: an `index.md` without a section of entries, `log.md` entries without date headings, concept frontmatter ended early by a `----` line.
- Documentation leftovers: `docs/source/index.md` still says that OKF-Schema bundles are OKF-compliant; "Known gaps" in `docs/spec/okf-kb.md` names two gaps that `docs/spec/okf-schema.md` no longer lists, and the latter does not name the cases above; its `W4` row says any folder below the root; the vs-spec page says a warning fails the run only with `--strict`, true of `validate` but not of `lint --check` (W5) nor `kb validate` (W1, W5).
