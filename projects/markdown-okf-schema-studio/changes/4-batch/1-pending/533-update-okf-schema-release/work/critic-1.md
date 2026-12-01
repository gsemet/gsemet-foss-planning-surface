# Spec critic, round 1

Checked: `03-change-spec.md` against `01-intent.md`, `02-answers.md` (2026-12-01 rulings) and
`origin/main` at `0e7bcf5f` (fetched 2026-12-01).

Verdict: READY. No blocking finding.

## Verified

- PyPI: okf-schema latest is 0.19.0 today, so the target `>=0.19.0`, lock 0.19.0 matches the
  intent and answer 1.
- `pyproject.toml` line 10 `requirements = ["okf-schema>=0.18.1"]` is the only declaration; no
  other file in the repository names the package (`git grep` hits are the product name only).
- `uv.lock`: okf-schema 0.18.1 entry (line 638) and the `requires-dev` specifier (line 467), as
  described.
- `justfile`: `okfreq` variable (line 5), the `requirements-*` targets, and `just dev` running
  plain `uv sync --group docs --group release --group requirements` (re-locks on the changed
  specifier, keeps other pins); `just update` correctly excluded.
- Measured effect reproduced: `okfreq validate requirements --check-links --project-root .` with
  0.19.0 on `0e7bcf5f` exits 0 with `1231 requirements, 0 errors, 35 warnings`; the 9 warnings
  outside SwRS files are exactly 3 in `requirements/tiers/log.md` and 6 in
  `requirements/tiers/swrs/palette-slash/index.md`, as the spec lists.
- Commit type `build` without scope and no CHANGELOG line agree with the allowed-scopes and
  pull-request guidelines.
- Rulings of 2026-12-01: W2 warnings stay, no follow-up; log entry stays. The spec already does
  both.

## Non-blocking notes (the Coder or Spec-writer may fold them in)

1. The section "Questions for the Chief of Staff" and the "see the open questions" pointer in
   "Out of scope" are now answered by `02-answers.md`; replace them with the rulings so the Coder
   reads one settled text.
2. Log entry form: the current `log.md` entries (2026-12-01, CR-526, CR-521) are a `###` heading
   followed by a `Reason:` line, then bullets. The example entry has no `Reason:` line; add one
   (for example "Reason: CR-<n>, the owner asked for the latest okf-schema release at the start of
   batch-11. No requirement changes.") so it reads like its neighbours. The entry must not quote a
   Markdown link example in inline code, or it adds a W2 and breaks the 35 count of evidence 3.
3. `uv.lock` "any other line moved is a defect: the Coder reverts it": hand-reverting lock lines
   can leave an inconsistent lock. Say instead: stop, report the extra diff, and re-run with the
   uv version the lock was written with (or `uv lock --upgrade-package okf-schema` if allowed by
   the Chief of Staff).
