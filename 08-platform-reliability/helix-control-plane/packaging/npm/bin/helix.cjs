#!/usr/bin/env node
// Copyright © 2026 Shailesh Arora. All rights reserved.
'use strict';
const { spawn } = require('node:child_process');
const path = require('node:path');
const windows = process.platform === 'win32';
const args = windows ? ['-3'] : [];
args.push('-I', path.resolve(__dirname, '..', 'helix.pyz'), ...process.argv.slice(2));
const child = spawn(windows ? 'py' : 'python3', args, { stdio: 'inherit', shell: false });
child.on('error', () => {
  console.error('Unable to launch HELIX. Install CPython 3.11+ and check the interpreter path.');
  process.exitCode = 1;
});
for (const signal of ['SIGINT', 'SIGTERM']) {
  process.on(signal, () => { if (!child.killed) child.kill(signal); });
}
child.on('exit', (code, signal) => {
  process.exitCode = code ?? (signal === 'SIGINT' ? 130 : 1);
});
