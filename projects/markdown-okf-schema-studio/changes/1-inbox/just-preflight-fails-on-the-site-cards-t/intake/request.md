# just preflight fails on the site-cards test folder in the VSIX

# Local `just preflight` fails: a unit test leaves out/site-cards in the VSIX

`ci-static` leaves `out/site-cards/` behind (test/site/socialCard.ts) and `.vscodeignore` does not exclude it, so the packaging inside `ci-security` of the same run fails the package content check (2 entries on no pattern). Found on the 1.19.0 version PR (CR-716). The release workflow packages in a job that runs no test, and CI security runs on a clean checkout, so neither is affected.

Done when a single `just preflight` passes on Windows.
