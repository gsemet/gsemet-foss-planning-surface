# CI unit jobs at d306f80f (run 52480512815)

`unit.log` of the artifacts `reports-static-unit-attempt-1` (Linux) and `reports-static-windows-unit-attempt-1`
(Windows), identical in this respect (`npm` options cut):

```text
if [ -d out/embed/host ]; then npm run bundle && npm run bundle:web-host; fi
npm run test:unit
> markdown-okf-schema-studio@1.18.0 test:unit
ℹ tests 8921
ℹ pass 8407
ℹ fail 0
ℹ skipped 513
```

The first line is the recipe as `just` echoes it. No `> markdown-okf-schema-studio@1.18.0 bundle` script header
follows in either log, and 61 tests are skipped with "out/embed/host/ is not built".
Step times: `unit` 355.2 s (Linux), 447.1 s (Windows). Raw logs: work/scratch/artifacts-52480512815/.
