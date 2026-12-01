"""`order after <release> --note/--remove` on the copy of the live records keeps ended entries.
Needs compat.py beside it and its copy `k/h` (copy_live.py)."""
import json
from compat import record, run, clean

def entry():
    return next(c for c in record("h")["crs"] if c["id"] == "CR-524")

status = {c["id"]: c["status"] for c in record("h")["crs"]}
print("statuses:", " ".join(f"{k}={v}" for k, v in status.items()))
for args in (("--note", "CR-525"), ("--remove", "CR-515,CR-525")):
    print("before:", entry()["after"])
    print(chr(10).join(x for x in run("h", "order", "after", "CR-524", *args)[:3]))
    print("after: ", entry()["after"])
