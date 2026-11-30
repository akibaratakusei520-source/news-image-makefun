// News-image entry: the picture is entry.png beside this file; the program
// copies it to the output directory the grader names ($MAKEFUN_OUTPUT_DIR,
// or /output inside the grader's container).
import { copyFileSync } from 'node:fs';
import { join } from 'node:path';

copyFileSync(
  new URL('./entry.png', import.meta.url),
  join(process.env.MAKEFUN_OUTPUT_DIR ?? '/output', 'entry.png'),
);
