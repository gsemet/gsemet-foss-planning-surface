"""Remove one throwaway folder of this pass (read-only git objects and long paths included).

Usage: python -I ev3_clean.py <folder>   The folder must be `w`, directly under a `work/scratch`.
"""

import os
import shutil
import stat
import sys
from pathlib import Path

folder = Path(sys.argv[1]).resolve()
assert folder.name == "w" and folder.parent.name == "scratch", folder
assert folder.parent.parent.name == "work", folder


def retry(function, path, _error):
    os.chmod(path, stat.S_IWRITE)
    function(path)


if folder.exists():
    shutil.rmtree("\\\\?\\" + str(folder) if os.name == "nt" else folder, onexc=retry)
print("removed" if not folder.exists() else "STILL THERE")
