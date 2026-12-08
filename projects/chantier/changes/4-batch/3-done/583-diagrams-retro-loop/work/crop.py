"""Render one region of a docs SVG, enlarged, to look at it.

Usage: python crop.py <svg> <out png> <profile folder> <x> <y> <width> <height> [scale]
"""

import pathlib
import re
import subprocess
import sys

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def main() -> None:
    svg, png, profile = (pathlib.Path(p).resolve() for p in sys.argv[1:4])
    x, y, width, height = (int(v) for v in sys.argv[4:8])
    scale = float(sys.argv[8]) if len(sys.argv) > 8 else 3
    source = svg.read_text(encoding="utf-8")
    head = re.search(r"<svg\b[^>]*>", source).group(0)
    new = re.sub(r'\swidth="[^"]*"', f' width="{int(width * scale)}"', head, count=1)
    new = re.sub(r'\sheight="[^"]*"', f' height="{int(height * scale)}"', new, count=1)
    new = re.sub(r'\sviewBox="[^"]*"', f' viewBox="{x} {y} {width} {height}"', new, count=1)
    copy = png.with_suffix(".svg")
    png.parent.mkdir(parents=True, exist_ok=True)
    copy.write_text(source.replace(head, new, 1), encoding="utf-8")
    subprocess.run(
        [
            CHROME,
            "--headless=new",
            "--disable-gpu",
            "--no-first-run",
            "--hide-scrollbars",
            "--force-device-scale-factor=1",
            f"--user-data-dir={profile}",
            f"--window-size={int(width * scale)},{int(height * scale)}",
            "--default-background-color=FFFFFFFF",
            f"--screenshot={png}",
            copy.as_uri(),
        ],
        check=False,
        capture_output=True,
        timeout=90,
    )
    copy.unlink()
    print(png)


if __name__ == "__main__":
    main()
