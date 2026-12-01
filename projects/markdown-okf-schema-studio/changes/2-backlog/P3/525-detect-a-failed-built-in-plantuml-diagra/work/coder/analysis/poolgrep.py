"""python -B poolgrep.py REGEX: string pool entries that match a regular expression."""
import json
import re
import sys

sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
import bundle  # noqa: E402

for index, value in enumerate(bundle.pool()):
    if re.search(sys.argv[1], value):
        print(index, json.dumps(value)[:150])
