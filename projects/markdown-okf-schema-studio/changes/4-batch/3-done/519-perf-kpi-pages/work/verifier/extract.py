"""Extract downloaded artifact zips (untrusted data): python -I extract.py <zip> <empty destination folder>."""
import os
import sys
import zipfile

source, destination = sys.argv[1], os.path.abspath(sys.argv[2])
os.makedirs(destination)
long_root = "\\\\?\\" + destination
count = 0
with zipfile.ZipFile(source) as archive:
    for info in archive.infolist():
        name = info.filename
        parts = name.split("/")
        if name.startswith("/") or ".." in parts or ":" in name or "\\" in name:
            raise SystemExit(f"refused entry: {name}")
        if info.is_dir():
            continue
        target = os.path.join(long_root, *parts)
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with archive.open(info) as reader, open(target, "wb") as writer:
            writer.write(reader.read())
        count += 1
print(f"{os.path.basename(source)}: {count} files")
