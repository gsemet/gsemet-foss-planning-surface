"""Print BOM, CR, final newline and UTF-8 facts of the files given as arguments."""

import pathlib
import sys

for name in sys.argv[1:]:
    data = pathlib.Path(name).read_bytes()
    try:
        data.decode("utf-8")
        utf8 = "ok"
    except UnicodeDecodeError as error:
        utf8 = f"bad ({error})"
    print(f"{name} first3={data[:3].hex()} cr={data.count(13)} last={data[-1:].hex()} utf8={utf8}")
