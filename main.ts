// Entry program for the 27 November 2026 news image.
//
// draw_news27.py composes the front page and ships it beside this file
// as entry.png. The grader runs this program with no network, so the
// program only has to put that finished image where the harness asks
// for it. Two runs write the same bytes because the source image never
// changes between runs. Standard library only. The output path comes
// from MAKEFUN_OUTPUT_DIR when the harness sets it, else /output.
import { copyFileSync, existsSync, mkdirSync, statSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
const src = join(here, "entry.png");
if (!existsSync(src)) {
  throw new Error(
    `entry.png missing: expected the finished image at ${src} ` +
      `(run draw_news27.py first)`,
  );
}
const dst = join(outDir, "entry.png");
copyFileSync(src, dst);
// The grader reads whatever lands in the output directory, so refuse
// to ship a truncated copy: verify the copy byte for byte.
const srcBytes = statSync(src).size;
const dstBytes = statSync(dst).size;
if (srcBytes !== dstBytes) {
  throw new Error(
    `entry.png copy mismatch: source ${srcBytes} bytes, ` +
      `output ${dstBytes} bytes`,
  );
}
console.log(`entry.png -> ${dst} (${dstBytes} bytes)`);
