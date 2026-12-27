"""Print PNG screenshots whose pixels include Abyss theme backgrounds, with their most frequent colour.

Usage: python -I png_dominant.py <directory> [<directory> ...]
Reads 8-bit RGB/RGBA non-interlaced PNG files with the standard library only.
"""
import collections
import pathlib
import struct
import sys
import zlib

ABYSS = {(0x00, 0x0C, 0x18): "editor.background", (0x06, 0x0B, 0x24): "sideBar/activity",
         (0x1C, 0x1C, 0x2A): "tab/inactive", (0x10, 0x19, 0x2C): "statusBar"}


def rows(data):
    offset, idat, header = 8, b"", None
    while offset < len(data):
        length, kind = struct.unpack(">I4s", data[offset:offset + 8])
        body = data[offset + 8:offset + 8 + length]
        if kind == b"IHDR":
            header = struct.unpack(">IIBBBBB", body)
        elif kind == b"IDAT":
            idat += body
        offset += 12 + length
    width, height, depth, colour, _, _, interlace = header
    if depth != 8 or colour not in (2, 6) or interlace:
        return
    channels = 3 if colour == 2 else 4
    stride = width * channels
    raw = zlib.decompress(idat)
    previous = bytearray(stride)
    for y in range(height):
        start = y * (stride + 1)
        mode, line = raw[start], bytearray(raw[start + 1:start + 1 + stride])
        for i in range(stride):
            left = line[i - channels] if i >= channels else 0
            up = previous[i]
            corner = previous[i - channels] if i >= channels else 0
            if mode == 1:
                line[i] = (line[i] + left) & 255
            elif mode == 2:
                line[i] = (line[i] + up) & 255
            elif mode == 3:
                line[i] = (line[i] + (left + up) // 2) & 255
            elif mode == 4:
                estimate = left + up - corner
                nearest = min((left, up, corner), key=lambda v: abs(estimate - v))
                line[i] = (line[i] + nearest) & 255
        previous = line
        if y % 8 == 0:
            yield [tuple(line[x:x + 3]) for x in range(0, stride, channels * 4)]


for root in sys.argv[1:]:
    files = sorted(pathlib.Path(root).rglob("*.png"))
    themes = collections.Counter()
    for path in files:
        counts = collections.Counter()
        for row in rows(path.read_bytes()):
            counts.update(row)
        if not counts:
            continue
        top = counts.most_common(1)[0][0]
        themes["#%02x%02x%02x" % top] += 1
        total = sum(counts.values())
        hits = {name: counts[c] * 100 // total for c, name in ABYSS.items() if counts[c] * 20 > total}
        if hits:
            print(path.name, hits)
    print(root.rsplit("/", 2)[-1], len(files), "png, dominant colours:", themes.most_common(8))
