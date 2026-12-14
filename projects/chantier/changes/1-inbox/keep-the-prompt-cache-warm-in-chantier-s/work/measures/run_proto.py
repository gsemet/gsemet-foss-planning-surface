"""Prototype: start a command detached, then wait for it in bounded slices."""
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "run_proto.log")


def detached(args):
    kw = {"stdin": subprocess.DEVNULL, "stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL, "close_fds": True}
    if os.name == "nt":
        kw["creationflags"] = subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.CREATE_NO_WINDOW
    else:
        kw["start_new_session"] = True
    subprocess.Popen(args, **kw)


def job(seconds):
    with open(LOG, "w", encoding="utf-8") as f:
        for t in range(0, seconds, 5):
            f.write(f"t={t}s pid={os.getpid()}\n")
            f.flush()
            time.sleep(5)
        f.write("DONE exit=0\n")


def wait(slice_s):
    end = time.time() + slice_s
    while True:
        with open(LOG, encoding="utf-8") as f:
            last = (f.read().splitlines() or ["(empty)"])[-1]
        if last.startswith("DONE") or time.time() > end:
            print(("finished: " if last.startswith("DONE") else "still running: ") + last)
            return
        time.sleep(2)


mode, n = sys.argv[1], int(sys.argv[2])
if mode == "job":
    job(n)
elif mode == "launch":  # intermediate process: starts the job and exits at once
    detached([sys.executable, os.path.abspath(__file__), "job", str(n)])
elif mode == "start":
    if os.path.exists(LOG):
        os.remove(LOG)
    detached([sys.executable, os.path.abspath(__file__), "launch", str(n)])
    while not os.path.exists(LOG):
        time.sleep(0.5)
    wait(30)
else:
    wait(n)
