# Verify CR-640 (pass 4, delta c10e98c to 96ee895)
Result: VERIFIED
Head: 96ee89556651f356a306ed04e7cad067e4867526
open: none
Not judged: PR description (not given). Heavy CI run 50539972560 not waited (per prompt).

## Claims judged at 96ee895
- D1. `git diff c10e98c 96ee895 --stat` -> 4 files: the three PNGs and release-notes.md (+9 -1). Nothing else. pass.
- D2. `just release-notes-check` at 96ee895 -> `release-notes: docs/releases-notes/2026-12-18-v1.18.0/release-notes.md ok`. pass.
- D3. `git lfs ls-files` lists the three new PNGs (LFS). `file`: canvas-studio-beside-editor 1200x600, canvas-copilot-reply-in-thread 1200x567, thread-source-in-markdown 1200x433. Links are relative `<img src="name.png">` to files in the folder. pass.
- D4. Look (each opened once): image 1 shows only the relative path out/demo-velopulse-plan.md, no username or home. Image 2: comment author masked (blurred lines, black bar), only "Copilot" legible, no path or home. Image 3: comment name masked (grey box), ids and dates only. pass.
- D5. Markdown from the diff: image 1 replaces the TODO in the Copilot canvas section; image 2 follows its sentence; image 3 follows its sentence in the CFM section. `grep -n TODO release-notes.md` -> empty. Alt texts are full sentences. pass.
- D6. Other claims carried from c10e98c: the diff touches only the three insertions and the TODO line. Old claim 3 "placeholder remains" is now resolved by image 1.
- Wording: none.

## Claims judged at c10e98c (carried)

- 1. `just release-notes-check` -> `release-notes: docs/releases-notes/2026-12-18-v1.18.0/release-notes.md ok`. pass.
- 2. Perf figures: grep in docs/performance/2026-12-20-performance-analysis.md finds each as a median: before (12-11 column) 5707, 5102, 2983, 1281, 420; after 1739.5, 318.8, 242.2, 219.9, 227.2; 108.5 (500 kB keystroke, line 165), 310 and 319 (toggle, leave), 2174.7/546.9/941.4 (thread rows). Table rows and chart bars carry exactly these values (chart opened: title "2 MB document with 400 comment threads ... one run", legend 2026-12-11 / 2026-12-20, no username or path). Machine named (Ryzen 7 7800X3D, 31 GB, Windows 11 Home); "not repeated" stated; "11 of the 16 launches" matches report line 118; 400 threads matches line 139. grep for gaeta|Users|/home|C:\ in notes and tweet: only the GaetanSemet marketplace publisher id (not the username). pass.
- 3. Copilot limits sentence matches docs/copilot-canvas.md line 12 (macOS verified; Windows and Linux need platform runs); screenshot placeholder is `<!-- TODO screenshot ... -->` (notes line 60), no image link. pass. Placeholder remains: owner to provide the picture.
- 4. Known issues: six CR-642 gaps (DELIV-001 S1, S3/DELIV-011 S2, DELIV-014 S3, DELIV-036 S2, DELIV-008 S4) in For contributors plus a Known issue line; canvas marketplace install (two places); CR-650 gaps (load, no profile, one run, compose/save over limit, symlink refusal untested, manual dispatch). Count: `git rev-list --no-merges --grep='^chore: version' --invert-grep --count v1.17.0..HEAD^` = 92; notes header "92 changes". `just changelog-refs origin/main --skip-missing` -> "No line to update"; `git status --short` clean. pass.
- 5. tweet.md: 5.7 s to 1.7 s matches 5707 to 1739.5, says one measured run and still slower than wanted; CFM and grips consistent with notes. pass.
- Images: only performance-before-after.png is new (`git diff --stat 568e63a5 HEAD -- docs/releases-notes`); opened, no username or home. The other four carried from 568e63a (unchanged).
- Carried from 568e63a: version 1.18.0 files, unsigned commit message "chore: version 1.18.0", other claims, unchanged by the delta.
- Limit: the report's figures are one unrepeated run; the notes say so.

# Earlier passes
Pass 1 (0e2dd35): NOT VERIFIED, sub count 84 vs 85, fixed. Pass 2 (568e63a): VERIFIED, count 85 and heading fixed; version 1.18.0 in package.json, package-lock.json, plugin manifests; CHANGELOG `## 1.18.0 - 2026-12-18`; PR 752 draft.
