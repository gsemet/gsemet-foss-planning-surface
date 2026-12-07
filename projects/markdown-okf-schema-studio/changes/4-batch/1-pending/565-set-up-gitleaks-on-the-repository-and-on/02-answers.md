# Answers

1. Owner, 2026-12-07, in reply to "the binary needs an exception to the constitution, which only you can grant": "Ok pour gitleaks". Read as option (a): official release archive, size and sha256 pinned in a committed file, installed by `just dev`, with the amendment to constitution section 5 and CI rule 4 naming this one exception, in the same pull request. The PR body must put the amendment up front for the owner's review.

Chief of Staff (the spec's recommendations):

2. Keep the guard as the package step's pre-check beside gitleaks; the S4 Python scan stays in `just check`.
3. The VSIX is built and scanned in the `security` job; measure and report the CI cost.
4. `.gitleaks.toml` `[[allowlists]]` tables; the summary flags stale allowances.
5. Keep `generic-api-key` in gitleaks with audited allowances; the guard keeps skipping it.
6. Windows x64, Linux x64, plus macOS arm64/x64 and Linux arm64.

Owner, 2026-12-07, after asking about `uv tool run` / `pyproject.toml` and being offered (1) the official binary, recommended, (2) betterleaks from PyPI, (3) drop: "Ok pour gitleaks". Read as (1): option (a) above stands.
