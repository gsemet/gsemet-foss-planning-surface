# CR-676: before and after

Before: base `98be76df`, the main checkout's CLI (clean, at that commit), so no detached worktree
was created. After: pushed head `2fcf020a`, the CR worktree's CLI. Throwaway projects under
`work/scratch`, with a made-up home. Nothing of this change can be seen (no page, diagram or
coloured output changed), so there is no screenshot.

| Pair | Before (98be76df) | After (2fcf020a) | File | Reproduce (`work/verifier/`) |
|---|---|---|---|---|
| `brief researcher` | `unknown role 'researcher'`, exit 2 | card, floor, title, `worktrees:` fact | c1-c6-briefs.txt | `c1_c6.py` |
| study reviewer's first line | "for the Chief of Staff" | "for the Researcher" | c1-c6-briefs.txt | `c1_c6.py` |
| `open` of a study | joins as `kind: study` | refused, exit 2 | c2-join-refusal.txt | `c2.py` |
| a study recorded by the base, read by the head | - | `take` refused; drop, accept, merged, close work | c3-*.txt | `c3.py`, `c3_board.py` |
| `validate` | only the stray `pr: yes` without `kind: study` | `kind: study` and any `pr: yes` | c4-validate-pruning.txt | `c4.py` |
| hook reload cases | base `register.tsx`: 1 fail | 137 pass | c8-head-tests-base-hook.txt, c8-just-mod.txt | `just mod` |
| `tests/test_study.py` | 19 fail, 7 pass | CI `just check` passes | study-tests-on-base.txt | head tests on a base tree |
| `note` on a recorded running study (claude) | `ok`, exit 0 | traceback `KeyError: 'study-driver'`, exit 1 (regression) | c3-recorded-study.txt | `c3.py` |

After only: `c5-config.txt` (C5), `card-host-rows.txt`, `c10-three-ends.txt` (C10).

Not captured: C9, a real T3 Code run with a Researcher thread started from another session.
