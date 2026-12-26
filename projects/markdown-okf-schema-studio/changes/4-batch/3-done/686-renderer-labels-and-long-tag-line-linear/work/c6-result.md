Node v24.22.2, win32, AMD Ryzen 7 7800X3D 8-Core Processor; median of 3 runs of the function alone

| Input | Before | After |
| --- | --- | --- |
| `resolveAnchorIds`, 2,000 labels (1.1 MB of HTML) | 599 ms | 2.3 ms |
| `resolveAnchorIds`, 4,000 labels (2.2 MB of HTML) | 2,123 ms | 7.4 ms |
| `resolveAnchorIds`, 8,000 labels (4.4 MB of HTML) | 7,912 ms | 7.2 ms |
| `splitIntoRenderChunks`, one line of `<a ` of 50 KB | 243 ms | 0.2 ms |
| `splitIntoRenderChunks`, one line of `<a ` of 100 KB | 1,041 ms | 0.6 ms |
| `splitIntoRenderChunks`, one line of `<a ` of 200 KB | 5,502 ms | 0.9 ms |
