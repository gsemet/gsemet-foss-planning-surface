# Answers (Chief of Staff, autonomous)

1. Only `checkbox-toggle`. The shared `waitForRender` is a separate later CR.
2. 30 s for the first wait, as in the acceptance tests' `waitForShownPreview`.
3. No timing log; skip.
4. 30 stress rounds of `checkbox-toggle` alone.
5. Close the BLOCK-058 Known issue in this CR if the stress run is green.
