## 2026-12-10: CR-570 to CR-584

- Requirement ids collided between stacked branches: dropped. `requirements-ids-check` already runs in `ci-static` and caught both; Drivers later ran it before the first push; CR-579 vs CR-581 was a stale stacked head cleared by the restack.
- One-line mechanical fixes after the last round: dropped. Rounds were granted without the user, mostly within minutes, and `rounds-exception` covers batch-caused reds.
- CI integration (1) flakes and the deep page-build timeout: dropped. Already fixed by CR-582 and CR-583 (commit 9e208f60).
- Driver started on an earlier lease's brief: dropped. No "claim lost" text in the cited notes or events; no round cost.
- Stacked release CR alone could not be asked ready: dropped. No refusal in the cited evidence; the extra stack pass took about 40 seconds.
- Heavy run repeated for pictures added later: merged into the `release go` point; the pictures came late only because `release go` refused the upload.
- Changelog speed figure against an unreleased state: dropped. One occurrence; the notes were re-measured against 1.15.1.
- Missing "Changed" line for the 256-level cut: dropped. `release-process.guidelines.md` already requires it; one miss.
