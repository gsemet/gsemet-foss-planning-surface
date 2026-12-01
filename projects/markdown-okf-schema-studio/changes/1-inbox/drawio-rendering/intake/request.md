# Native draw.io diagram rendering

issue: https://github.com/gsemet/markdown-okf-schema-studio/issues/557

Second half of issue 557, split by the user (diagrams-native-Q1 A, recorded in 1-inbox/excalidraw-drawio-rendering/02-answers.md). Render draw.io diagrams (.drawio XML files, `drawio` fences, image links to .drawio files) on the common diagram renderer the Excalidraw CR builds. Engine: the official draw.io static viewer (Apache 2) in an on-demand bundle, checked first to run with no network under the webview's CSP (diagrams-native-Q3 A). Follows the preview's theme (Q4 A). Rendering only; editing is 2-backlog/P4/drawio-block. Depends on 1-inbox/excalidraw-drawio-rendering.