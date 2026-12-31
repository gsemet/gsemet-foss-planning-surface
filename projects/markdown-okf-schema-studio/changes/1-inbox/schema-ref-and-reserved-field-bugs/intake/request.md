# Schema ref and reserved field bugs

# Fix two older bugs listed in the known gaps of PR #921

After 1.19.0. Found while carrying the Dependabot updates, not fixed; details in the body of PR #921.

1. A cross-file `$ref` in a schema resolves to nothing.
2. A field with a reserved name in the tooltip or preview field lists is not shown.
