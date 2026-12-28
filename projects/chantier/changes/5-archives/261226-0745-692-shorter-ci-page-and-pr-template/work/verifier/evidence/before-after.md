# Before and after

Before: the base, `f3b8c6815ef99757d4789b82dffe4d8b63f0abc6`. After: the head, `129930463329c37f593bb51de5f1b95b2da1904e`. No screenshot: CLI text only, no colour or page changed.

| Pair | Shows | Reproduce (scripts in `../`) |
| --- | --- | --- |
| `base/ci.*.txt`, `head/ci.*.txt` | `help ci` on three hosts | `probe_pages.py <checkout> <out>` |
| `base/pr-template.claude.txt`, `head/pr-template*.txt` | the split pages | the same |
| `brief-bytes-base.txt`, `brief-bytes-head.txt` (joined: `brief-bytes.txt`) | each role's brief bytes | `pytest tests/test_brief_bytes.py -s -k brief_starts` at each checkout |

After only: `c10-real-run.txt`, `template-lines.txt`, `round-handoff-briefs.txt` (`probe_briefs.py`), `elsewhere-line.txt` (`probe_briefs.py env`, `probe_remote_brief.py`), `ci-line.txt`, `static-checks.txt` (`probe_static.py <head> <base>`). The scratch projects and the base worktree were removed.
