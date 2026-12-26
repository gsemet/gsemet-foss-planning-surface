"""C14, the end of the flow: the removal committed on a branch from a worktree of the clone, merged
on the bare remote, then a fast-forward pull of the main checkout."""

from h import ROOT, git

code = ROOT / "code"
removal = ROOT / "removal"
print("### C14: the checkout before the removal")
git("status", "--short", "--branch", cwd=code)
git("worktree", "add", "-q", removal, "-b", "remove-plan", "origin/main", cwd=code)
git("rm", "-qr", ".agents/changes", cwd=removal)
git("commit", "-qm", "remove the plan, moved to the surface", cwd=removal)
git("show", "--stat", "--format=%s", "HEAD", cwd=removal)
git("push", "-q", "origin", "remove-plan", cwd=removal)
git("push", "-q", "origin", "remove-plan:main", cwd=removal)  # the merge, as a rebase merge does it
git("worktree", "remove", removal, cwd=code)
print("### C14: the fast-forward pull")
git("pull", "--ff-only", cwd=code)
git("status", "--short", "--branch", cwd=code)
git("ls-files", ".agents", cwd=code)
print(".agents/changes exists in the main checkout:", (code / ".agents" / "changes").exists())
print("main == origin/main:", git("rev-parse", "main", "origin/main", cwd=code, quiet=True).split())
