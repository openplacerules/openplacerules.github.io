// Removes every temp dir a test file makes with fs.mkdtempSync when its process
// exits. Full site builds are ~13k files each; left behind they fill the disk's inodes.
'use strict';
const fs = require('fs');
if (!fs.mkdtempSync.__oprCleanup) {
  const made = [], orig = fs.mkdtempSync;
  fs.mkdtempSync = function (...a) { const d = orig.apply(fs, a); made.push(d); return d; };
  fs.mkdtempSync.__oprCleanup = true;
  process.on('exit', () => { if (process.env.KEEP_TEST_TMP) return; for (const d of made) { try { fs.rmSync(d, { recursive: true, force: true }); } catch {} } });
}
