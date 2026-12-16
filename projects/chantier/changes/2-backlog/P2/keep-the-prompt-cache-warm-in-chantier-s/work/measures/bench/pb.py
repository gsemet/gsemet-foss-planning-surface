"""Minimal protobuf decoder: every varint of a blob with its field path."""
def varint(b, i):
    x = s = 0
    while True:
        c = b[i]; i += 1
        x |= (c & 127) << s; s += 7
        if c < 128:
            return x, i


def walk(b, path=()):
    i, out = 0, []
    while i < len(b):
        key, i = varint(b, i)
        f, w = key >> 3, key & 7
        if not f:
            raise ValueError
        if w == 0:
            v, i = varint(b, i); out.append((path + (f,), v))
        elif w == 1:
            i += 8
        elif w == 5:
            i += 4
        elif w == 2:
            n, i = varint(b, i)
            chunk = b[i:i + n]; i += n
            if len(chunk) != n:
                raise ValueError
            try:
                out += walk(chunk, path + (f,))
            except (ValueError, IndexError):
                if len(chunk) < 80 and chunk.isascii():
                    out.append((path + (f,), chunk.decode("ascii", "replace")))
        else:
            raise ValueError
    return out
