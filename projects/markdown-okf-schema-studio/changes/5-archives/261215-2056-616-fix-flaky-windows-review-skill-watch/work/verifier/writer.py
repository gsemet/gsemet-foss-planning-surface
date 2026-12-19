import os, subprocess, sys, tempfile, time
from pathlib import Path
watch = sys.argv[1]
d = Path(tempfile.mkdtemp(dir=sys.argv[2]))
f = d / "doc.md"; f.write_bytes(b"# T\n\nFirst.\n")
mark = d / "mark"
env = dict(os.environ, WRITER_MARK=str(mark))
p = subprocess.Popen([sys.executable, watch, str(f), "--state-dir", str(d/"state"), "--delay","0.5","--interval","0.1","--timeout","5"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=env)
while not mark.exists():
    time.sleep(0.01)
f.write_bytes(b"# T\n\nSecond, saved during start.\n")  # the watcher has read the file and is paused
out, err = p.communicate(timeout=60)
print("exit", p.returncode); print(out); print(err)
