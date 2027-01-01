#!/usr/bin/env node
// pnpm figures [--only <family>] …: presentation-style's figure build in the course's own Python,
// the micromamba environment `figures`. Another Matplotlib or NumPy rewrites every SVG, so the first
// python3 on PATH is never taken: --python <path>, else $PYTHON, else that environment, else a message.
import { spawnSync } from 'node:child_process';
import { existsSync } from 'node:fs';
import { homedir } from 'node:os';
import path from 'node:path';

const args = process.argv.slice(2);
const env = { ...process.env };
if (!env.PYTHON && !args.includes('--python')) {
  const root = env.MAMBA_ROOT_PREFIX || path.join(homedir(), 'micromamba');
  env.PYTHON = path.join(root, 'envs', 'figures', 'bin', 'python');
  if (!existsSync(env.PYTHON)) {
    console.error(`pnpm figures: no Python at ${env.PYTHON}
The figures are drawn in the micromamba environment "figures" only: another version of Matplotlib
rewrites every SVG. Its packages and versions: docs/authoring.md, "Build pipeline", figures/src/.
If it is somewhere else: pnpm figures --python <path> … (or set $PYTHON).`);
    process.exit(1);
  }
}
const bin = path.join(import.meta.dirname, '..', 'node_modules', '.bin', 'presentation-style');
const run = spawnSync(bin, ['figures', 'build', ...args], { stdio: 'inherit', env });
if (run.error) console.error(`pnpm figures: ${run.error.message} (pnpm install first?)`);
process.exit(run.status ?? 1);
