"""loop.py TEST NODE RUNS LOG [BURNERS] : run one test RUNS times, under BURNERS busy processes."""
import subprocess, sys, time
test, node, runs, log = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
burners = int(sys.argv[5]) if len(sys.argv) > 5 else 0
procs = [subprocess.Popen([sys.executable, "-c", "while True: pass"]) for _ in range(burners)]
fails = 0
try:
    with open(log, "w", encoding="utf-8") as out:
        for i in range(1, runs + 1):
            r = subprocess.run([sys.executable, "-m", "pytest", f"{test}::{node}", "-q", "-x", "-p", "no:cacheprovider"], capture_output=True, text=True)
            ok = r.returncode == 0
            fails += not ok
            out.write(f"run {i}: {'pass' if ok else 'FAIL'}\n")
            if not ok:
                out.write(r.stdout[-1500:] + "\n")
            out.flush()
        out.write(f"TOTAL runs={runs} failures={fails} burners={burners}\n")
finally:
    for p in procs: p.terminate()
