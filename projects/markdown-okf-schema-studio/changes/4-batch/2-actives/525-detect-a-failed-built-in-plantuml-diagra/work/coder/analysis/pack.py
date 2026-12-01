"""Every picture of a probe run in one compressed file, byte-stable between identical runs.

Usage: python -I -B pack.py <results folder> <out .jsonl.gz>

One JSON line per picture, sorted by key: {"key": "<case id>@<mode>", "svg": "<the SVG string>"}.
The pictures are those of the first of the two runs, as the preview received them.
"""
import gzip
import json
import pathlib
import sys

results = pathlib.Path(sys.argv[1])
renders = json.loads((results / "results.json").read_text(encoding="utf-8"))["renders"]
with open(sys.argv[2], "wb") as target:
    with gzip.GzipFile(filename="", mode="wb", fileobj=target, compresslevel=9, mtime=0) as packed:
        for key in sorted(renders):
            if renders[key]["sha256"] is None:
                continue
            identifier, mode = key.rsplit("@", 1)
            svg = (results / "svg" / f"{identifier}.{mode}.svg").read_bytes().decode("utf-8")
            packed.write((json.dumps({"key": key, "svg": svg}) + "\n").encode("utf-8"))
