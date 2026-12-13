import collections, hashlib, re, sys, zipfile
def listing(p):
    z = zipfile.ZipFile(p)
    return {i.filename: hashlib.sha256(z.read(i)).hexdigest() for i in z.infolist() if not i.is_dir()}
def norm(n):  # strip the build's content hash of a chunk name (8 upper-case letters and digits)
    return re.sub(r"(?<=[-])[A-Z0-9]{8}(?=\.js$)", "<hash>", n)
a, b = listing(sys.argv[1]), listing(sys.argv[2])
na, nb = collections.Counter(map(norm, a)), collections.Counter(map(norm, b))
print("files base:", len(a), "head:", len(b))
print("names differ after hash normalisation (base minus head):", dict(na - nb))
print("names differ after hash normalisation (head minus base):", dict(nb - na))
print("unhashed names identical:", sorted(k for k in a if k == norm(k)) == sorted(k for k in b if k == norm(k)))
print("same name, different content (not hash-named):", sorted(k for k in a if k in b and a[k] != b[k]))
