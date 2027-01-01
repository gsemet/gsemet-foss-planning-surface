import sys
import time

seconds, code = int(sys.argv[1]), int(sys.argv[2])
start = time.time()
print("start", time.strftime("%H:%M:%S"), flush=True)
while time.time() - start < seconds:
    time.sleep(min(15, max(0, seconds - (time.time() - start))))
    print("alive", int(time.time() - start), flush=True)
print("end", time.strftime("%H:%M:%S"), "code", code, flush=True)
sys.exit(code)
