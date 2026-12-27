# Answers: demo clips

GitHub issue 77 by the user: "25 seconds demo clip of OKFreq, 10 seconds demo clip of OKF-schema, 15 seconds demo clip of okfkb".
The user, 2026-12-27: "Terminal, puis rapport": animated GIFs, in English, in the README and the documentation, rebuilt by a command of the project. Commands are typed in a terminal; the okfreq clip ends on the HTML report in the browser.
Destination: running batch batch-04.
The user grants the merge of the verified PRs of this batch, with Linux and Windows green, and of its version PR (2026-12-27, "Vous, release comprise").

Settled by the Chief of Staff (technical):
- issue: https://github.com/gsemet/okf-schema/issues/77 (closed by the PR).
- Three files: okfreq (25 s), okf-schema (10 s), okfkb (15 s), each within 2 seconds of its length, looping, at most about 3 MB each and readable at the width of the GitHub README.
- The clips show the real output of the real commands on a disposable example, never invented text. No user name, home folder or machine path in any frame.
- One command rebuilds them, `just demo-clips`, from a short script per clip kept in the repository. Rendered with Playwright's Chromium, which the project already uses for the diagrams. The encoder is a development dependency or a documented tool, never a runtime dependency. Not part of `just preflight`; CI does not rebuild them.
- What they tell. okf-schema: validate finds an error, lint fixes what it can, validate passes. okfkb: create a knowledge base, add a finding, search it. okfreq: write a requirement, link it to code and test with markers, trace, then the HTML report.
- README: at most the three clips near the top or in each tool's section, with a useful alt text and absolute https URLs, so that PyPI shows them too. Documentation: the page of each tool. The clips are not in the wheel.
- The Chief of Staff shows the three clips to the user when the PR is ready.
- No spec-critic.

Specification final, 2026-12-27: no open question. The go is the user's "fais les tout de suite".
