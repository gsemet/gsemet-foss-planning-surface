"""Self-slicing command: runs a simulated job of N seconds; each call waits at most SLICE seconds, then asks to be run again."""
import pathlib, subprocess, sys, time
seconds, tag = sys.argv[1], sys.argv[2]
SLICE = 100
here = pathlib.Path(__file__).parent
done, started = here / (tag + ".done"), here / (tag + ".started")
if not started.exists():
    started.write_text("1")
    done.unlink(missing_ok=True)
    flags = 0x00000008 | 0x00000200 if sys.platform == "win32" else 0
    subprocess.Popen([sys.executable, str(here / "job.py"), seconds, tag], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL, creationflags=flags, close_fds=True)
end = time.time() + SLICE
while time.time() < end and not done.exists():
    time.sleep(1)
if done.exists():
    print("check finished, exit=0")
else:
    print(f"check still running (waited {SLICE} s). Run the same command again to keep waiting.")
