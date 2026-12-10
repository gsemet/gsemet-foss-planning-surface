# A checkout's plugin build will not import under Python 3.18

The plugin build of a git checkout (CR-568) puts the checkout on Python's path with an `import sys; sys.path.append(...)` line in a `.pth` file. CR-568's Driver reports that Python 3.18 will ignore such `import` lines, so that build would then fail to import. Not checked by the Chief of Staff.

The Driver's suggestion: a plain path line when the path is ASCII. Study the claim first, and what a non-ASCII path needs.

Not urgent: it matters only once the CLI runs under Python 3.18. CR-568 goes on as specified, with this named in its Known gaps (the Chief of Staff's choice, taken for the owner, 2026-12-03). Not started.
