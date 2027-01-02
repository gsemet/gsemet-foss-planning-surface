"""Put the restack pass on top of verify.md and keep the earlier passes below it."""

import pathlib
import re
import sys

path = pathlib.Path(sys.argv[1])
old = path.read_text(encoding="utf-8")
body = old[old.index("## Delta pass at 5d02648"):]
# The earlier claim lines must not read as claims of this head.
body = re.sub(r"(?m)^(C\d+) ", r"Earlier \1 ", body)
new = pathlib.Path(sys.argv[2]).read_text(encoding="utf-8")
path.write_text(new.rstrip("\n") + "\n\n" + body, encoding="utf-8", newline="\n")
