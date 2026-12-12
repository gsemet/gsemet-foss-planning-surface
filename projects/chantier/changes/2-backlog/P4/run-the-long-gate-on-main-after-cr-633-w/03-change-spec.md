# Run the long gate on main after CR-633 (waived)

## Goal
After CR-633 merges, run the long gate on main's head and report the result, so the gate the user waived for CR-633 is not lost.

## What changes
Nothing in the repository. A Driver (or the Chief of Staff) runs `just scenario` through the pipeline's `scenario` job on main (ubuntu) and `chantier gate <cr> scenario` locally (Windows), and reports green or red. A red result is filed as a CR of its own.

## Evidence
The green `scenario` job at main's head after CR-633's merge, and the local Windows run's result, quoted in the hand-back.

## Out of scope
Any fix; any change to CR-633.
