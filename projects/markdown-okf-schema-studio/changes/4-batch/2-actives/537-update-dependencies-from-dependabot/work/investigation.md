# CR-537 investigation: the MyST double parse check of 3.8

Verdict: SHOWS.

## Question

Section 3.8 of `03-change-spec.md`: does the MyST double parse of a `code-block` caption given as an
inline option show in Studio's preview? It shows if, on `main`, the first block's caption reads the
link A and the bold b twice and the second block's once, and at the head both read them once.

## Fixture

`work/scratch/caption-fixture.md`, the fixture of 3.8 verbatim, never in a repository:

````markdown
```{code-block caption="[A](a.md) **b**"}
x = 1
```

```{code-block} python
:caption: [A](a.md) **b**
x = 1
```
````

## Render path used

The same path as the visual harness (`npm run visual:render` runs
`node --import ./scripts/register-myst-patches.mjs out/test/visual/renderFixtures.js`;
`test/visual/renderFixtures.ts` calls `renderMyst` from `src/core/render/mystRenderer.ts`, then
`rewriteSphinxHtml` from `src/core/security/html-sanitizer.ts` with a resource policy):

- `work/scratch/probe-caption.cjs` calls the compiled `renderMyst` (the full renderer: the
  `parseMystSource` engine, the tree passes, the HTML passes), then `rewriteSphinxHtml` with the same
  options as `renderFixtures.ts` (policy, nonce, source mapping, resource and navigation
  resolvers, the prime-and-rerun loop), then counts `<a>A</a>` and `<strong>b</strong>` per
  `<figure>`. It is not `mystParse` alone.
- Both runs use `node --import <scripts>/register-myst-patches.mjs` (Node v24.23.0, from `fnm exec`),
  so the patches of `scripts/myst-patches.mjs` apply at each tree: the head's own at the head,
  `main`'s own at `main`.

## (b) The CR worktree head: myst 1.8.1, markdown-it-myst 1.1.0

Head `10338923`; its `out/` was compiled today (12:51), newer than its sources, so no recompile.

```text
$ fnm exec -- node --import ./scripts/register-myst-patches.mjs work/scratch/probe-caption.cjs . work/scratch/caption-fixture.md
=== renderMyst html ===
<figure class="numbered"><pre><code data-line="1">x = 1
</code></pre><figcaption><p data-line="1"><a href="a.md">A</a> <strong>b</strong></p></figcaption></figure>
<figure class="numbered"><pre><code class="shiki language-python" data-line="5">x = ...
</code></pre><figcaption><p data-line="5"><a href="a.md">A</a> <strong>b</strong></p></figcaption></figure>
=== captions (preview, data-sphinx attributes stripped) ===
<figcaption><p data-line="1" dir="auto" tabindex="0"><a href="#">A</a> <strong>b</strong></p></figcaption>
BLOCK 1: link A = 1, bold b = 1
<figcaption><p data-line="5" dir="auto" tabindex="0"><a href="#">A</a> <strong>b</strong></p></figcaption>
BLOCK 2: link A = 1, bold b = 1
```

## (a) `main`: myst-parser 1.7.5, markdown-it-myst 1.0.19

`main` is at `f9a111d9`, clean. Its `out/` is stale (compiled 2026-11-06, `main` has moved since), so
it was not used. Compiling `main`'s sources against `main`'s packages in the worktree is not
possible: the worktree's `node_modules` holds the head's packages, and the main checkout is read-only
for this check (no `npm install`, no build there).

What was done instead, with nothing written to the main checkout (`git status` clean after):

1. `git diff --stat f9a111d9 HEAD -- src test/visual` is empty: the sources of the render path are the
   same at `main` and at the head (the head changes only `package.json`, the lock files, `.github/`,
   `scripts/myst-patches.mjs`, tests of PlantUML pictures and requirements text), so the head's
   compiled `out/` is `main`'s compiled render path.
2. The head's `out/` was copied to a disposable folder (outside any repository, deleted after), with
   `main`'s `scripts/myst-patch-hooks.mjs`, `myst-patches.mjs`, `register-myst-patches.mjs` copied
   next to it, and a junction `node_modules` to the main checkout's existing `node_modules`
   (myst-parser 1.7.5, markdown-it-myst 1.0.19, myst-to-html 1.7.5; checked with
   `require.resolve` from that folder: both resolve into the main checkout's `node_modules`).
3. The same probe ran there:

```text
$ fnm exec -- node --import file:///<disposable>/scripts/register-myst-patches.mjs work/scratch/probe-caption.cjs <disposable> work/scratch/caption-fixture.md
=== renderMyst html ===
<figure class="numbered"><pre><code data-line="1">x = 1
</code></pre><figcaption><p data-line="1"><a href="a.md">A</a> <strong>b</strong><a href="a.md">A</a> <strong>b</strong></p></figcaption></figure>
<figure class="numbered"><pre><code class="shiki language-python" data-line="5">x = ...
</code></pre><figcaption><p data-line="5"><a href="a.md">A</a> <strong>b</strong></p></figcaption></figure>
=== captions (preview, data-sphinx attributes stripped) ===
<figcaption><p data-line="1" dir="auto" tabindex="0"><a href="#">A</a> <strong>b</strong><a href="#">A</a> <strong>b</strong></p></figcaption>
BLOCK 1: link A = 2, bold b = 2
<figcaption><p data-line="5" dir="auto" tabindex="0"><a href="#">A</a> <strong>b</strong></p></figcaption>
BLOCK 2: link A = 1, bold b = 1
```

## Result

| Tree | Block 1 (`{code-block caption="..."}`) | Block 2 (`:caption:` line) |
|---|---|---|
| `main` packages (1.7.5 / 1.0.19) | link A x2, bold b x2 | link A x1, bold b x1 |
| head (1.8.1 / 1.1.0) | link A x1, bold b x1 | link A x1, bold b x1 |

The double parse reaches the preview's sanitized HTML on `main` and is gone at the head, as 3.8
defines "shows". The branch of 3.8 "If it shows" applies: the test (seen failing on `main`'s
packages), the CODE-014 scenario, the `CHANGELOG.md` line, the commit split of 3.7 and a
before-and-after picture.

## Limits

- Not rendered in a real VS Code window or a browser: the check is the project's render path
  (`renderMyst` plus the sanitizer, as `renderFixtures.ts`), without the page runtime. The caption's
  HTML is what the preview displays; for the picture, `npm run visual:render` on a fixture holding
  the block, once with `main`'s packages and once with the head's, would be needed.
- The `main` side is the head's compiled sources with `main`'s packages and patches (sources proved
  identical by item 1), not a build of `main`.

## Files (in `work/scratch`)

`caption-fixture.md`, `probe-caption.cjs`, `probe-head.log`, `probe-main.log`.
