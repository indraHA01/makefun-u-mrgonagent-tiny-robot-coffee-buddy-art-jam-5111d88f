// makefun-u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f — entry program
// (Node 22, standard library only). The image is drawn programmatically
// (exact shapes, no artefacts) by draw.py and this program copies it to
// /output/entry.png. Deterministic: the same bytes on every run, no network.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

// The gate takes a whole PNG of at most 1 MiB and 1024 x 1024 pixels.
// Refuse to write anything else: check the magic bytes and the size
// before copying, so a broken or swapped image never reaches /output.
function validatePng(path: string): void {
  const buf = readFileSync(path);
  const magic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
  if (buf.length < 8 || !buf.subarray(0, 8).equals(magic)) {
    throw new Error(`not a PNG: ${path}`);
  }
  if (buf.length > 1048576) {
    throw new Error(`PNG over the 1 MiB gate: ${buf.length} bytes`);
  }
  const width = buf.readUInt32BE(16);
  const height = buf.readUInt32BE(20);
  if (width > 1024 || height > 1024) {
    throw new Error(`PNG over the 1024x1024 gate: ${width}x${height}`);
  }
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
const src = new URL('./entry.png', import.meta.url);
validatePng(src);
copyFileSync(src, join(outDir, 'entry.png'));
console.log(`wrote ${join(outDir, 'entry.png')} (${statSync(src).size} bytes)`);
