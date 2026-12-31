"""Run a checkout's evals/kit/audit.py with its model judge off (no model call), cost on.

usage: <that checkout's python> audit_nojudge.py <checkout> <audit args...>
"""

import os
import sys

kit = sys.argv[1] + "/evals/kit"
sys.path.insert(0, kit)

import audit  # noqa: E402

audit.judge_rows = lambda *a, **k: []
sys.argv = ["audit.py", *sys.argv[2:]]
# the cost part reads the transcripts where CHANTIER_CLAUDE_PROJECTS says
os.environ["CHANTIER_CLAUDE_PROJECTS"] = sys.argv[sys.argv.index("--projects") + 1]
sys.stdout.reconfigure(encoding="utf-8")
raise SystemExit(audit.main())
