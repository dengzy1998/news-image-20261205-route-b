// Fresh Route B entrypoint. Node stdlib only; ships the pre-rendered PNG.
import { readFileSync, mkdirSync, copyFileSync } from 'node:fs';
import { resolve, join } from 'node:path';

const source = resolve('./entry.png');
const png = readFileSync(source);
const signature = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]);
if (!png.subarray(0, 8).equals(signature) || png.toString('ascii', 12, 16) !== 'IHDR') {
  throw new Error('Picture gate failed: expected a PNG with IHDR');
}
const width = png.readUInt32BE(16);
const height = png.readUInt32BE(20);
console.log(`PICTURE_GATE size_bytes=${png.length} <= 1048576: ${png.length <= 1048576 ? 'PASS' : 'FAIL'}`);
console.log(`PICTURE_GATE dimensions=${width}x${height} <= 1024x1024: ${width <= 1024 && height <= 1024 ? 'PASS' : 'FAIL'}`);
if (png.length > 1048576 || width > 1024 || height > 1024 || width === 0 || height === 0) {
  throw new Error('Picture gate failed');
}
const output = resolve(process.env.MAKEFUN_OUTPUT_DIR || '/output');
mkdirSync(output, { recursive: true });
copyFileSync(source, join(output, 'entry.png'));
console.log(`WROTE ${join(output, 'entry.png')}`);
