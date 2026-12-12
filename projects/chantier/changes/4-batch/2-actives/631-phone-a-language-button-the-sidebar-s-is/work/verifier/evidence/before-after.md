Before (base bcf51c12) and after (head 5377c0b), demo, clock fixed, 390x844 touch emulation, made-up paths.
- phone-en-before_bcf51c12.png / phone-en-after5377c0b.png: Home, English; after shows an "English" button at the end of the top bar.
- phone-fr-before_bcf51c12.png / phone-fr-after5377c0b.png: Home, French (before by ?lang=fr, after by a tap on the new button); after shows "Francais".
Reproduce: uv run --script work/verifier/probe.py <checkout> <out> <tag>
No username or home folder visible in any of the four (looked at each).
