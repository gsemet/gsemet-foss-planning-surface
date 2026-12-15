"""Wait at most S seconds for job <tag>; say whether it finished."""
import pathlib, sys, time
tag, limit = sys.argv[1], float(sys.argv[2])
done = pathlib.Path(__file__).with_name(tag + ".done")
end = time.time() + limit
while time.time() < end and not done.exists():
    time.sleep(1)
print("FINISHED" if done.exists() else "still running")
