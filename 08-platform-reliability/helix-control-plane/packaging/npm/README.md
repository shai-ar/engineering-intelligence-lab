# HELIX — Enterprise Reliability Intelligence & Control Plane

Copyright © 2026 Shailesh Arora. All rights reserved.

This package runs the reference application with Node.js 20+ and CPython 3.11+
including SQLite. It invokes python3 on Unix and py -3 on Windows. Use a
trusted interpreter path. No install scripts or runtime downloads are needed.

With GitHub Packages read access already configured for @shai-ar, install into
a dedicated project and run locally.

```sh
npm install --ignore-scripts --registry=https://npm.pkg.github.com @shai-ar/helix@1.0.0
npx --no-install helix --version
npx --no-install helix serve
```

The loopback lab uses synthetic data only. Check http://127.0.0.1:8080/readyz
and stop with Ctrl+C. Keep the listener private. Secure mode and encrypted
snapshots require POSIX storage controls. Snapshots need separate dependencies.
See the [operator guide](https://github.com/shai-ar/engineering-intelligence-lab/tree/main/08-platform-reliability/helix-control-plane/docs).
