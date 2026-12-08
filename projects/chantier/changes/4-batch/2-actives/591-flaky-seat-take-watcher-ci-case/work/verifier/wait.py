"""Wait, bounded to 570 s, for a file a background run writes at its end."""

import sys
import time
from pathlib import Path

target = Path(sys.argv[1])
end = time.monotonic() + 570
while not target.is_file() and time.monotonic() < end:
    time.sleep(5)
print("written" if target.is_file() else "not yet")
