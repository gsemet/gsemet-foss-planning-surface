"""A background job of N seconds; marks <tag>.done when finished."""
import pathlib, sys, time
seconds, tag = float(sys.argv[1]), sys.argv[2]
done = pathlib.Path(__file__).with_name(tag + ".done")
done.unlink(missing_ok=True)
time.sleep(seconds)
done.write_text("exit=0", encoding="utf-8")
print(f"job {tag} finished exit=0")
