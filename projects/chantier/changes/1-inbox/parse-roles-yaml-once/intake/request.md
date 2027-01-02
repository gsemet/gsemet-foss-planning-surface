# Parse roles.yaml once in the CLI

Parse roles.yaml once in the CLI.

Split from 1-inbox/speed-up-slow-tests (its part 1) by the Site Manager, on its spec critic's bundle finding. `_data` in skill_roles.py parses roles.yaml again at every call; with a throwaway cache the whole suite on the user's Windows machine went from 595.9 s to 341.0 s (one run each, 5623 passed, 39 skipped both times). The user's answer ci-Q6 allows the change in the CLI's own code.
