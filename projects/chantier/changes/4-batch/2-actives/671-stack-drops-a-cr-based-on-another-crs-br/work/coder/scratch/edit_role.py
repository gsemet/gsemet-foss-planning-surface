p = "scenario/run_scenario.py"
s = open(p, "rb").read()
def swap(old, new):
    global s
    old, new = old.replace("\n", "\r\n").encode(), new.replace("\n", "\r\n").encode()
    assert s.count(old) == 1, old
    s = s.replace(old, new)
swap('''    role = {"stack": "stack-driver", "release": "release-driver"}.get(kind, "cr-driver")
''', '''    role = {"stack": "stack-driver", "release": "release-driver",
            "study": "study-driver"}.get(kind, "cr-driver")
''')
swap('''    if role == "release-driver":
        check(''', '''    if role in ("release-driver", "study-driver"):  # roles that write nothing by their role
        check(''')
swap('''    archive path when `take` printed an `archive:` line, and its `Rewrites:` line the branch."""''',
     '''    archive path when `take` printed an `archive:` line, and its `Rewrites:` line the branch. A
    study driver gets no `writes:` line either."""''')
open(p, "wb").write(s)
