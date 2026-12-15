"""Block for N seconds (stands for one foreground command)."""
import sys, time
time.sleep(float(sys.argv[1]))
print(f"waited {sys.argv[1]}s")
