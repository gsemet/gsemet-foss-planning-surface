Short name: `public-specs`

# Answers

1. public-specs-Q1: **Complete.** A: what OKF-schema adds to OKF 0.2 (why, what, benefit), pointing to OKF 0.2 for the rest.
2. public-specs-Q2: **Language.** A: English everywhere.
3. public-specs-Q4: **Humanizer.** The user asked the Chief of Staff to install it: blader/humanizer (MIT) installed as the user skill ~/.claude/skills/humanizer.
4. public-specs-Q3: **Style source.** A: the agent reads agent-plugins.org online and takes its structure and tone.
Destination: running batch batch-02.
5. public-specs-Q5: **Version and order.** B: land after `okf-03` and write for OKF 0.3 (changes the answer to public-specs-Q1: the "what it adds" is relative to OKF 0.3). This CR waits for `okf-03` (`order after`).
6. public-specs-Q6: **What is described.** B: the ideal target, the code catches up (no table of deviations from today's code; deviations that remain are listed as known gaps).
7. public-specs-Q7: **Accepting test points to a test.** A: both tests meet on the same requirement path; no new marker.
8. public-specs-Q8: **Names.** A: `docs/spec/okf-schema.md`, `okf-kb.md`, `okf-rec.md`; "Specifications" section in `docs/source/specifications/`; OKF-REC is the public name beside `okfreq`.
Defaults, no question: no version number per specification yet (each names the okf-schema version it describes); no 01-intent.md, the request and these answers are the source.
9. public-specs-Q9: **Nested lists (E5).** B: a known gap that the code must close (OKF 0.3 says unknown keys must not be rejected); not a deliberate restriction of the target.
10. public-specs-Q10: **superseded_by in OKF-REC.** A: as OKF-KB: one path, plus `replaced_by` for the list (okfreq requirements follow the same rule; see okf-03).
11. public-specs-Q11: **Link to OKF 0.3.** A: pinned to an exact upstream commit.
12. public-specs-Q12: **Nested lists in lint.** A (same answer as okf-03-Q15): no flattening; `lint` keeps the list as written; the flattening is not a stated rule and not a known gap once okf-03 lands.
13. public-specs: the okf-03 answers 17 to 21 apply (a symlink leaving the bundle is an error in `validate`, `list`, `index`, `backlinks`, `lint`; W3 stays and W22 reports no missing `at`; `lint` prints every finding `validate` prints, minus the ones it fixed; an unknown declared version gets the 0.3 rules plus one warning; the okfreq JSON report is `format_version` 3).
14. public-specs: okf-03 answers 22 to 24 apply (a linked directory leaving the bundle, `_schema/` too, is always refused; exit code 2 everywhere for that refusal; the refusal reaches every command sharing the bundle walk, okfreq reports it from its OKF checks but still loads `tiers/` as today).
- okf-03-Q25 answered: okfreq validate and lint return 2 for a link leaving the bundle (see okf-03 answers).
