# Answers (Chief of Staff, 2026-12-21)

The owner asked to run this CR tonight (2026-12-21). No behaviour choice was left to the owner; the Chief of Staff answered the
writer's and the critic's questions.

- Q0. No grill: the specification is written from `intake/request.md` and the answers below.
- Q1. The comment behaviour gets its own scenario in SwRS-MDOKFSTUDIO-PREVIEW-012 (not a row under S7): the comment text is absent
  from the page. TRUST-022 (formerly TRUST-104) S1 tags the chunked-versus-whole case; WORK-015 (formerly LIFE-069) is checked, no
  change.
- Q2. Any markup coming from the comment text, at any wall (the writer included), counts as getting out: fix and security fix. The
  writer escape is confirmed at `e4516b2a` (`% x --><b>y</b>` gives `<!--x --><b>y</b>-->`).
- Pages: both the web host page and a page carrying the VS Code webview's policy (`createContentSecurityPolicy`).
- A case still failing after the writer fix is a finding, not fixed in this CR.
