# Browser-capable host: Node-free core and session, iframe build

issue: https://github.com/gsemet/markdown-okf-schema-studio/issues/413

Run the Studio outside VS Code, embedded in an iframe (first target: T3 Code, as a Rich Markdown Editor). Five work items: 1. Node-free core and session (sync fs behind the async FileSystem port, ProcessRunner, path shim, Web Crypto, empty NODE_DEBT list), which also speeds VS Code; 2. a browser render worker; 3. a src/host-web/ host; 4. a versioned embed protocol, iframe sandbox decided first; 5. a web build, distribution and a standalone harness. Likely split at grill. Related: 2-backlog/P4/studio-render-in-claude-desktop (blocked). Full request: the issue.