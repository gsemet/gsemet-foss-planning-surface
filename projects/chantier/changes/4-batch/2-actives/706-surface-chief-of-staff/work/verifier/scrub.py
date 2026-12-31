import re, sys
for name in sys.argv[1:]:
    text = open(name, encoding="utf-8", errors="replace").read()
    text = re.sub(r"C:[\\/]+Users[\\/]+[^\\/\s\"]+", "<home>", text)
    text = re.sub(r"C--Users-[A-Za-z0-9]+-", "C--Users-<user>-", text)
    text = re.sub(r"\?k=(?!<key>)[\w-]+", "?k=<key>", text)
    open(name, "w", encoding="utf-8", newline="\n").write(text)
