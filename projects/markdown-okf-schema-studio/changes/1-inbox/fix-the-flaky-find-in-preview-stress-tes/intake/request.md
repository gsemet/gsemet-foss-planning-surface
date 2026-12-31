# Fix the flaky find-in-preview stress test

# Fix the flaky find-in-preview stress test

After 1.19.0. `stress (1)`, scenario find-in-preview, fails now and then with "locator.getAttribute: Frame was detached". Diagnosed as a test defect, also present on main. Diagnosis: `work/debugger/diagnosis-stress-find.md` in the CR-756 folder.
