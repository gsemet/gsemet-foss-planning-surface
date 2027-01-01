import sys
from pathlib import Path
(Path(__file__).parent / "urls.txt").write_text(f"a={sys.argv[1]}\no={sys.argv[2]}\n")
