# CR-519: before and after

Before (base): `40c9f4a7ad9b47db53e566c6c4cd617d3bb7fc0d`. After (head): `60ac12b99c8c8b7cea2964102cc4f7a99013c24b`.
Every image below was opened and shows no username and no home folder.
Screenshots: `node <work>/verifier/shoot.cjs <worktree> <html file> <out png> <width> <page|header>`.

## Pair: the site header

| File | Caption | How to reproduce |
| --- | --- | --- |
| `before-header-1128.png` | Site header at base 40c9f4a7: no Performance link. | Site built from a detached worktree of the base, then `shoot.cjs` in `header` mode at 1128 px on its home page. |
| `after-header-1128.png` | Site header at 60ac12b: Performance between Videos and Requirements. | `shoot.cjs` in `header` mode on `index.html` of artifact `studio-site-attempt-1` of heavy run 47714382020. |

## The Performance page (no "before": the base has no `performance.html`)

| File | Caption | How to reproduce |
| --- | --- | --- |
| `after-performance-heavy-run-1128.png` | Performance page of the site built by heavy run 47714382020 at 60ac12b: both KPIs with median, maximum, ratio and met. | `shoot.cjs` in `page` mode at 1128 px on `performance.html` of `studio-site-attempt-1`. |
| `after-performance-heavy-run-420.png` | Same page at 420 px: the header links wrap and the table scrolls in its own box (the Met column is partly hidden until scrolled); the page does not scroll sideways. | Same file at 420 px. |
| `after-over-maximum-prepared-1128.png` | Prepared scores (create samples tripled, local build): the row over its maximum reads so, in red. | The artifact's `perf/` folder copied to `out/reports/perf/`, `slow_create.py` on it, `STUDIO_E2E_RUN_ID=local node out/test/integration/perfKpiCampaign.js`, then the site build. |
| `after-no-run-local-build-1128.png` | Local build without a performance run. | `just requirements-report`, then `npm run site` with no `out/reports/perf/`. |
