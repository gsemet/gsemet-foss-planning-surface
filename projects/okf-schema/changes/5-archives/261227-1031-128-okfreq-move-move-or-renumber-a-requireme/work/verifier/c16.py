"""C16 on the copy of c17b.py: refresh, then validate and both --check; baseline on the worktree."""

from probe_lib2 import V, W, run, say

copy = V / "c17"
say("--- baseline: the worktree at the head, not moved (read only)")
run(W, "validate", "requirements")
say("--- the moved copy")
for args in (["update-coverage", "requirements"], ["lint", "requirements"], ["validate", "requirements"],
             ["update-coverage", "requirements", "--check"], ["lint", "requirements", "--check"]):
    run(copy, *args)
