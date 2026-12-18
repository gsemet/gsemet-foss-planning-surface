# CR-644 local proof (Evidence 1 to 3), round 1

Host: Windows 11, GitHub Copilot CLI 1.0.107, git local. Paths: `~` is the home folder, `<scratch>` the session scratch folder.
Date: 2026-12-18. Nothing was pushed; the marketplace is a local-directory marketplace and the plugin repository a local bare repository.

## Isolation

- `COPILOT_HOME=<scratch>/copilot-home` isolates config and state from `~/.copilot`.
  `~/.copilot` was checked before and after: `config.json`, `settings.json.lock`, `installed-plugins` keep their old mtimes (2026-11-09 and 2026-11-26), `installed-plugins` is empty.
- The CLI still writes outside `COPILOT_HOME`, in `~/AppData/Local/copilot/`: `marketplaces/_pinned/url+plugingit-*` (the clone caches of the runs) with `.lock` files, `copilot-user-cache.json`, `managed-settings`. The cache entries made by these runs were removed by exact path afterwards.
- A marketplace given as `file://`, `git://` or `git+file://` is mangled into a local path by `marketplace add` (only `https://`, `ssh://` and local paths are sources), so a git-URL marketplace cannot be proved locally; a local-directory marketplace whose plugin entry is a `url` source with a `ref` is used instead. That is the path the owner's catalog will take (`github` source with `ref`), minus the network.
- Quirk: after `install`, a later CLI command (`plugin list`, `uninstall`) removes the plugin copied from the marketplace and empties `installedPlugins`; `plugin list` says "No plugins installed" even right after the install. Step 3 was therefore run in the same shell command as the install.

## Step 1: dry run on the real package (built from the head with `npm run package:copilot`)

```
$ node scripts/copilot-plugin-publish.mjs v1.17.0 --dry-run
Plugin tree of v1.17.0: 33 files, 31.7 MiB, tree b3e2a12455477334cc5b9020389841ada3cfa411
        1069  LICENSE
        1069  com.github.copilot/extensions/markdown-studio/build/LICENSE
      452569  com.github.copilot/extensions/markdown-studio/build/THIRD-PARTY-NOTICES.md
     3724407  com.github.copilot/extensions/markdown-studio/build/assets/canvasClient.js
      208638  com.github.copilot/extensions/markdown-studio/build/assets/chunk-2YIKZM4O.js
       51783  com.github.copilot/extensions/markdown-studio/build/assets/chunk-HSAKBDKP.js
      158017  com.github.copilot/extensions/markdown-studio/build/assets/chunk-NXKO66TQ.js
       90411  com.github.copilot/extensions/markdown-studio/build/assets/chunk-W4DCBEXK.js
         780  com.github.copilot/extensions/markdown-studio/build/assets/chunk-YVSA2ZOB.js
      256516  com.github.copilot/extensions/markdown-studio/build/assets/dist-REF7UU2N.js
       77324  com.github.copilot/extensions/markdown-studio/build/assets/dist-UFWINQPL.js
     9258295  com.github.copilot/extensions/markdown-studio/build/assets/drawio-FKNWH4OV.js
     1654249  com.github.copilot/extensions/markdown-studio/build/assets/excalidraw-T4QZM4IL.js
      368953  com.github.copilot/extensions/markdown-studio/build/assets/katex-ZWGMG4MI.js
     5592881  com.github.copilot/extensions/markdown-studio/build/assets/mermaid-U4PDIPRA.js
         462  com.github.copilot/extensions/markdown-studio/build/assets/page-GAQIVBJZ.js
     3350819  com.github.copilot/extensions/markdown-studio/build/assets/plantuml-OANBL24M.js
     4151543  com.github.copilot/extensions/markdown-studio/build/assets/render-worker-AG76LPQA.js
      653440  com.github.copilot/extensions/markdown-studio/build/assets/runtime-ZJJ2Z6DV.js
      245483  com.github.copilot/extensions/markdown-studio/build/assets/styles-HAWTGQMA.js
      900849  com.github.copilot/extensions/markdown-studio/build/assets/vega-PQA4EG52.js
     1989726  com.github.copilot/extensions/markdown-studio/build/host.cjs
        2189  com.github.copilot/extensions/markdown-studio/extension.json
        3955  com.github.copilot/extensions/markdown-studio/extension.mjs
         728  plugin.json
        8504  skills/review/SKILL.md
        5387  skills/review/references/copilot-canvas.md
       14603  skills/review/scripts/comment.py
        8041  skills/review/scripts/watch.py
       12185  skills/writing-for-markdown-okf-schema-studio/SKILL.md
        5387  skills/writing-for-markdown-okf-schema-studio/references/copilot-canvas.md
       20861  skills/writing-for-markdown-okf-schema-studio/references/examples.md
        3710  skills/writing-for-markdown-okf-schema-studio/references/svg.md
Commit a56ddcaab3776764e42ba4586faadecddce098f4 (orphan, no parent), built from c108dff8783566982889186fe6fc8257b5603197
Dry run: a push would update origin: copilot-plugin new branch at a56ddcaab377, tag copilot-plugin-v1.17.0
The commit is kept under refs/copilot-plugin-dry-run/v1.17.0; no branch, tag or remote was changed.
```

A wrong tag: `node scripts/copilot-plugin-publish.mjs v1.16.0` prints `Release tag v1.16.0 does not match package.json version 1.17.0`, exit 1.

The dry run kept its commit under `refs/copilot-plugin-dry-run/v1.17.0` (an orphan commit), which was imported into a scratch bare repository as branch `copilot-plugin`. That repository's default branch (HEAD) is a `decoy` branch holding only a `plugin.json` at version 0.0.0, to prove that the `ref` is what selects the content.

## Step 2: `ref` accepts a branch (finding: it does)

The CLI fetches a url+ref source with `git clone --depth 1 --progress --config core.longpaths=true --branch <ref> <url>`, so a branch name is accepted (`--branch` takes branches and tags).

First run (all three variants), raw transcript:

```
$ copilot plugin marketplace add <scratch>\marketplace
Marketplace "scratch-studio-proof" added successfully.
$ copilot plugin install markdown-okf-schema-studio@scratch-studio-proof
Plugin "markdown-okf-schema-studio" installed successfully. Installed 2 skills.
$ ls installed folder
<scratch>\copilot-home\installed-plugins\scratch-studio-proof\markdown-okf-schema-studio:
LICENSE
com.github.copilot
plugin.json
skills

<scratch>\copilot-home\installed-plugins\scratch-studio-proof\markdown-okf-schema-studio/com.github.copilot/extensions/markdown-studio/build:
LICENSE
THIRD-PARTY-NOTICES.md
assets
host.cjs
$ copilot plugin list
No plugins installed.

Use 'copilot plugin install <source>' to install a plugin.
Built-in plugins:
  • computer-use (v0.1.97) [disabled]
  • browser-use (v0.1.0) [disabled]

$ copilot plugin marketplace add <scratch>\marketplace
Marketplace "scratch-studio-proof" added successfully.
[exit 0]
### A: url source with ref copilot-plugin (the bare repository's default branch is decoy)
$ copilot plugin install markdown-okf-schema-studio@scratch-studio-proof
Plugin "markdown-okf-schema-studio" installed successfully. Installed 2 skills.
[exit 0]
$ (installed folder) version of plugin.json / build/host.cjs / build/assets
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
  "name": "markdown-okf-schema-studio",
  "version": "1.17.0",
  "description":
LICENSE THIRD-PARTY-NOTICES.md assets host.cjs 
### B: ref names no branch
$ copilot plugin uninstall markdown-okf-schema-studio@scratch-studio-proof
Failed to uninstall plugin: Error: Request plugins.uninstall failed with message: Plugin "markdown-okf-schema-studio@scratch-studio-proof" is not installed
[exit 1]
$ copilot plugin install markdown-okf-schema-studio@scratch-studio-proof
Failed to install plugin: Error: Request plugins.install failed with message: Failed to fetch git plugin from the provided URL. Please verify that the URL and reference are correct. Details: Command failed: git clone --depth 1 --progress --config core.longpaths=true --branch no-such-branch <scratch>/plugin.git ~\AppData\Local\copilot\marketplaces\_pinned\.copilot-clone-FElUlm\repo
Cloning into '~\AppData\Local\copilot\marketplaces\_pinned\.copilot-clone-FElUlm\repo'...
warning: --depth is ignored in local clones; use file:// instead.
fatal: Remote branch no-such-branch not found in upstream origin

[exit 1]
$ (installed folder) version of plugin.json / build/host.cjs / build/assets
cat: '<scratch>\copilot-home/installed-plugins/scratch-studio-proof/markdown-okf-schema-studio/plugin.json': No such file or directory

ls: cannot access '<scratch>\copilot-home/installed-plugins/scratch-studio-proof/markdown-okf-schema-studio/com.github.copilot/extensions/markdown-studio/build': No such file or directory 
### C: no ref (default branch of the repository = decoy)
$ copilot plugin install markdown-okf-schema-studio@scratch-studio-proof
Plugin "markdown-okf-schema-studio" installed successfully.
[exit 0]
$ (installed folder) version of plugin.json / build/host.cjs / build/assets
{"name":"markdown-okf-schema-studio","version":"0.0.0","description":"decoy default branch"}

ls: cannot access '<scratch>\copilot-home/installed-plugins/scratch-studio-proof/markdown-okf-schema-studio/com.github.copilot/extensions/markdown-studio/build': No such file or directory 
```

Variant A: ref `copilot-plugin` installed the real package. Variant B: ref `no-such-branch` fails with `fatal: Remote branch no-such-branch not found in upstream origin`. Variant C: no ref installs the default branch, the decoy (version 0.0.0): without `ref` the owner's catalog would install the wrong content.

## Step 3: the installed plugin runs without a build

Variant A again, in one command: install, then list the installed folder, search for Git LFS pointers, read the version and import the installed `build/host.cjs` from a neutral folder.

```
== install
Plugin "markdown-okf-schema-studio" installed successfully. Installed 2 skills.
== tree
./LICENSE
./com.github.copilot/extensions/markdown-studio/build/LICENSE
./com.github.copilot/extensions/markdown-studio/build/THIRD-PARTY-NOTICES.md
./com.github.copilot/extensions/markdown-studio/build/assets/canvasClient.js
./com.github.copilot/extensions/markdown-studio/build/assets/chunk-2YIKZM4O.js
./com.github.copilot/extensions/markdown-studio/build/assets/chunk-HSAKBDKP.js
./com.github.copilot/extensions/markdown-studio/build/assets/chunk-NXKO66TQ.js
./com.github.copilot/extensions/markdown-studio/build/assets/chunk-W4DCBEXK.js
./com.github.copilot/extensions/markdown-studio/build/assets/chunk-YVSA2ZOB.js
./com.github.copilot/extensions/markdown-studio/build/assets/dist-REF7UU2N.js
./com.github.copilot/extensions/markdown-studio/build/assets/dist-UFWINQPL.js
./com.github.copilot/extensions/markdown-studio/build/assets/drawio-FKNWH4OV.js
./com.github.copilot/extensions/markdown-studio/build/assets/excalidraw-T4QZM4IL.js
./com.github.copilot/extensions/markdown-studio/build/assets/katex-ZWGMG4MI.js
./com.github.copilot/extensions/markdown-studio/build/assets/mermaid-U4PDIPRA.js
./com.github.copilot/extensions/markdown-studio/build/assets/page-GAQIVBJZ.js
./com.github.copilot/extensions/markdown-studio/build/assets/plantuml-OANBL24M.js
./com.github.copilot/extensions/markdown-studio/build/assets/render-worker-AG76LPQA.js
./com.github.copilot/extensions/markdown-studio/build/assets/runtime-ZJJ2Z6DV.js
./com.github.copilot/extensions/markdown-studio/build/assets/styles-HAWTGQMA.js
./com.github.copilot/extensions/markdown-studio/build/assets/vega-PQA4EG52.js
./com.github.copilot/extensions/markdown-studio/build/host.cjs
./com.github.copilot/extensions/markdown-studio/extension.json
./com.github.copilot/extensions/markdown-studio/extension.mjs
./plugin.json
./skills/review/SKILL.md
./skills/review/references/copilot-canvas.md
./skills/review/scripts/comment.py
./skills/review/scripts/watch.py
./skills/writing-for-markdown-okf-schema-studio/SKILL.md
./skills/writing-for-markdown-okf-schema-studio/references/copilot-canvas.md
./skills/writing-for-markdown-okf-schema-studio/references/examples.md
./skills/writing-for-markdown-okf-schema-studio/references/svg.md
32M	.
== lfs pointers
== plugin.json version
  "version": "1.17.0",
== host import
exports: CanvasDocument,CanvasFiles,startCanvasServer
CanvasFiles function
CanvasDocument function
startCanvasServer function
```

`studio_not_built` is raised by `extension.mjs` only when `./build/host.cjs` is missing (`ERR_MODULE_NOT_FOUND`); here it exists and exports `CanvasFiles`, `CanvasDocument` and `startCanvasServer`, so the canvas runtime loads. The installed folder holds 33 files, 32M, no LFS pointer.

## Not proved here

- macOS and Linux CLI hosts; the github.com `ref` over the network; the update path of an installed older version (the post-install cleanup quirk makes `plugin update` uninformative here); the real install in Copilot App (the owner's check).
