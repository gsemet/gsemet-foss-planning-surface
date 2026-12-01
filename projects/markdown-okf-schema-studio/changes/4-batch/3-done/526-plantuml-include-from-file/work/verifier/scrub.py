"""CR-526 Verifier: replaces the account name by <user> in the Verifier's own text files, then reports hits.

usage: python -I scrub.py <folder>
"""
import getpass
import io
import os
import re
import sys

root = sys.argv[1]
name = re.compile(re.escape(getpass.getuser().encode()), re.IGNORECASE)
for folder, _, files in os.walk(root):
    for file in files:
        path = os.path.join(folder, file)
        data = io.open(path, "rb").read()
        hits = len(name.findall(data))
        if not hits:
            continue
        shown = os.path.relpath(path, root).replace("\\", "/")
        if file.lower().endswith((".png", ".jpg")):
            print(f"{shown}: {hits} hits in an image, left as is: look at it")
            continue
        io.open(path, "wb").write(name.sub(b"<user>", data))
        print(f"{shown}: {hits} replaced")
left = sum(len(name.findall(io.open(os.path.join(f, n), "rb").read())) for f, _, ns in os.walk(root) for n in ns)
print(f"hits left under the folder: {left}")
