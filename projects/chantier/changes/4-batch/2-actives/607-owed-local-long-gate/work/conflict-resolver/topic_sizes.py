"""Print every help topic whose printed size differs from its figure in test_help_topics.py."""

import contextlib
import io
import sys

sys.path.insert(0, sys.argv[1])  # the CLI's tests folder

import conftest  # noqa: E402, F401
import test_help_topics as t  # noqa: E402

from chantier.cli import main  # noqa: E402

for name in t.load_topics():
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = main(["help", name, "--host", "claude"])
    size = len(("\n".join(out.getvalue().splitlines()) + "\n").encode("utf-8"))
    if code or size != t.TOPIC_BYTES[name]:
        print(name, "printed", size, "figure", t.TOPIC_BYTES[name], "code", code)
print("done")
