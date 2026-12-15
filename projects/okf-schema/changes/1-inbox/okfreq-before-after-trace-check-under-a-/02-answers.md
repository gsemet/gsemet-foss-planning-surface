# Answers

## Series 1

- Mapping input: an explicit JSON/YAML file, old requirement ID -> new ID (several old IDs may map to one new ID).
- Form: a new `okfreq` command taking two `okfreq trace --json` outputs (before, after) and the mapping; it reports OK or lists the differences, with an exit code.
- Compared per requirement: sets of implementing, testing and accepting files; marker counts per verb; scenario fragments (`#S<n>`); requirements that appear or disappear outside the mapping.
