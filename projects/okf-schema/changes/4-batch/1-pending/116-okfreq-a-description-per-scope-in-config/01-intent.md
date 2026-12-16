# okfreq: title, description and order per scope in config.yml

Readers and agents know what each scope holds. The project says it once, in the bundle's `config.yml`, and the reports and the site show it.

- For each scope: a title, a one-sentence description, its order, and "apart" for a scope shown apart from the others (such as Studio's `delivery`).
- Markdown OKF Studio can then drop its own list of 13 scopes.
- A scope that is not described shows its identifier, after the described ones, with no error or warning: today's projects change nothing.
- Describing a scope that does not exist is reported by `okfreq lint`.

Origin: the Griller of markdown-okf-schema-studio (description), widened by the user's answers studio-share-Q2 and Q7.
