"""Parse docs SVGs as XML and render each in headless Chrome to a PNG.

Usage: python render.py <docs folder> <out folder> <profile folder> <name>...
"""

import pathlib
import subprocess
import sys
import xml.etree.ElementTree as ET

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def main() -> int:
    docs, out, profile = (pathlib.Path(p).resolve() for p in sys.argv[1:4])
    out.mkdir(parents=True, exist_ok=True)
    failed = 0
    for name in sys.argv[4:]:
        svg = docs / f"{name}.svg"
        root = ET.parse(svg).getroot()
        width, height = int(root.get("width")), int(root.get("height"))
        box = root.get("viewBox").split()
        if (int(box[2]), int(box[3])) != (width, height):
            print(f"{name}: viewBox {box} differs from {width}x{height}")
        png = out / f"{name}.png"
        png.unlink(missing_ok=True)
        subprocess.run(
            [
                CHROME,
                "--headless=new",
                "--disable-gpu",
                "--no-first-run",
                "--hide-scrollbars",
                "--force-device-scale-factor=1",
                f"--user-data-dir={profile}",
                f"--window-size={width},{height}",
                "--default-background-color=FFFFFFFF",
                f"--screenshot={png}",
                svg.as_uri(),
            ],
            check=False,
            capture_output=True,
            timeout=90,
        )
        if png.is_file():
            print(f"{name}: XML ok, {width}x{height}, rendered")
        else:
            print(f"{name}: XML ok, render FAILED")
            failed += 1
    return failed


if __name__ == "__main__":
    sys.exit(main())
