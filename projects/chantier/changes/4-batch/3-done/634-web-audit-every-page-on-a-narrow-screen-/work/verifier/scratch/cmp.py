import sys, os
from PIL import Image, ImageChops
a, b = sys.argv[1], sys.argv[2]
for f in sorted(os.listdir(a)):
    if not f.endswith('.png'): continue
    x, y = Image.open(os.path.join(a, f)).convert('RGB'), Image.open(os.path.join(b, f)).convert('RGB')
    if x.size != y.size: print(f, 'SIZE', x.size, y.size); continue
    d = ImageChops.difference(x, y).getbbox()
    n = sum(1 for p in ImageChops.difference(x, y).convert('L').getdata() if p > 16) if d else 0
    print(f, 'same' if not d else f'diff bbox={d} px>16={n}')
