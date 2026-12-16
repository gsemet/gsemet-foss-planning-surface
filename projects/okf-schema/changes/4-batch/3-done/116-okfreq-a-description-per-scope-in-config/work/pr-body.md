## Description

Each scope of a requirements bundle can now say what it holds. `config.yml` accepts three optional keys per scope: `title` (plain text), `description` (one sentence of inline Markdown) and `apart` (show the scope in its own "Other areas" list). Readers of the site and agents that must place a requirement see the title and the sentence instead of a bare identifier, and the file order of the entries sets the order everywhere. A project that describes no scope sees no difference.

- `okfreq lint` and `okfreq validate` report `W005` (warning, exit code unchanged) for a described scope that no requirement uses, naming a near match that differs only by letter case. A wrong value (empty title or description, non-boolean `apart`) is an error.
- The HTML reports (site and one page) show titles, converted descriptions, the separate list and a neutral colour `#78716c` for scopes shown apart. Raw HTML in a description is shown as text; only `http://` and `https://` links become links.
- The Markdown report gains `Title` and `Description` columns, in file order, only when a scope is described. The JSON report carries the three keys (source text); `format_version` stays 3.
- Docs, the okfreq skills, the shipped requirements guideline, this repository's own `requirements/config.yml` and requirement (new SwRS-OKFSCHEMA-OKFREQ-017, amended -004, -005, -016), the examples and the showcase follow. The site search also finds an area by its description.
- `README.md` and `docs/spec/okf-rec.md` are unchanged: neither names the keys of a scope in `config.yml` (the README only routes to the docs, the specification lists `config.yml` as holding scopes without their keys).

## Type of Change

- [x] New feature

## Checklist

- [x] I have run `just preflight` and all checks pass (at 324415a)
- [x] I have added tests that prove my feature works
- [x] I have updated the documentation accordingly
- [x] My changes generate no new warnings

## Deliverables

The site built from this repository's own requirements, with the `core` scope shown apart in a temporary copy of the configuration (the repository's `requirements/config.yml` does not set `apart`). Before (f9d4df9) the same pages showed the bare identifiers `core`, `okfkb` and `okfreq` with an empty description cell; after (324415a). No screenshot of the before: it only showed bare identifiers and an empty description cell.

![Home page at 1200 px, after 324415a](https://github.com/user-attachments/assets/1142a8cc-0bae-4a4e-ae0b-7c999bbfe269)
![Home page at 390 px, after 324415a](https://github.com/user-attachments/assets/5fe71a47-8f21-4c29-93a8-74bfbcdba9e0)
![Area page at 390 px, after 324415a](https://github.com/user-attachments/assets/a351d4cc-0998-4a58-bef5-dd17fbf419af)

## Blast radius

Grade: 2. Shared reporting code (core, HTML, Markdown and JSON reports) and the config reader change, additively; a project that describes no scope gets the same output. Revert is a plain `git revert`.

## Human decisions

- Letter case: `payments` in `config.yml` and `Payments` in a requirement are two scopes; the warning names the near match so the author fixes the case.
- A described scope no requirement uses is a warning (`W005`) that does not change the exit code, silent while the bundle has no requirement.
- A scope shown apart goes in an "Other areas" list with the neutral colour `#78716c`.
- A description is inline Markdown converted to HTML in the HTML reports; a title stays plain text and raw HTML is never passed through.

## Known gaps

- The acceptance tests are skipped on Windows (they need installed console scripts); they run in CI.
- The `cross-platform (macos-latest)` job is cancelled by the runner at this head; it is cancelled the same way on `main` at f9d4df9. The Linux and Windows jobs pass.

