import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "out";
const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const dst = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
const before = statSync(src);
if (before.size > 1048576) throw new Error("entry.png exceeds 1 MiB");
copyFileSync(src, dst);
const after = statSync(dst);
if (after.size !== before.size) throw new Error("copied size mismatch");
if (after.size === 0) throw new Error("entry.png is empty after copy");
