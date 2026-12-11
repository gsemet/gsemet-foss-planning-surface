# Embeddable Studio 4/4: package and sample application

issue: https://github.com/gsemet/markdown-okf-schema-studio/issues/413

Part 4 of 4 of "Make the Studio embeddable in a web application". Absorbs the backlog item `browser-capable-host` (embed-Q2).

## Goal

A web application (React and Vite, also shipped as an Electron app) installs the Studio from a GitHub release and uses it as it would any text editor.

## In this part

- The package: ESM, `.d.ts`, licences, installable from the GitHub release, standard Vite build with no plugin or configuration, nothing loaded before the first `createStudio`, several instances sharing one engine.
- Experimental (embed-Q8): published with every release, same version as the extension; the API may change, breaks noted in the release notes.
- A sample Vite application served with the request's CSP and without CORS, in-memory files with latency: open, edit, `onChange`, the three modes, undo, copy and paste, relative image, expired image URL, KaTeX, Mermaid, PlantUML, draw.io, Excalidraw, front matter schema, `setText` during an edit, `dispose` then recreate. It is the end-to-end proof, in Chromium (embed-Q6), with the measured package size.

## Not in this part

New behaviour of the host or the page (parts 2 and 3).

## Ordering (owner)

The stack runs right after the performance tests (`performance-analysis`, `performance-report-and-tools` of batch-14) and before the rework that follows from them.

## Shared by the four parts

The full request is [intake/original-request.md](intake/original-request.md); the owner's decisions are in [02-answers.md](02-answers.md).
The four parts form one stack, in this order: `embed-core`, `embed-page`, `embed-host`, `make-the-studio-embeddable-in-a-web-appl` (package and sample application).
Every part keeps the behaviour of the VS Code extension unchanged and passes review on its own.
While specifying, run no build, test or browser: this machine is being measured by the performance study.
