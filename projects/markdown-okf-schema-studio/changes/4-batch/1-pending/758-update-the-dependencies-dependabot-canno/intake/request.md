# Update the dependencies Dependabot cannot update by itself

# Update the dependencies that Dependabot cannot update by itself

Bring these packages to a current version: lodash-es, minimatch (root and .github/release-tools),
katex, mcp, docutils, wcmatch, pillow. Dependabot's own update runs fail on conflicting dependencies
(runs 53118175182, 53118173915, 53118173739) and on the uv resolution of mcp for the python >= 3.14
win32 split (53118173776): upgrade the parents, or use overrides or constraints, with the tests
showing nothing breaks. A package with no newer version or no safe route: record why. The planning
surface and the PRs are public: name the package bumps only.

## The owner's order (2027-01-01, Surface CoS thread)

Verbatim: "Fini les CR, les dependabot etc fini tout". Relayed as: after 1.19.0 is published and
verified and batch-16 is closed, one maintenance batch, without a second go, holding this request and
the inbox items about the site-cards preflight failure, vega 6.4.6, okf-schema 0.23.2, the flaky
frontmatter acceptance test, and the schema ref and reserved field bugs. Nothing merges to main before
the v1.19.0 tag and Release VSIX are done. The merges are done by the Surface CoS, who heard the order.
