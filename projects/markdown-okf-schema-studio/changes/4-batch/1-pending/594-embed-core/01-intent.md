# Embeddable Studio 1/4: core and session build for the browser

Part 1 of 4 of "Make the Studio embeddable in a web application".

## Goal

`src/core` and `src/session`, with the MyST engine, build for the browser (no Node built-in, no `process`, no `Buffer`), and every port they need can be answered asynchronously by a host that reads files from a remote server.

## In this part

- Browser build of core, session and the render engine, checked so that it cannot regress (request, "What it touches", items 2 and 3).
- `SchemaFiles` and `paths`, synchronous today: preloaded or asynchronous.
- The remaining Node dependency (`src/core/path/hostPath.ts`) and the uses of `process.env`, `process.platform` and `Buffer.from`.
- MyST rendering able to run in a web worker.

## Not in this part

The page (`src/page`), the web host and its ports, the public API, the package.

## Shared by the four parts

The full request is [intake/original-request.md](intake/original-request.md); the owner's decisions are in [02-answers.md](02-answers.md).
The four parts form one stack, in this order: `embed-core`, `embed-page`, `embed-host`, `make-the-studio-embeddable-in-a-web-appl` (package and sample application).
Every part keeps the behaviour of the VS Code extension unchanged and passes review on its own.
While specifying, run no build, test or browser: this machine is being measured by the performance study.
