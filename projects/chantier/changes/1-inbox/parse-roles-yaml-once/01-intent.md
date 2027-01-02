# Parse roles.yaml once in the CLI

The CLI parses roles.yaml again at every call. Parse it once. Commands and tests get faster with the same behaviour. This is part 1 of the specification of speed-up-slow-tests as first written (../speed-up-slow-tests/03-change-spec.md: take its part 1, its new tests, its evidence C7, C9, C10 and the `just test` times).
