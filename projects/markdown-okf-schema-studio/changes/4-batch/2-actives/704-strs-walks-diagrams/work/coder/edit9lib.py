import io, sys

def sub(path, old, new, count=1):
    t = io.open(path, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in t else "\n"
    old = old.replace("\n", nl)
    new = new.replace("\n", nl)
    if t.count(old) != count:
        sys.exit(f"{path}: expected {count} of {old!r}, found {t.count(old)}")
    io.open(path, "w", encoding="utf-8", newline="").write(t.replace(old, new))

M = "// @tests_req SwRS-MDOKFSTUDIO-DIAG-"

def m(*ids, indent=""):
    return "".join(f"{indent}{M}{i}\n" for i in ids)

