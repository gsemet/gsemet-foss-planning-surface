# CR-591 description pass, PR 678

Head: 721251e30e10ec010a33aae5f9fbeb6d849be043

Scope: the posted description alone. Code proofs are those of `../verify.md` (not redone, not changed).
`<W>` is the CR folder's `work/`.

| Check at 721251e | Command | Result |
| --- | --- | --- |
| Head unchanged | `git rev-parse HEAD`; `gh pr view 678 --json headRefOid,baseRefName,isDraft` | both `721251e30e10ec010a33aae5f9fbeb6d849be043`; base `main`, draft |
| Base unchanged | `git ls-remote origin refs/heads/main` | `c0d08b2fbf665b5f54eb7c2d3c3d2ddf57bacdfa` |
| Posted body is the local one | `diff <W>/pr-body.md <W>/scratch/verifier/desc-pass/posted.md` | one trailing blank line only |
| Two Wording lines of verify.md D7 applied | read of the posted Impacts table header | both replacements present, as written |
| "Verified at `721251e`" box | `chantier log CR-591` | `verdict result=VERIFIED head=721251e30e10...` |
| Review box | same log | `r4 inspector approved at e9a9db92...`, `r4 approved at e9a9db92, committed as 721251e30e10...` |
| CI box | `gh pr checks 678`; log | listed checks pass (heavy jobs skip); full run 48730441056 judged in verify.md D3 |
| No `STALE` mark | `grep -c STALE posted.md` | 0 |
| Pictures resolve | `curl` on the four URLs | each HTTP 200 `image/png` |
| Pictures are the judged ones | `gh api .../git/trees/2cabda4a4832...` against `git hash-object --no-filters <W>/verifier/evidence/*.png` | four blob ids equal |
| Look | the four downloads (`<W>/scratch/verifier/desc-pass/img/`) opened as images | made-up fixture names only, no user name, no home folder; captions match |

Other sections are the text judged in verify.md D5: no claim added, dropped or changed beyond the lines above.

VERIFIED
