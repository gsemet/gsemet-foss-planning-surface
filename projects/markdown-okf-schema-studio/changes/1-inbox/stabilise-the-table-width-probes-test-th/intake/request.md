# Stabilise the table width probes test that fails on a slow machine

An unstable test came with the CR-729 change.

`test/page/widthVerdictsInChromium.test.ts`, "adds the probes of all tables before it reads one",
failed in `just check` and in 1 of 2 isolated reruns on Windows. Not proven: it may depend on the
exact sequence of two probes then two reads, so an extra layout pass changes it on a slow machine.

Fix it at its cause, on the test side unless the product turns out to be wrong. Test only, stacked on
top of the batch's stack, so it delays nothing.
