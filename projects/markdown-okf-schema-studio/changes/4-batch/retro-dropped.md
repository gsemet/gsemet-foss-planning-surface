
## 2026-12-13: CR-585 to CR-612 (batch-14)

- Rounds spent on a docs sentence, a changelog line, a log blank line or a baseline digest (10 asks): dropped, mixed causes; the mechanical ones already have checks (test_requirements_log, the security stage of preflight) and a self-check text would not find false doc sentences.
- CR-602 500 ms target not met, perf-campaign figures of CR-603 and CR-604 unmeasured: dropped, product gaps already stated in PRs #695, #696, #697 and covered by the backlog item make-every-edit-cost-follow-the-changed-.
- Surface server died and restarted five times: dropped, the cited evidence could not be confirmed in events.jsonl.
- CLI "restack owed" / "take stack now" lines after the stack stood, `judge --record` refusal: dropped, evidence not found in events.jsonl.
- A PR judged ready from the heavy run while its own checks were red (PR #704): dropped, once, caught within two minutes; the ci topic already names the PR's check list as the only CI source.
- Release Driver `--no-gate` with its own reason: dropped, once, no harm; cr-path and handback-gate-draft already cover it.
