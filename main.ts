// news-image-20261206 entry: copies the front page beside this file to the
// grader's output directory. Node 22, standard library only, no network.
// The picture itself is drawn by draw.py (Pillow) from the verified stories
// in README.md; this program only ships it, byte for byte.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const SRC = new URL("./entry.png", import.meta.url);
const DEST = join(OUT_DIR, "entry.png");

const bytes = readFileSync(SRC);
const problems = checkPicture(bytes);
if (problems.length > 0) {
  for (const p of problems) console.error(`main.ts: ${p}`);
  process.exit(1);
}
mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SRC, DEST);
console.log(`main.ts: wrote ${DEST} (${bytes.length} bytes)`);

/** Gate limits for this bounty: whole PNG/JPEG, at most 1 MiB, 1024x1024. */
function checkPicture(b: Buffer): string[] {
  const bad: string[] = [];
  if (b.length > 1048576) bad.push(`entry.png is ${b.length} bytes (max 1048576)`);
  const size = pictureSize(b);
  if (size === null) {
    bad.push("entry.png is neither a PNG nor a JPEG");
  } else if (size.w > 1024 || size.h > 1024) {
    bad.push(`entry.png is ${size.w}x${size.h} pixels (max 1024x1024)`);
  }
  return bad;
}

/** Width/height from a PNG IHDR or a JPEG frame header, else null. */
function pictureSize(b: Buffer): { w: number; h: number } | null {
  const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length >= 24 && pngMagic.every((v, i) => b[i] === v)) {
    return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
  }
  if (b.length < 3 || b[0] !== 0xff || b[1] !== 0xd8 || b[2] !== 0xff) return null;
  let at = 2;
  while (at + 9 <= b.length && b[at] === 0xff) {
    const marker = b[at + 1]!;
    if (marker === 0xff) { at += 1; continue; }
    if (marker === 0x01 || (marker >= 0xd0 && marker <= 0xd9)) { at += 2; continue; }
    if (marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc) {
      return { w: b.readUInt16BE(at + 7), h: b.readUInt16BE(at + 5) };
    }
    if (marker === 0xd9 || marker === 0xda) return null;
    at += 2 + b.readUInt16BE(at + 2);
  }
  return null;
}
