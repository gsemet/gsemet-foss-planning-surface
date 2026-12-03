# Vertical scroll step per frame of a clip's MP4: the shift that best aligns the Studio half of two consecutive frames.
import subprocess, sys
W, H = 40, 620
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-vf", "crop=1100:620:0:0,scale=40:620:flags=area,format=gray", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
frames = [raw[i:i + W * H] for i in range(0, len(raw), W * H)]
def cost(a, b, d):
    n = (H - d) * W
    return sum(abs(x - y) for x, y in zip(a[d * W:], b[:n])) / n
steps = []
for i in range(94, 116):
    a, b = frames[i - 1], frames[i]
    best = min(range(0, 300), key=lambda d: cost(a, b, d))
    steps.append((i, best))
moving = [i for i, s in steps if s > 1]
still = [i for i, s in steps if moving and moving[0] < i < moving[-1] and s <= 1]
print("steps", " ".join(f"{i}:{s}" for i, s in steps))
print("still mid-scroll", [(i, round(i / 24, 2)) for i in still], "largest", max(s for _, s in steps), "total", sum(s for _, s in steps if s > 1))
