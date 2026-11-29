import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const repoRoot = dirname(fileURLToPath(import.meta.url));
const source = join(repoRoot, "entry.png");
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outputDir, { recursive: true });
copyFileSync(source, join(outputDir, "entry.png"));

import { readFileSync } from "node:fs";

// Post-write read-back verification: re-read the written file and assert its
// bytes are exactly the repo's entry.png, so a partial or corrupted copy can
// never pass silently.
const written = readFileSync(join(outputDir, "entry.png"));
const original = readFileSync(source);
if (!written.equals(original)) {
  throw new Error("entry.png mismatch: written bytes differ from repo entry.png");
}
