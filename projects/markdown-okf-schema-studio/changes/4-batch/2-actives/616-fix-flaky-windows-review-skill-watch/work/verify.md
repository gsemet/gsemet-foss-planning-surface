Head: a66db6d721c5d9d080c5832babccafc585aad716

(partial, updated as I go; restarts cut my runs)
- 200 alone at a66db6d: `.venv/Scripts/python.exe verifier/loop.py test/build/test_review_skill.py test_watch_prints_only_the_changed_file 200 verifier/evidence/alone-200.log 0` -> `TOTAL runs=200 failures=0 burners=0` (verifier/evidence/alone-200.log). PASS.
- Whole file at a66db6d: `.venv/Scripts/python.exe -m pytest test/build/test_review_skill.py -q` -> `64 passed in 73.46s`; no skipped or xfail in the summary. PASS.
- Load runs (24 busy processes): cut by server restarts so far; 61 passes then restart cut (load-200-cut-by-restart.log, runs 62-86 are empty-output cancelled runs, not test results); chunks in progress.
