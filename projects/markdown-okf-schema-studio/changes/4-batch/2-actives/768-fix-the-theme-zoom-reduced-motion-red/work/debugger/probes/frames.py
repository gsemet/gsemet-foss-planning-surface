# Extract, from downloaded job logs, the failed step and its webview frames (ids only, no paths).
# Usage: python -I frames.py <folder of job-<id>.log>
import pathlib
import re
import sys

for log in sorted(pathlib.Path(sys.argv[1]).glob("job-*.log")):
    text = log.read_text(encoding="utf-8", errors="replace")
    failed = re.search(r"STEP failed: (\S+)", text)
    if failed is None:
        continue
    before = text[: failed.start()]
    step = failed.group(1)
    nth = len(re.findall(r"STEP start: ", before))
    version = re.search(r"vscode-linux-x64-(\d+\.\d+\.\d+)", text)
    hidden = "kept: hidden" in text
    roots = sorted(set(re.findall(r'"root":\{"version":"(\d+)","requestId":"(\d+)"', text)))
    print(
        f"{log.stem} day={text.lstrip(chr(0xfeff))[:10]} step={step} step_number_in_window={nth} "
        f"vscode={version.group(1) if version else '?'} hidden_frame={hidden}"
        + (f" frames(version,requestId)={roots}" if hidden else "")
    )
