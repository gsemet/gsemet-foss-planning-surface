Probe scripts of the CR-137 verification (head 2b14e9e, base a1b286d). Not tests of the product.
Run with the worktree's .venv python, CR_WORKTREE=<worktree>, PYTHONIOENCODING=utf-8.
They need beside them: base/src (git archive a1b286d src, extracted) and seed/kb (okfkb init, then seed.py).
Order: req_probe.py makes seed-req/ before req_check.py and evidence.py; table.py before table_check.py.
