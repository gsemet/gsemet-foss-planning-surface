# Answers: update docutils

The user, 2026-12-27: yes to updating docutils ("fais les tout de suite").
Destination: running batch batch-04.
The user grants the merge of the verified PRs of this batch, with Linux and Windows green, and of its version PR (2026-12-27, "Vous, release comprise").

Settled by the Chief of Staff (technical):
- Checked: Sphinx 9.2.0 and myst-parser 5.2.1 accept docutils below 0.24. A lock with only docutils upgraded stays at 0.22.4, so Sphinx and myst-parser move too.
- Update in uv.lock docutils and the documentation tools it needs, nothing else. No runtime dependency changes. No lower bound for docutils in pyproject.toml unless the lock needs one.
- Done when: docutils is 0.23.1 or later, `just docs` builds with warnings as errors, and the pages look the same in the built HTML (compare a few pages before and after, the okfreq report page included).
- No spec-critic: small, no behaviour changes.
