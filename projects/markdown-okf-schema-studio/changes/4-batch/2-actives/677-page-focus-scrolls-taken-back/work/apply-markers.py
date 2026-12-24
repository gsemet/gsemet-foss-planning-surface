import io, sys

def edit(path, old, new):
    text = io.open(path, encoding="utf-8", newline="").read()
    if "\r\n" in text:
        old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
    if text.count(old) != 1:
        sys.exit(f"{path}: found {text.count(old)} of {old!r}")
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace(old, new))

edit("src/page/features/hostDialogs.ts", "  function closeDialog(): void {\n",
     "  // @implements_req SwRS-MDOKFSTUDIO-EMBED-022\n  function closeDialog(): void {\n")
edit("src/page/modules/findBar.ts", "    close() {\n      if (!opened || !bar) return;\n",
     "    // @implements_req SwRS-MDOKFSTUDIO-PREVIEW-041\n    close() {\n      if (!opened || !bar) return;\n")
