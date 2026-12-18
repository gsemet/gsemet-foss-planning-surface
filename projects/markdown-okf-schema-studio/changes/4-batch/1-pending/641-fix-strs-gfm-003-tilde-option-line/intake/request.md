# Fix the stale tilde option line of StRS-MDOKFSTUDIO-GFM-003

After CR-635 and CR-639 (merged), the Path S1 option line of the approved requirement
StRS-MDOKFSTUDIO-GFM-003 still says "a single tilde pair and tildes in code stay literal".
That is false since CR-635 (`~x~` strikes).
