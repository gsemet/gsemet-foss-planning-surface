Short name: `okf-03`

# Answers

1. okf-03-Q1: **Type.** Direct change, no preliminary study (user).
2. okf-03-Q2: **Version policy.** A: target OKF 0.3, still read 0.2 bundles without a blocking error.
3. okf-03-Q3: **Scope.** The user asked "why not okfreq too?": OKF-schema, OKF-KB and okfreq (requirements) are all in scope, one CR.
Destination: running batch batch-02.
4. okf-03-Q4 (spec's Q1): **Stricter errors.** A: soften. E1 (no frontmatter) and E2 (no `type`): warnings only; a `.md` may live in the bundle without being part of its OKF relations (annex and the like). E6 (nested log.md): the error goes. E8 and E9 (missing `resource`, `by`, `at`): warnings. An unparseable frontmatter and a duplicate source id stay errors.
5. okf-03-Q5 (spec's Q2): **Supersession.** `superseded_by` stays the OKF 0.3 form: ONE path, with `status: deprecated`. For OKF-KB, which replaces a piece of knowledge by several, a separate field `replaced_by` (a list of identifiers or paths) is added beside it, so that agents use it naturally when they migrate.
6. okf-03-Q6 (spec's Q3): **Unparseable stale_after.** A: `stale: malformed` in `trust`, `[STALE?]` in `list`, a new API field.
7. okf-03-Q7 (spec's Q4): **Incomplete provenance.** A: a warning only in bundles that declare 0.3; an unreadable date can only lower the trust tier.
General word from the user: "no backward compatibility needed, you may renumber the codes; we are still experimental and may break with the past." This lifts the earlier constraint of reading 0.2 bundles without a blocking error wherever it costs complexity (okf-03-Q2 stays the target: OKF 0.3).
9. okf-03-Q9 (spec's Q6): **New checks.** A: a warning when a file cited by a path field is missing, only in bundles that declare 0.3; the Attested Computation rules go in a separate CR.
10. okf-03-Q10 (spec's Q7): **Moving existing bundles.** By hand, no new command. The skill may recommend updating the bundle's version declaration and may hold a migration guide. Beyond that, `lint` must give every piece of information an agent needs to fix things alone. Example: on `superseded_by` now being a single item, the message must say that to follow OKF 0.3 the list is replaced by one item, the most important, and the others go into `replaced_by`.
11. okf-03-Q11 (spec's Q8): **Formatter.** B: in this CR, the formatter stops rewriting unchanged values.
8. okf-03-Q8 (spec's Q5): **Graph.** B: no; path fields do not become graph edges; only Markdown links.
12. okf-03-Q12 (from public-specs-Q10): **okfreq supersession.** okfreq requirements follow the same rule as OKF-KB: `superseded_by` is one path (with `status: deprecated`) and `replaced_by` holds the list of the others. Nested lists (E5) are a known gap the code closes: OKF 0.3 says unknown keys must not be rejected (public-specs-Q9); the okf-03 specification should say whether this CR closes it or leaves it.
13. okf-03-Q13: **Annex in a knowledge base.** A: the warning is printed but `okfkb validate` does not fail on it.
14. okf-03-Q14: **Annex under tiers/ in an okfreq bundle.** A: keep the error, so a requirement that loses its frontmatter does not silently drop out of coverage.
Confirmed as the writer proposed (no objection from the user): the duplicate-source-id check is added as E8 (only the documentation described it); new warning codes W19 to W23, E2, E6, E7, E9 retired; `generated` without `at` is a warning in bundles that declare 0.3 only; `superseded_by` without `status: deprecated` is a warning in every bundle.
The okfreq supersession decision is in answer 12 above (the same split as OKF-KB); it replaces the writer's open question Q12.
15. okf-03-Q15 (also public-specs-Q12): **Nested lists in lint and format.** A: no flattening; the list keeps its structure under every key.
16. okf-03-Q16: **Main replacement.** The user: "let the agent decide at migration". Reading: when existing data is migrated, the migrating agent picks which replacement is the main one (the lint message must give it everything it needs to decide); the command `okfreq supersede OLD NEW [NEW...]` takes the first NEW as the main one by default, unless the specification finds a better reading; the specification says so.
17. okf-03-Q17 (spec critic, point 1): **Symlink leaving the bundle** in `validate`, `list`, `index`, `backlinks`, `lint`. C: an error, like `show` and `trust` today. This CR closes `bundle-outside-symlinks` and updates SwRS-OKFSCHEMA-CORE-010 accordingly.
18. okf-03-Q18 (point 2): **W3 beside W22.** A: W3 stays as it is; W22 reports only a missing `by` and an unreadable `at`, so a missing `at` is reported once.
19. okf-03-Q19 (point 3): **What `okf-schema lint` prints.** A: every error plus every warning `lint` did not fix, the same set as `validate`.
20. okf-03-Q20 (point 6): **Unknown declared version** (`"v0.2"`, `"0.2.1"`, `"1.0"`, a typo). A: the 0.3 rules plus one warning that the declared version is not known.
21. okf-03-Q21 (point 4): **JSON report version.** A: okfreq's `format_version` becomes 3; `studio-import` lands after `okf-03` and reads both `superseded_by` (one ID) and `replaced_by`.
Fixes the writer applies without a question (critic points 5, 7, 8, 9): a list "inbox items this CR closes / closes in part" (`nested-log-md-e6`, `stale-after-bare-date`, `generated-required-by`, `bundle-outside-symlinks`, in part `spec-example-warnings` and `vs-spec-page-gaps`) saying what remains of the partial ones; the worked example for `stale_after` states the window as from 2026-06-15T00:00Z up to, not including, 2026-12-31T00:00Z, with a fixed clock; the three section references (dot names and outside links are §3.2 rules 4 and 5; path fields §6.2; the 0.2 fallback §6.2 "Compatibility with v0.2" and §12.1); the Driver's step 5 split into (a) a committed copy of one example, add a link, run `okf-schema lint`; (b) a committed copy of `requirements/`, run `okfreq update-coverage`; `git diff` in each shows only the changed keys.
22. okf-03-Q22: **Linked directory leaving the bundle, `_schema/` included.** A, in the user's words: "a bundle must be self-contained, with no external link." Always refused, `_schema/` too.
24. okf-03-Q24: **Reach beyond the five commands.** A: every command that shares the same bundle walk (`stats`, the `graph` API, okfkb); okfreq reports the refusal from its OKF checks but still loads `tiers/` as today.
23. okf-03-Q23: **Exit code of the refusal.** B: 2 everywhere (the user: "2 everywhere"), like `show` and `trust`; `validate` and `lint` change from 1 to 2 for this refusal.
25. okf-03-Q25 (from public-specs): **Exit code of `okfreq validate` and `okfreq lint` for a link leaving the bundle.** A: 2, like every other command (the user: "Oui, 2"); okfreq's other errors stay at 1.
