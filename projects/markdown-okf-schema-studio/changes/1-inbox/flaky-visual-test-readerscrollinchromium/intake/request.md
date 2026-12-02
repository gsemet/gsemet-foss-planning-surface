# Flaky visual test readerScrollInChromium misses its one-frame window

The visual test `test/page/readerScrollInChromium.test.ts` (added by CR-532) failed once on main, in run 46893033237 (push of 635af780, visual part 1, 2026-12-02), and passed on the rerun of the failed job, with no code change. It had passed on three earlier main runs.

Failure: "the key reached the page after the hold started". The probe trace: settle-run@0, scroll@200, layout@200+1pending (379 ms), key@200+1pending (382 ms), scroll@725+1pending (394 ms), settle-run@725 (395 ms), hold-start@725 (398 ms)... The key arrived while the page was still held, but the settling pass ran before the key's scroll, so the run missed the one-frame window the test depends on.

To do: make the test hit its window on every run, or detect a missed window and retry the run inside the test, so it stops depending on the timing of the CI machine. Keep the requirement it proves (CR-532) intact.
