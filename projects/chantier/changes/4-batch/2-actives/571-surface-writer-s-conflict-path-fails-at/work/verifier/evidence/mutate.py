import subprocess, sys
from pathlib import Path

base = Path(sys.argv[1])
w = base / "skills/chantier/scripts/cli/src/chantier/writer"
tests = "skills/chantier/scripts/cli/tests/"
cases = [
    ("join too broad", "episode.py",
     "return self.told is not None and self.told == self.stash_told",
     "return self.told is not None",
     tests + "test_writer_unmerged.py::test_a_hand_pop_after_an_unrelated_failed_step_tells_its_own_episode"),
    ("resumed told at precondition end", "episode.py",
     "            self.unmerged_over = not self._joined()\n",
     "            if not self._joined():\n                self._tell({'type': 'sync-resumed@1', 'after': 'blocked'})\n",
     tests + "test_writer_unmerged.py::test_a_resolved_hand_pop_is_told_resumed_only_once_a_cycle_completes"),
    ("no commit guard", "cycle.py", "if g.unmerged():  # the next", "if False:  # the next",
     tests + "test_writer_unmerged.py::test_a_push_refused_after_the_stash_conflict_commits_nothing_unmerged"),
    ("unmerged counted as staged", "cycle.py", " - set(look.unmerged)\n", "\n",
     tests + "test_writer_cycle.py::test_a_stash_git_cannot_reapply_blocks_at_once_and_is_never_touched"),
    ("no precondition", "blocking.py", "elif look.unmerged:", "elif False:",
     tests + "test_writer_unmerged.py::test_an_unmerged_file_is_never_published_and_blocks_until_resolved"),
]
for name, file, old, new, test in cases:
    path = w / file
    original = path.read_bytes()
    text = original.decode("utf-8").replace("\r\n", "\n")
    assert text.count(old) == 1, (name, old)
    path.write_bytes(text.replace(old, new).encode("utf-8"))
    try:
        run = subprocess.run(["uv", "run", "--locked", "--group", "dev", "pytest", "-q", "-p",
                              "no:cacheprovider", test], cwd=base, capture_output=True, text=True,
                             encoding="utf-8", errors="replace")
        tail = [x for x in run.stdout.splitlines() if x.startswith("FAILED") or " passed" in x or " failed" in x]
        print(f"{name}: exit {run.returncode}")
        for line in tail:
            print("   ", line[:220])
    finally:
        path.write_bytes(original)
