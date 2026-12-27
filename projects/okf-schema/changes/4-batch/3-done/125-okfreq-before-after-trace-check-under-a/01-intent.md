# okfreq: before/after trace check under a mapping

Add a new `okfreq` command that compares two `okfreq trace --json` outputs under an old-ID -> new-ID mapping file and proves, per requirement, that nothing was lost by a renumbering: same implementing, testing and accepting files, same marker counts per verb, same scenario fragments, and no requirement appearing or vanishing outside the mapping.

Origin: request from the Griller of markdown-okf-schema-studio (large real bundle, 1,336 requirement files); not urgent.
