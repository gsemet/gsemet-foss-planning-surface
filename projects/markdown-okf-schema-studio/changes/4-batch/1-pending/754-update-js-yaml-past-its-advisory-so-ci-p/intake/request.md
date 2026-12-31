# Update js-yaml past its advisory so CI passes again

# Update js-yaml past GHSA-2xrw-5p2q-h55j so CI passes again

CI's audit (static, security) fails on every pull request since 2026-12-30: js-yaml 4.3.2 (shipped, through markdown-it-myst and myst-directives, range ^4.1.0) is in GHSA-2xrw-5p2q-h55j. 4.3.3 is published.
