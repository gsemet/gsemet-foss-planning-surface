# Run detect-secrets in `just check` and document pinned digests in tests

Source: batch-15 retro (kept point).

Pinned hex digests in tests turned the `security` job (detect-secrets) red after the push in four CRs
(CR-614, CR-638, CR-629, CR-642). `just check` has no detect-secrets step, so the failure is found only in CI,
and "Fake secrets in tests" in CONTRIBUTING.md names only canaries.

Wanted:
- add a detect-secrets step to `just check`, so the failure shows locally before the push;
- name pinned digests in "Fake secrets in tests" of CONTRIBUTING.md, with the accepted way to write them.
