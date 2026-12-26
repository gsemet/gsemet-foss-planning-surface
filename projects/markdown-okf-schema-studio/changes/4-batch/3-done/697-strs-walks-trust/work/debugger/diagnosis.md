# CR-697: static-windows over its 11 min limit at 73c9c54

Cause: the TRUST-006 test takes 484 s of the job's `security` step (110 s before, 529-550 s now).
It redoes copy, `npm ci` and package on C: (`os.tmpdir()`; the checkout is on D:) and drops the runner's npm cache.
Fix in `test/security/installAndPackage.test.ts`: work folder under `RUNNER_TEMP`, keep `npm_config_cache`, time each phase.
open:
- "Where the time goes": no CI phase timings; that C: I/O is the main cost is a hypothesis
- "The npm cache": the loss is shown on a copy of the runner's layout, not read on the runner; alone it is cheap
- "Expected result": the job time after the fix is an estimate

## Where the time goes

Measured (`../../evidence/trust006-windows-timing.txt`):

| | TRUST-006 test | `security` step | `release-tests` |
| --- | --- | --- | --- |
| base 51943424373, static-windows (job 5m13) | none | 110 s | 204 s |
| head 51963048467, static-windows (job 10m48) | 484 s | 529 s | 220 s |
| head 51963048467, static (Linux) | 76 s | 80 s | 79 s |
| developer Windows, phases summed | about 80 s | | |

- The critical path changed: `release-tests` (about 215 s) used to end the job; now `security` does.
  It starts once `compile` passes (about 35 s in), so it ends near 585 s.
- Contention is not enough to explain it. `release-tests` (`pytest -n auto`) overlaps about 180 s; the
  test then runs about 300 s more with nothing beside it. In the same step the bundle test took 54 s
  (87 s at base, 55 s on Linux), so bundling and the secret scan are not slow there.
- The second test (TRUST-005 S2) takes 4 s: unpack and broken copies do not matter.
- Developer machine: `npm ci` 40 s, secret scan 17 s, vsce 8-10 s, remove 6 s, bundle 6 s, copy 3-5 s,
  compile 4 s.
- Not Defender: the runner image turns real-time monitoring off (`Configure-WindowsDefender.ps1`).
- Left: the file-heavy phases (copy of 3,692 files and 187 MB, `npm ci`, vsce's reads), all on C:.
  Hosted Windows runners are known to be slow on C:; no log of ours measures it.

## The npm cache

`maintainerEnvironment()` removes every `npm_*` variable. The Windows runner image sets the machine
variable `npm_config_prefix=C:\npm\prefix` and writes `cache=C:\npm\cache` into that prefix's global
npmrc (`Install-NodeJS.ps1` of actions/runner-images). Without the variable npm falls back to
`%LOCALAPPDATA%\npm-cache`, empty on the runner, so `--prefer-offline` prefers nothing and the warm
149 MB cache that setup-node restored is unused. This also breaks step 2 of the specification
("preferring npm's cache"). Linux keeps `~/.npm`.

Reproduce: `node <CR folder>/work/debugger/probe-npm-cache.mjs`.

Premise tested and rejected as the main cause: an empty cache does not cost 400 s. `npm ci` on D: with a
cache miss took 20 s and 30 s (run 51959635388), and 39 s against 40 s warm on the developer machine.
On C:, where the cold download is also written, it may cost more.

## Place to fix

All in `test/security/installAndPackage.test.ts`; no limit, job or step list changes; nothing under `src/`.

1. Line 21, the work folder:
   `fs.mkdtempSync(path.join(process.env.RUNNER_TEMP || os.tmpdir(), "studio-install-package-"))`.
   `RUNNER_TEMP` is `D:\a\_temp` on the runner, on the checkout's drive and outside the checkout, so no
   `node_modules` above it. A developer keeps `os.tmpdir()`. The filter lets `RUNNER_TEMP` through.
2. Line 30, the filter: `/^(?:npm_(?!config_cache$)|init_cwd$|node_test_context$)/iu`. `npm run` hands
   the resolved cache down as `npm_config_cache` (probe, lines 3 and 4).
3. Around the phases (copy, `npm ci`, `npm run package`, unpack and read): one `t.diagnostic` each with
   the seconds, plus one with the work folder and `npm config get cache`.

## What only a CI run measures, in one round

- Only the runner gives: the seconds of each phase on D: and under the step's contention, the cache the
  test's npm really uses, the `security` step and job times of `static-windows`.
- One push with the three changes does both: the PR run's `static-windows` proves the fix, and its
  artifact `reports-static-windows-attempt-1`, `check/security.log`, holds the phase lines (on a pass too).
  A cancelled job may lose the lines of the unfinished test (not checked), so read them from a run that ends.
- Read `static` (8 min limit) from the same run: it must stay green (C9).

## Expected result

An estimate: the step must end under about 365 s for the job to stay under three quarters of its limit
(8m15, the specification's stop rule), so the test must be under about 300 s. With D: and the warm
cache, 2 to 3 min for the test is plausible (Linux 76 s, developer about 80 s), and the job about 6 to 7 min.

If the test is still over 300 s, the phase lines say which phase to take next, and the premise "C: is
the cost" is dead: report to the Chief of Staff rather than try a second guess, since what is left (a
separate job, a higher limit, the test out of `static-windows`) is excluded by the specification or by
rule 11 of the CI guidelines.
