# Public specifications: OKF-schema, OKF-REC and OKF-KB

Write three public specifications as Markdown, plus human documentation pages.
- Specs in docs/spec/: OKF-schema (complete; points directly at OKF 0.2 and says what it adds, why, and what it brings), OKF-KB and OKF-REC (both self-contained). Agents must know exactly what to do by reading them; technical, precise examples.
- Human docs in the Sphinx sources (docs/source/): one section per spec, in the style of agent-plugins.org (why, brief, separate sections, concrete examples), written in plain human language with the humanizer plugin. OKF-REC has a 'tracing in code' section: trace a test, a test traces a requirement, a source points to a requirement, an accepting test points to a test, etc.
- Later: each spec moves to its own Git project with a small website (okfreq.org-like); for now everything stays in this repository.
Details to be grilled.