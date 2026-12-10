"""Print every help topic and brief whose size at the tree differs from its test figure.

Argument: the CLI's tests folder in the worktree."""

import contextlib
import io
import sys

sys.path.insert(0, sys.argv[1])
sys.dont_write_bytecode = True

from test_help_topics import TOPIC_BYTES, load_topics, main  # noqa: E402

for name in sorted(load_topics()):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = main(["help", name, "--host", "claude"])
    size = len(("\n".join(buf.getvalue().splitlines()) + "\n").encode("utf-8"))
    figure = TOPIC_BYTES.get(name)
    if code or size != figure:
        print(f"{name}: printed {size}, figure {figure}, exit {code}")
print("checked topics:", len(load_topics()))
