import sys
from pathlib import Path

p = Path(sys.argv[1]) / "skills/chantier/scripts/cli/tests/test_help_topics.py"
raw = p.read_bytes().decode("utf-8")
crlf = "\r\n" in raw
text = raw.replace("\r\n", "\n")
old = "# `demo` topic's offers, restack and record, and the lines of the cards that name them.\nTOPICS_TOTAL = 382_900\nREFERENCES_TOTAL = 722_800\n"
new = (
    "# `demo` topic's offers, restack and record, and the lines of the cards that name them.\n"
    "# CR-671 raised both, to the next 100 bytes, by the lines on a study or pruning CR in a stack.\n"
    "TOPICS_TOTAL = 383_100\nREFERENCES_TOTAL = 723_200\n"
)
assert text.count(old) == 1
text = text.replace(old, new)
if crlf:
    text = text.replace("\n", "\r\n")
p.write_bytes(text.encode("utf-8"))
