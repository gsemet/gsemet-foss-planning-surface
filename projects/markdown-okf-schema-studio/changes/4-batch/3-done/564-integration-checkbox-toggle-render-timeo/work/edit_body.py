import pathlib, sys

path = pathlib.Path(sys.argv[1])
text = path.read_text(encoding="utf-8")
edits = [
    ("""  those too, checked in the code and in a local VS Code window.""",
     """  those too, checked in the code and passed in the 30 CI rounds at 46d9340."""),
    ("""  that lookup is now time-limited (commit `fef0731e`), so that hang cannot recur as such.""",
     """  that lookup is now time-limited (the step has used the bounded lookup since commit `e05f0b51`),
  so that hang cannot recur as such."""),
    ("""- [x] Local gates: `just check`, all 15 steps pass at 46d9340""",
     """- [x] Local gates: `just preflight` passes on Windows at 46d9340 (`just check`, all 15 steps, and
      the security stage); an earlier run had one timing failure in an untouched render worker test"""),
    ("""- [ ] CI green: including a heavy run with 30 rounds of the step alone""",
     """- [ ] CI green: at 46d9340 the heavy run is green on its first attempt, with 30 of 30 rounds of the
      step alone and the three integration jobs; the pull request run is red in `viewer-graph`
      (three attempts), on a site layout test this change does not touch"""),
    ("""  the host-only wait; it does not check the 30 s and 10 s bounds that the requirement note states.""",
     """  the host-only wait; it does not check the 30 s and 10 s bounds that the requirement note states.
- The `viewer-graph` job of the pull request is red: the test of the README picture table times out
  loading its page, while the same job passed at the same commit in the heavy run.
- The local gate ran on Windows only, where the real-window stages are skipped."""),
]
for old, new in edits:
    assert text.count(old) == 1, old
    text = text.replace(old, new)
path.write_text(text, encoding="utf-8", newline="\n")
